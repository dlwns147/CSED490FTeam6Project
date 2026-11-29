# Episode-cluster bootstrap for P-CSHIFT-PH: per test episode, (BC-round distance - DAgger-round distance) median gap, post-close minus pre-close.
#   python cov_shift_phase_ci.py "TEST_GLOB" DAGGER_ROUND_DIR BC_ROUND_DIR
import numpy as np,torch,glob,sys
dev='cuda:3'; rng=np.random.default_rng(0)
def frames(g):
    out=[]
    for f in sorted(glob.glob(g)):
        z=np.load(f); e=z['ep']; cl=z['act'][:,6]>0; F=z['F'][:,0].reshape(len(e),-1)
        for x in np.unique(e):
            m=np.where(e==x)[0]; c=np.where(cl[m])[0]; t0=c[0] if len(c) else len(m)
            ph=np.r_[np.zeros(t0),np.ones(len(m)-t0)]; out.append((f+str(x),F[m],ph))
    return out
def train(d,ph,n=30000):
    X=[F[p==ph] for _,F,p in frames(d+'/*.npz')]; X=np.concatenate(X); return torch.tensor(X[rng.choice(len(X),min(n,len(X)),replace=False)],device=dev).float()
A,B=sys.argv[2],sys.argv[3]; T={(r,ph):train(r,ph) for r in (A,B) for ph in (0,1)}
E=[]
for key,F,ph in frames(sys.argv[1]):
    Q=torch.tensor(F,device=dev).float(); row=[]
    for p in (0,1):
        q=Q[torch.tensor(ph==p,device=dev)]
        if len(q)==0: row.append(np.nan); continue
        da=torch.cdist(q,T[(A,p)]).min(1).values.median().item(); db=torch.cdist(q,T[(B,p)]).min(1).values.median().item(); row.append(db-da)
    E.append(row)
E=np.array(E); E=E[~np.isnan(E).any(1)]; did=E[:,1]-E[:,0]
bs=[did[rng.integers(0,len(did),len(did))].mean() for _ in range(5000)]
print(sys.argv[1].split('/')[-1],'episodes',len(E),'gap(BC-DAgger) pre %.2f post %.2f | post-pre %.2f [%.2f, %.2f]'%(E[:,0].mean(),E[:,1].mean(),did.mean(),*np.percentile(bs,[2.5,97.5])))
