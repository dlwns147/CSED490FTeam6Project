# Q24: faster gripper (k = 4, 2) vs. normal (g69), policy si3v unchanged, paired by seed / scene / task. Rule in QUEUE.md Q24.
import json,glob,os,numpy as np
R='/SSD/dl_imp_vla/rt/'
def rate(f):
    X=[r for r in json.load(open(f))['rows'] if not (r['t_lift'] is not None and r['t_lift']<30)]
    return sum(r['ok'] for r in X),len(X),sum(r['t_lift'] is None for r in X)
for d,tag,cell in [('g78a','gspeed4','rand_v10'),('g78b','gspeed2','rand_v10'),('g78a','gspeed4','tri_v0')]:
    P=[]
    for f in sorted(glob.glob(R+f'{d}/{tag}_{cell}_*.json')):
        g=R+'g69/_'+cell+f.split(cell)[1]
        if os.path.exists(g): P.append(rate(f)+rate(g))
    if not P: print(tag,cell,'no pairs'); continue
    P=np.array(P,float); dd=lambda A:100*(A[:,0].sum()/A[:,1].sum()-A[:,3].sum()/A[:,4].sum())
    rng=np.random.default_rng(0); B=[dd(P[rng.integers(0,len(P),len(P))]) for _ in range(10000)]
    print(f'{tag} {cell}: files {len(P)}; fast {100*P[:,0].sum()/P[:,1].sum():.1f} (n {int(P[:,1].sum())}, never lifted {100*P[:,2].sum()/P[:,1].sum():.1f}) vs normal {100*P[:,3].sum()/P[:,4].sum():.1f} (never lifted {100*P[:,5].sum()/P[:,4].sum():.1f}); diff {dd(P):+.1f} [{np.percentile(B,2.5):+.1f}, {np.percentile(B,97.5):+.1f}]')
