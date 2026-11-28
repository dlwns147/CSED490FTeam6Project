# Q11 probe A: is the motion gap latency or data? recipe at delay 0 (g63) vs delay 2 (g60 k=0), paired over task files. Rule in QUEUE.md Q11.
import json,glob,numpy as np
def rate(f):
    R=[r for r in json.load(open(f))['rows'] if not (r['t_lift'] is not None and r['t_lift']<30)]
    return sum(r['ok'] for r in R),len(R),sum(r['t_lift'] is None for r in R)
def boot(P,fn,n=10000):
    rng=np.random.default_rng(0); return [fn(P[rng.integers(0,len(P),len(P))]) for _ in range(n)]
R='/SSD/dl_imp_vla/rt/'
P=np.array([rate(f)+rate(f.replace('g63/d0_','g60/ff0_')) for f in sorted(glob.glob(R+'g63/d0_rand_v10_*.json'))],float)
lat=lambda A:100*(A[:,0].sum()/A[:,1].sum()-A[:,3].sum()/A[:,4].sum())
B=boot(P,lat); print(f'random 10: d0 {100*P[:,0].sum()/P[:,1].sum():.1f} (n {int(P[:,1].sum())}, never lifted {100*P[:,2].sum()/P[:,1].sum():.1f}) vs d2 {100*P[:,3].sum()/P[:,4].sum():.1f} (n {int(P[:,4].sum())}, never lifted {100*P[:,5].sum()/P[:,4].sum():.1f}); latency share {lat(P):+.1f} [{np.percentile(B,2.5):+.1f}, {np.percentile(B,97.5):+.1f}]')
Q=np.array([rate(f)+rate(f.replace('_tri_v0_','_rand_v10_')) for f in sorted(glob.glob(R+'g63/d0_tri_v0_*.json'))],float)
mc=lambda A:100*(A[:,0].sum()/A[:,1].sum()-A[:,3].sum()/A[:,4].sum())
B=boot(Q,mc); print(f'zero delay: still {100*Q[:,0].sum()/Q[:,1].sum():.1f} (n {int(Q[:,1].sum())}) vs random 10 {100*Q[:,3].sum()/Q[:,4].sum():.1f}; motion cost at zero delay {mc(Q):+.1f} [{np.percentile(B,2.5):+.1f}, {np.percentile(B,97.5):+.1f}]')
