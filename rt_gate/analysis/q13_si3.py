# Q13: self-imitation round 3 (si3, g68) vs. the recipe si2, paired by checkpoint seed, scene seed and task. Rule in QUEUE.md Q13.
import json,glob,os,numpy as np
R='/SSD/dl_imp_vla/rt/'
def rate(f):
    X=[r for r in json.load(open(f))['rows'] if not (r['t_lift'] is not None and r['t_lift']<30)]
    return sum(r['ok'] for r in X),len(X),sum(r['t_lift'] is None for r in X)
for cell,ref in [('rand_v10','g60/ff0_rand_v10'),('tri_v5','g60/ff0_tri_v5'),('tri_v0','g68b/_tri_v0')]:
    P=[]
    for f in sorted(glob.glob(R+f'g68/_{cell}_s*_sc*_t*.json')):
        g=R+ref+f.split(cell)[1]
        if os.path.exists(g): P.append(rate(f)+rate(g))
    if not P: print(cell,'no pairs yet'); continue
    P=np.array(P,float); d=lambda A:100*(A[:,0].sum()/A[:,1].sum()-A[:,3].sum()/A[:,4].sum())
    rng=np.random.default_rng(0); B=[d(P[rng.integers(0,len(P),len(P))]) for _ in range(10000)]
    print(f'{cell}: files {len(P)}; si3 {100*P[:,0].sum()/P[:,1].sum():.1f} (n {int(P[:,1].sum())}, never lifted {100*P[:,2].sum()/P[:,1].sum():.1f}) vs si2 {100*P[:,3].sum()/P[:,4].sum():.1f} (n {int(P[:,4].sum())}, never lifted {100*P[:,5].sum()/P[:,4].sum():.1f}); diff {d(P):+.1f} [{np.percentile(B,2.5):+.1f}, {np.percentile(B,97.5):+.1f}]')
