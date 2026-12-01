# P-GRID (QUEUE 2026-12-01, Codex round 16 protocol): fine (14x14) vs aligned 2x2-average-pooled coarse (7x7) identity-given-location,
# same tensor (teacher RN50x4 at 448 px) and nested RGB grids from identical pixels; cell features formed BEFORE mask weighting.
import glob,sys,json,numpy as np,torch
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/enc_sweep'); from enc import trunk,MEAN,STD
G=sys.argv[1] if len(sys.argv)>1 else '/SSD/dl_imp_vla/rt/g344'; EVAL=sys.argv[2] if len(sys.argv)>2 else 'dc'; dev='cuda:0'
tf,_,_,_=trunk('rn50x4h',dev); cm=torch.tensor(MEAN,device=dev).view(1,3,1,1); cs=torch.tensor(STD,device=dev).view(1,3,1,1)
def teach(rgb):
    x=torch.tensor(rgb,device=dev).permute(2,0,1)[None].float()/255
    x=torch.nn.functional.interpolate(x,size=(448,448),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)
    with torch.no_grad(): h=tf((x-cm)/cs).float()[0]          # 2560 x 14 x 14
    h7=torch.nn.functional.avg_pool2d(h[None],2)[0]              # aligned 2x2 average -> 7 x 7
    return h.permute(1,2,0).reshape(196,-1).cpu().numpy(),h7.permute(1,2,0).reshape(49,-1).cpu().numpy()
def cellid(g): Y,X=np.mgrid[0:256,0:256]; return (Y*g//256)*g+(X*g//256)
CID={14:cellid(14),7:cellid(7)}
def rgbcells(rgb,g):
    px=rgb.reshape(-1,3).astype(np.float32)/255; c=CID[g].ravel(); out=[]
    for i in range(g*g):
        p=px[c==i]; out.append(np.concatenate([p.mean(0),p.std(0)]+[np.histogram(p[:,k],bins=4,range=(0,1))[0]/len(p) for k in range(3)]))
    return np.array(out,np.float32)
def maskfrac(lbl,idx,g):
    m=(lbl==idx).ravel(); return np.bincount(CID[g].ravel()[m],minlength=g*g).astype(np.float32)
def load(split):
    out=[]
    for f in sorted(glob.glob(f'{G}/{split}_s*_t*_ep*.npz')):
        z=np.load(f); t=int(f.split('_t')[1].split('_')[0]); names=list(z['names']); lbl=z['lbl']; rgb=z['rgb']
        T14,T7=teach(rgb); R={'teacher14':T14,'teacher7':T7,'rgb14':rgbcells(rgb,14),'rgb7':rgbcells(rgb,7)}
        W={g:{n:maskfrac(lbl,i,g) for i,n in enumerate(names)} for g in (14,7)}
        pix={n:rgb.reshape(-1,3)[(lbl==i).ravel()].astype(np.float32)/255 for i,n in enumerate(names)}
        out.append(dict(t=t,names=names,A=str(z['A']),B=str(z['B']),swap=str(z['swap']),R=R,W=W,pix=pix,npx={n:int((lbl==i).sum()) for i,n in enumerate(names)}))
    return out
TR,EV=load('tr'),load(EVAL); print('train',len(TR),'eval',len(EV),flush=True)
objs=sorted({n for d in TR+EV for n in d['names']}); oi={n:i for i,n in enumerate(objs)}
ELIG=lambda d:d['npx'].get(d['A'],0)>=20 and d['npx'].get(d['B'],0)>=20   # fixed from pixel masks before any grid
GRIDOF={'teacher14':14,'teacher7':7,'rgb14':14,'rgb7':7}
def feat(d,n,arm):
    if arm=='pixrgb':
        p=d['pix'][n]; return None if len(p)<20 else np.concatenate([p.mean(0),p.std(0)]+[np.histogram(p[:,k],bins=4,range=(0,1))[0]/len(p) for k in range(3)])
    if arm in ('position','shuffled'): arm2='teacher7'
    else: arm2=arm
    w=d['W'][GRIDOF[arm2]][n]
    if w.sum()<=0: return None
    w=w/w.sum()
    if arm=='position': g=GRIDOF[arm2]; Y,X=np.mgrid[0:g,0:g]; return (w[:,None]*np.stack([Y.ravel(),X.ravel()],1)/(g-1)).sum(0)
    return (w[:,None]*d['R'][arm2]).sum(0)
def fit(X,Y,perm=False):
    rng=np.random.default_rng(0); Y=rng.permutation(Y) if perm else Y
    mu,sd=X.mean(0),X.std(0)+1e-6; Xt=torch.tensor((X-mu)/sd,dtype=torch.float32); Yt=torch.tensor(Y); torch.manual_seed(0)
    net=torch.nn.Linear(X.shape[1],len(objs)); op=torch.optim.Adam(net.parameters(),1e-2,weight_decay=1e-3)
    for i in range(1500): l=torch.nn.functional.cross_entropy(net(Xt),Yt); op.zero_grad(); l.backward(); op.step()
    return lambda x:torch.log_softmax(net(torch.tensor((x-mu)/sd,dtype=torch.float32)),-1).detach().numpy()
def run(arm):
    X,Y=[],[]
    for d in TR:
        for n in d['names']:
            v=feat(d,n,arm)
            if v is not None: X.append(v); Y.append(oi[n])
    f=fit(np.array(X,np.float32),np.array(Y),perm=(arm=='shuffled')); R={}
    for i,d in enumerate(EV):
        if not ELIG(d): continue
        a,b=feat(d,d['A'],arm),feat(d,d['B'],arm)
        if a is None or b is None: R[i]=dict(t=d['t'],swap=d['swap'],ok=0.5); continue   # ineligible under this arm only by mask quantisation: scored as chance
        la,lb=f(a[None])[0],f(b[None])[0]; s=(la[oi[d['A']]]+lb[oi[d['B']]])-(la[oi[d['B']]]+lb[oi[d['A']]]); R[i]=dict(t=d['t'],swap=d['swap'],ok=float(s>0))
    return R
ARMS=['teacher14','teacher7','rgb14','rgb7','pixrgb','position','shuffled']; RES={a:run(a) for a in ARMS}
keys=sorted(RES['teacher14']); tasks=sorted({RES['teacher14'][k]['t'] for k in keys}); rng=np.random.default_rng(20261201)
draws=[rng.choice(len(tasks),len(tasks)) for _ in range(20000)]
def acc(arm,sw,sel=None):
    by={t:[RES[arm][k]['ok'] for k in keys if RES[arm][k]['t']==t and RES[arm][k]['swap']==sw] for t in tasks}
    pt=np.mean(sum(by.values(),[])); bs=[np.mean(sum((by[tasks[i]] for i in dr),[]) or [np.nan]) for dr in draws]; return pt,np.nanpercentile(bs,[2.5,97.5])
def gain(f,c,sw):
    by={t:[RES[f][k]['ok']-RES[c][k]['ok'] for k in keys if RES[f][k]['t']==t and RES[f][k]['swap']==sw] for t in tasks}
    pt=np.mean(sum(by.values(),[])); bs=[np.mean(sum((by[tasks[i]] for i in dr),[]) or [np.nan]) for dr in draws]; return pt,np.nanpercentile(bs,[2.5,97.5])
print('eligible pairs',{sw:sum(1 for k in keys if RES['teacher14'][k]['swap']==sw) for sw in '01'})
for a in ARMS: print(a,{sw:(round(acc(a,sw)[0],3),np.round(acc(a,sw)[1],3).tolist()) for sw in '01'})
verdict={}
for mod,(f,c) in {'teacher':('teacher14','teacher7'),'rgb':('rgb14','rgb7')}.items():
    rows={sw:(acc(f,sw),gain(f,c,sw)) for sw in '01'}
    loss=all(rows[sw][0][1][0]>0.75 and rows[sw][1][1][0]>0.10 for sw in '01'); excl=any(rows[sw][1][1][1]<=0.10 for sw in '01')
    verdict[mod]='material loss from coarsening' if loss else ('material gain excluded (some layout)' if excl else 'unresolved')
    print(mod,{sw:dict(H14=round(rows[sw][0][0],3),H14_lo=round(rows[sw][0][1][0],3),gain=round(rows[sw][1][0],3),gain_ci=np.round(rows[sw][1][1],3).tolist()) for sw in '01'},'->',verdict[mod])
print('shared teacher-and-RGB claim:', all(v=='material loss from coarsening' for v in verdict.values()))
