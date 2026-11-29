# Phase-resolved covariate shift (P-CSHIFT-PH, pre-registered 2026-11-29): like cov_shift.py, but test and training frames are split at
# each episode's first gripper-close command (act[:,6] > 0) into pre-close (approach) and post-close (execution) frames, and each test
# phase is compared with the same phase of each training round.
#   python cov_shift_phase.py "TEST_GLOB" ... -- ROUND_DIR ...
import numpy as np,torch,glob,sys
a=sys.argv[1:]; k=a.index('--'); tests,rounds=a[:k],a[k+1:]; dev='cuda:3'; rng=np.random.default_rng(0)
def load(g,n):
    P={'pre':[],'post':[]}
    for f in sorted(glob.glob(g)):
        z=np.load(f); e=z['ep']; cl=z['act'][:,6]>0; F=z['F'][:,0].reshape(len(e),-1)
        for x in np.unique(e):
            m=np.where(e==x)[0]; c=np.where(cl[m])[0]; t0=c[0] if len(c) else len(m)
            P['pre'].append(F[m[:t0]]); P['post'].append(F[m[t0:]])
    out={}
    for ph,v in P.items():
        X=np.concatenate(v) if v else np.zeros((0,49*64)); out[ph]=torch.tensor(X[rng.choice(len(X),min(n,len(X)),replace=False)],device=dev).float()
    return out
R={r:load(r+'/*.npz',30000) for r in rounds}
for t in tests:
    Q=load(t,2000); s=[]
    for ph in ('pre','post'):
        for r,X in R.items():
            if len(Q[ph])==0 or len(X[ph])==0: continue
            d=torch.cat([torch.cdist(Q[ph][i:i+500],X[ph]).min(1).values for i in range(0,len(Q[ph]),500)])
            s.append('%s->%s median %.1f (n %d)'%(ph,r.split('/')[-1],d.median(),len(Q[ph])))
    print(t.split('/')[-1],'|',' | '.join(s))
