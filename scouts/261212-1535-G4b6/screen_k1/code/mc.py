# MC projection of the clustered upper 95% endpoint of S=mean_c (pb-pf)^2 under zero shift (pb=pf=p_c)
import numpy as np, itertools, json, sys
rng=np.random.default_rng(20261201)
m1,m2=0.137,0.253/6   # E[2p(1-p)], E[(2p(1-p))^2] from the 60 Language/Robot cells (pooled draws)
from scipy import stats
def mom(w,a,n=200000):
    p=np.random.default_rng(1).beta(a,a,n); sd=2*p*(1-p); return (1-w)*sd.mean(),(1-w)*(sd**2).mean()
best=None
for a in np.linspace(0.05,3,60):
    for w in np.linspace(0,0.95,96):
        x,y=mom(w,a,20000); e=(x-m1)**2/m1**2+(y-m2)**2/m2**2
        if best is None or e<best[0]: best=(e,w,a)
_,w,a=best; print('fit: mass at p in{0,1}: %.2f, Beta(%.2f,%.2f) else; moments'%(w,a,a),mom(w,a))
N=210; fam=np.repeat(np.arange(7),30)
def one(nb,nf,reps=1500,boot=400):
    ends_cell=[];ends_fam=[];sh=[]
    for r in range(reps):
        p=np.where(rng.random(N)<w,(rng.random(N)<0.8).astype(float),rng.beta(a,a,N))
        B=rng.binomial(nb,p);F=rng.binomial(nf,p)
        Ub=B*(B-1)/(nb*(nb-1)) if nb>1 else np.nan; Uf=F*(F-1)/(nf*(nf-1))
        s=Ub-2*B*F/(nb*nf)+Uf; sh.append(s.mean())
        # cell-clustered bootstrap SE
        ix=rng.integers(0,N,(boot,N)); se=s[ix].mean(1).std(ddof=1)
        ends_cell.append(s.mean()+1.645*se)
        fm=np.array([s[fam==f].mean() for f in range(7)]); ix=rng.integers(0,7,(boot,7)); se=fm[ix].mean(1).std(ddof=1)
        ends_fam.append(s.mean()+1.645*se)
    e=np.array(ends_cell);f=np.array(ends_fam)
    return dict(nb=nb,nf=nf,mean_S=float(np.mean(sh)),sd_S=float(np.std(sh)),end_cell_med=float(np.median(e)),end_cell_p90=float(np.percentile(e,90)),P_end_cell_lt_0p03=float((e<0.03).mean()),end_fam_med=float(np.median(f)),P_end_fam_lt_0p03=float((f<0.03).mean()))
res=[one(nb,nf) for nb,nf in [(2,2),(2,4),(2,8),(3,3),(3,8),(4,4),(4,8),(5,5)]]
for r in res: print({k:round(v,4) for k,v in r.items()})
json.dump(dict(w=w,a=a,res=res),open('scouts/261212-1535-G4b6/screen_k1/code/mc_out.json','w'),indent=1)
