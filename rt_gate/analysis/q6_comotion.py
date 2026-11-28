# Q6: k=0.5 oracle co-motion vs k=0, paired over task files (same ckpt seed, scene seed, task). Rule fixed in QUEUE.md Q6.
#   python q6_comotion.py [--counts]
import json,glob,sys,re,numpy as np
G='/SSD/dl_imp_vla/rt/g60/'
def rate(f):
    R=[r for r in json.load(open(f))['rows'] if not (r['t_lift'] is not None and r['t_lift']<30)]
    return sum(r['ok'] for r in R),len(R)
for cell in ['rand_v10','tri_v5']:
    P=[]
    for f in sorted(glob.glob(G+f'ff0_{cell}_*.json')):
        g=f.replace('/ff0_','/ff0.5_')
        try: P.append(rate(f)+rate(g))
        except FileNotFoundError: pass
    P=np.array(P,dtype=float)
    if '--counts' in sys.argv or len(P)==0: print(cell,'paired files',len(P)); continue
    d=lambda A: 100*(A[:,2].sum()/A[:,3].sum()-A[:,0].sum()/A[:,1].sum())
    rng=np.random.default_rng(0); B=[d(P[rng.integers(0,len(P),len(P))]) for _ in range(10000)]
    print(f'{cell}: files {len(P)}, n k0 {int(P[:,1].sum())} k0.5 {int(P[:,3].sum())}, success k0 {100*P[:,0].sum()/P[:,1].sum():.1f} k0.5 {100*P[:,2].sum()/P[:,3].sum():.1f}, diff {d(P):+.1f} [{np.percentile(B,2.5):+.1f}, {np.percentile(B,97.5):+.1f}]')
