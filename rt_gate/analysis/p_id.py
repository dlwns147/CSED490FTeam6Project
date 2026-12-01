# P-ID (QUEUE 2026-12-01, Codex round 15): identity given location, 2-alternative test, on the same frames for
# teacher RN50x4 7x7x2560, its exact PCA-64, the deployed student x4dn3 float 7x7x64, and controls (RGB colour, position, permuted labels).
import glob,sys,json,numpy as np,torch
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/enc_sweep'); from enc import trunk,MEAN,STD
G=sys.argv[1] if len(sys.argv)>1 else '/SSD/dl_imp_vla/rt/g343'; EVAL=sys.argv[2] if len(sys.argv)>2 else 'dc'; dev='cuda:0'
tf,_,_,_=trunk('rn50x4',dev); pz=np.load('/SSD/dl_imp_vla/feat/rn50x4_pca.npz'); PP,MU=pz['P'],pz['mu']
cm=torch.tensor(MEAN,device=dev).view(1,3,1,1); cs=torch.tensor(STD,device=dev).view(1,3,1,1)
def teacher(rgb):
    x=torch.tensor(rgb,device=dev).permute(2,0,1)[None].float()/255
    x=torch.nn.functional.interpolate(x,size=(224,224),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)
    with torch.no_grad(): h=tf((x-cm)/cs).float()
    return h[0].permute(1,2,0).reshape(49,-1).cpu().numpy()
def load(split):
    out=[]
    for f in sorted(glob.glob(f'{G}/{split}_s*_t*_ep*.npz')):
        z=np.load(f); t=int(f.split('_t')[1].split('_')[0]); T=teacher(z['rgb'])
        out.append(dict(t=t,names=list(z['names']),M=z['masks'],A=str(z['A']),B=str(z['B']),swap=str(z['swap']),R={'teacher2560':T,'teacherPCA64':(T-MU)@PP,'student64':z['F'].astype(np.float32),'rgb':z['rgb']}))
    return out
TR,EV=load('tr'),load(EVAL); print('train',len(TR),'eval',len(EV),flush=True)
objs=sorted({n for d in TR+EV for n in d['names']}); oi={n:i for i,n in enumerate(objs)}
yy,xx=np.mgrid[0:7,0:7]; GRID=np.stack([yy.ravel(),xx.ravel()],1)/6.0
Yp,Xp=np.mgrid[0:256,0:256]; CELL=(Yp*7//256)*7+(Xp*7//256)
def pooled(d,n,rep):
    m=d['M'][d['names'].index(n)]
    if m.sum()<=0: return None
    w=m/m.sum()
    if rep=='position': return (w[:,None]*GRID).sum(0)
    if rep=='rgb':  # colour statistics over the object's cells (mean + 4-bin per-channel histogram)
        px=d['R']['rgb'].reshape(-1,3)[np.isin(CELL.ravel(),np.where(m>0)[0])].astype(np.float32)/255
        if len(px)==0: return None
        return np.concatenate([px.mean(0),px.std(0)]+[np.histogram(px[:,c],bins=4,range=(0,1))[0]/len(px) for c in range(3)])
    return (w[:,None]*d['R'][rep]).sum(0)
def fit(X,Y,perm=False,mlp=False):
    rng=np.random.default_rng(0); Y=rng.permutation(Y) if perm else Y
    mu,sd=X.mean(0),X.std(0)+1e-6; Xt=torch.tensor((X-mu)/sd,dtype=torch.float32); Yt=torch.tensor(Y); torch.manual_seed(0)
    net=torch.nn.Sequential(torch.nn.Linear(X.shape[1],64),torch.nn.ReLU(),torch.nn.Linear(64,len(objs))) if mlp else torch.nn.Linear(X.shape[1],len(objs))
    op=torch.optim.Adam(net.parameters(),1e-2 if not mlp else 3e-3,weight_decay=1e-3)
    for i in range(1500): l=torch.nn.functional.cross_entropy(net(Xt),Yt); op.zero_grad(); l.backward(); op.step()
    return lambda x:torch.log_softmax(net(torch.tensor((x-mu)/sd,dtype=torch.float32)),-1).detach().numpy()
def run(rep,perm=False,mlp=False,ntr=None):
    X,Y=[],[]
    for d in (TR if ntr is None else TR[:ntr]):
        for n in d['names']:
            v=pooled(d,n,rep)
            if v is not None: X.append(v); Y.append(oi[n])
    f=fit(np.array(X,np.float32),np.array(Y),perm,mlp); R=[]
    for d in EV:
        a,b=pooled(d,d['A'],rep),pooled(d,d['B'],rep)
        if a is None or b is None: continue
        la,lb=f(a[None])[0],f(b[None])[0]; s=(la[oi[d['A']]]+lb[oi[d['B']]])-(la[oi[d['B']]]+lb[oi[d['A']]])
        R.append(dict(t=d['t'],swap=d['swap'],ok=float(s>0),bits=float(np.log2(1+np.exp(-s)))))
    return R
rng=np.random.default_rng(20261201)
def summ(R):
    tasks=sorted({r['t'] for r in R}); o={}
    for sw in '01':
        by={t:[r['ok'] for r in R if r['t']==t and r['swap']==sw] for t in tasks}; by={t:v for t,v in by.items() if v}; tk=list(by)
        bs=[np.mean(sum((by[tk[i]] for i in rng.choice(len(tk),len(tk))),[])) for _ in range(20000)]
        o[sw]=(round(float(np.mean(sum(by.values(),[]))),3),np.round(np.percentile(bs,[2.5,97.5]),3).tolist(),sum(len(v) for v in by.values()))
    o['bits']=round(1-float(np.mean([r['bits'] for r in R])),3); return o
OUT={}
for rep in ('teacher2560','teacherPCA64','student64','rgb','position'):
    R=run(rep); OUT[rep]=dict(R=R,s=summ(R)); print(rep,OUT[rep]['s'],flush=True)
print('checks: permuted', summ(run('teacher2560',perm=True)), '| MLP student64', summ(run('student64',mlp=True)), '| MLP teacherPCA64', summ(run('teacherPCA64',mlp=True)))
for n in (50,100,150): print('training-size',n,'student64',summ(run('student64',ntr=n))['bits'],'teacherPCA64',summ(run('teacherPCA64',ntr=n))['bits'])
def drop(up,dn):
    A={(r['t'],r['swap'],i):r['ok'] for i,r in enumerate(OUT[up]['R'])}; B={(r['t'],r['swap'],i):r['ok'] for i,r in enumerate(OUT[dn]['R'])}
    k=[x for x in A if x in B]; tasks=sorted({x[0] for x in k}); by={t:[A[x]-B[x] for x in k if x[0]==t] for t in tasks}
    bs=[np.mean(sum((by[tasks[i]] for i in rng.choice(len(tasks),len(tasks))),[])) for _ in range(20000)]
    return round(float(np.mean(sum(by.values(),[]))),3),np.round(np.percentile(bs,[2.5,97.5]),3).tolist()
usable=lambda rep:all(OUT[rep]['s'][sw][1][0]>0.75 for sw in '01')
for up,dn in (('teacher2560','teacherPCA64'),('teacherPCA64','student64')):
    d=drop(up,dn); print(f'drop {up} -> {dn}: {d}; upstream usable {usable(up)}; material drop {usable(up) and d[1][0]>0.10}')
print({k:usable(k) for k in OUT})
json.dump({k:v['s'] for k,v in OUT.items()},open(f'{G}/p_id_{EVAL}.json','w'),indent=1)
