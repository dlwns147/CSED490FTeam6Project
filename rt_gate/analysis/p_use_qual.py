# P-USE qualification (QUEUE 2026-12-01 18:15, Codex round 17): a frozen identity decoder on the deployed 64-d student features must assign A / B
# correctly on the decision frames (task-cluster lower bound > 0.75 per layout) before the A<->B core-cell exchange, and reversed after it.
# Decoder: linear softmax over the object vocabulary on mask-weighted agentview cell features (as P-GRID), fitted on the g343 training split
# (sim float student features, init 0-?), frozen before any decision frame is read. argv: decision frame dir, [HEF npz]
import glob,sys,os,numpy as np,torch
G=sys.argv[1]; HEF={}; CORE=os.environ.get('QUAL_CORE','1')=='1'  # 1: decode each object's core (argmax-mask) cell, the exchanged unit
if len(sys.argv)>2: _h=np.load(sys.argv[2]); HEF={str(f):F[0] for f,F in zip(_h['files'],_h['F_hef'])}  # agentview HEF map
def mw(F,w):
    if CORE: return F[int(w.argmax())]
    w=w/w.sum(); return (w[:,None]*F).sum(0)
X,Y,objs=[],[],set()
TR=sorted(glob.glob('/SSD/dl_imp_vla/rt/g343/tr_s*_t*_ep*.npz'))
for f in TR: objs|=set(np.load(f)['names'].tolist())
for f in sorted(glob.glob(f'{G}/use_s*_t*_ep*.npz')): objs|=set(np.load(f)['names'].tolist())
objs=sorted(objs); oi={n:i for i,n in enumerate(objs)}
for f in TR:
    z=np.load(f); F=z['F'].astype(np.float32)
    for i,n in enumerate(z['names']):
        if z['masks'][i].sum()>0: X.append(mw(F,z['masks'][i])); Y.append(oi[str(n)])
X=np.array(X,np.float32); Y=np.array(Y); mu,sd=X.mean(0),X.std(0)+1e-6; torch.manual_seed(0)
net=torch.nn.Linear(64,len(objs)); op=torch.optim.Adam(net.parameters(),1e-2,weight_decay=1e-3); Xt=torch.tensor((X-mu)/sd); Yt=torch.tensor(Y)
for _ in range(1500): l=torch.nn.functional.cross_entropy(net(Xt),Yt); op.zero_grad(); l.backward(); op.step()
lp=lambda x:torch.log_softmax(net(torch.tensor((x-mu)/sd,dtype=torch.float32)),-1).detach().numpy()
print('decoder train frames',len(TR),'objects',len(X),'train acc %.3f'%(lp(X).argmax(1)==Y).mean())
rows=[]
for f in sorted(glob.glob(f'{G}/use_s*_t*_ep*.npz')):
    z=np.load(f); names=list(z['names']); lbl=z['lbl']; A,B=str(z['A']),str(z['B']); M=z['masks']
    npx={n:int((lbl==i).sum()) for i,n in enumerate(names)}
    if npx.get(A,0)<20 or npx.get(B,0)<20: continue
    cA,cB=int(M[names.index(A)].argmax()),int(M[names.index(B)].argmax())
    if cA==cB: continue
    if HEF and f not in HEF: continue
    F=(HEF[f] if HEF else z['F']).astype(np.float32); wA,wB=M[names.index(A)],M[names.index(B)]
    def asg(F):
        a,b=lp(np.stack([mw(F,wA),mw(F,wB)])); return (a[oi[A]]+b[oi[B]])-(a[oi[B]]+b[oi[A]])
    Fx=F.copy(); Fx[[cA,cB]]=F[[cB,cA]]; s0,s1=asg(F),asg(Fx)
    rows.append(dict(t=int(f.split('_t')[1].split('_')[0]),swap=str(z['swap']),ok=float(s0>0 and s1<0),pre=float(s0>0),post=float(s1<0)))
rng=np.random.default_rng(20261201)
for sw in '01':
    R=[r for r in rows if r['swap']==sw]; tasks=sorted({r['t'] for r in R}); by={t:[r['ok'] for r in R if r['t']==t] for t in tasks}
    bs=[np.mean(sum((by[tasks[i]] for i in rng.choice(len(tasks),len(tasks))),[])) for _ in range(20000)]
    print('layout',sw,'n',len(R),'tasks',len(tasks),'qualified (correct before and reversed after) %.3f CI %s | correct before %.3f | reversed after %.3f | QUALIFIES %s'%(np.mean(sum(by.values(),[])),np.round(np.percentile(bs,[2.5,97.5]),3),np.mean([r['pre'] for r in R]),np.mean([r['post'] for r in R]),np.percentile(bs,2.5)>0.75))
