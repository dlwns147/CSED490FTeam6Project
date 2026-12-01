# P-SEL (QUEUE 2026-12-01): instruction-conditioned vs. name-blind cell selectors on the deployed 7x7x64 feature map (g342 dumps).
import glob,json,sys,numpy as np,torch,torch.nn as nn,open_clip
G=sys.argv[1] if len(sys.argv)>1 else '/SSD/dl_imp_vla/rt/g342'; dev='cuda:0'; torch.manual_seed(0); np.random.seed(0)
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); m.eval(); tok=open_clip.get_tokenizer('RN50')
TXT={}
def txt(n):
    if n not in TXT:
        s='pick up the '+n.rsplit('_',1)[0].replace('_',' ')+' and place it in the basket'
        with torch.no_grad(): TXT[n]=torch.nn.functional.normalize(m.encode_text(tok([s]).to(dev)).float(),dim=-1)[0].cpu()
    return TXT[n]
def load(split):
    out=[]
    for f in sorted(glob.glob(f'{G}/{split}_s*_t*_ep*.npz')):
        z=np.load(f); t=int(f.split('_t')[1].split('_')[0]); out.append(dict(t=t,F=z['F'].astype(np.float32),names=list(z['names']),M=z['masks'],A=str(z['A']),B=str(z['B']),swap=str(z['swap'])))
    return out
TR,EV=load('tr'),load('ev'); print('train frames',len(TR),'eval frames',len(EV))
def examples(D,names_fn):
    X,T,Y=[],[],[]
    for d in D:
        for n in names_fn(d):
            i=d['names'].index(n); y=d['M'][i]; 
            if y.sum()<=0: continue
            X.append(d['F']); T.append(txt(n)); Y.append(y/y.sum())
    return torch.tensor(np.stack(X)),torch.stack(T),torch.tensor(np.stack(Y),dtype=torch.float32)
Xtr,Ttr,Ytr=examples(TR,lambda d:d['names']); print('train examples',len(Xtr))
class Sel(nn.Module):
    def __init__(s,blind):
        super().__init__(); s.blind=blind; s.ft=nn.Linear(1024,64); s.mlp=nn.Sequential(nn.Linear(64+64+2,128),nn.ReLU(),nn.Linear(128,1))
        g=torch.stack(torch.meshgrid(torch.linspace(-1,1,7),torch.linspace(-1,1,7),indexing='ij'),-1).reshape(49,2); s.register_buffer('g',g)
    def forward(s,F,T):
        t=s.ft(T*(0 if s.blind else 1))[:,None].expand(-1,49,-1)
        return s.mlp(torch.cat([F,F*t,s.g[None].expand(F.shape[0],-1,-1)],-1))[...,0]
def fit(blind):
    torch.manual_seed(0); net=Sel(blind).to(dev); op=torch.optim.Adam(net.parameters(),1e-3); X,T,Y=Xtr.to(dev),Ttr.to(dev),Ytr.to(dev)
    for it in range(3000):
        ix=torch.randint(0,len(X),(256,),device=dev); lo=net(X[ix],T[ix]); loss=-(Y[ix]*torch.log_softmax(lo,-1)).sum(-1).mean()
        op.zero_grad(); loss.backward(); op.step()
    return net.eval()
def pick(net,F,n):
    with torch.no_grad(): return int(net(torch.tensor(F)[None].to(dev),txt(n)[None].to(dev))[0].argmax())
def hit(d,n,c):
    y=d['M'][d['names'].index(n)]; return bool(y[c]>=0.25*y.max() and y.max()>0)
res={}
for nm,blind in (('COND',False),('BLIND',True)):
    net=fit(blind); R=[]
    for d in EV:
        cA,cB=pick(net,d['F'],d['A']),pick(net,d['F'],d['B']); R.append(dict(t=d['t'],swap=d['swap'],hA=hit(d,d['A'],cA),hB=hit(d,d['B'],cB),A=d['A'],B=d['B']))
    res[nm]=R
rng=np.random.default_rng(20261201); tasks=sorted({r['t'] for r in EV})
def boot(f):
    by={t:[f(r) for r in R_ if r['t']==t] for t in tasks}
    v=np.mean(sum(by.values(),[])); bs=[np.mean(sum((by[tasks[i]] for i in rng.choice(len(tasks),len(tasks))),[])) for _ in range(20000)]; return round(float(v),3),np.round(np.percentile(bs,[2.5,97.5]),3).tolist()
out={}
for nm,R_ in res.items():
    o={}
    for sw in ('0','1'): 
        R2=[r for r in R_ if r['swap']==sw]; by={t:[x for r in R2 if r['t']==t for x in (r['hA'],r['hB'])] for t in tasks}
        bs=[np.mean(sum((by[tasks[i]] for i in rng.choice(len(tasks),len(tasks))),[])) for _ in range(20000)]
        o[f'H_swap{sw}']=(round(float(np.mean(sum(by.values(),[]))),3),np.round(np.percentile(bs,[2.5,97.5]),3).tolist())
    R_c=R_; o['C']=boot(lambda r:float(r['hA'] and r['hB'])); out[nm]=o; print(nm,o)
by={t:[float(a['hA'] and a['hB'])-float(b['hA'] and b['hB']) for a,b in zip(res['COND'],res['BLIND']) if a['t']==t] for t in tasks}
bs=[np.mean(sum((by[tasks[i]] for i in rng.choice(len(tasks),len(tasks))),[])) for _ in range(20000)]
dC=(round(float(np.mean(sum(by.values(),[]))),3),np.round(np.percentile(bs,[2.5,97.5]),3).tolist()); print('C_COND - C_BLIND',dC)
po={}
for r in res['COND']:
    for k,n in (('hA','A'),('hB','B')): po.setdefault(r[n],[]).append(r[k])
print('COND per-object hit',{k:round(float(np.mean(v)),2) for k,v in po.items()})
c=out['COND']; ok=all(c[f'H_swap{s}'][0]>=0.75 and c[f'H_swap{s}'][1][0]>0.5 for s in '01') and c['C'][0]>=0.60 and c['C'][1][0]>0.25 and dC[0]>=0.15 and dC[1][0]>0
print('GATE','PASS' if ok else 'FAIL'); json.dump(dict(out=out,dC=dC,passed=ok),open(f'{G}/p_sel_result.json','w'),indent=1)
