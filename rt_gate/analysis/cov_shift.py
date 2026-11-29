# Covariate shift (P-BCVP mechanism measure, pre-registered 2026-11-29): for agentview features of test frames (30 deg orbit, each head's own
# rollouts), the L2 distance to the nearest training frame of each collected round (random 40k-frame subsample per round, same features).
#   python cov_shift.py "TEST_GLOB_head1" ... -- ROUND_DIR1 ROUND_DIR2 ...
import numpy as np,torch,glob,sys
a=sys.argv[1:]; k=a.index('--'); tests,rounds=a[:k],a[k+1:]; dev='cuda:1'; rng=np.random.default_rng(0)
def load(g,n):
    X=np.concatenate([np.load(f)['F'][:,0].reshape(-1,49*64) for f in sorted(glob.glob(g))]); return torch.tensor(X[rng.choice(len(X),min(n,len(X)),replace=False)],device=dev).float()
R={r:load(r+'/*.npz',40000) for r in rounds}
for t in tests:
    Q=load(t,3000); out=[]
    for r,X in R.items():
        d=torch.cat([torch.cdist(Q[i:i+500],X).min(1).values for i in range(0,len(Q),500)]); out.append('%s median %.2f p90 %.2f'%(r.split('/')[-1],d.median(),d.quantile(0.9)))
    print(t.split('/')[-1],'|',' | '.join(out))
