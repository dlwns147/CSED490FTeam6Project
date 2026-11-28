# Q26: si3g4 with the 4x gripper (g82) vs. si3v with the normal gripper (g69), and vs. si3v with the 4x gripper (g78a). Rule in QUEUE.md Q26.
import json,glob,os,numpy as np
R='/SSD/dl_imp_vla/rt/'
def rate(f):
    X=[r for r in json.load(open(f))['rows'] if not (r['t_lift'] is not None and r['t_lift']<30)]
    return sum(r['ok'] for r in X),len(X)
for cell in ['rand_v10','tri_v5','tri_v0']:
    for ref,lab in [('g69/_','si3v normal gripper'),('g78a/gspeed4_','si3v 4x gripper')]:
        P=[]
        for f in sorted(glob.glob(R+f'g82/gspeed4_{cell}_*.json')):
            g=R+ref+cell+f.split(cell)[1]
            if os.path.exists(g): P.append(rate(f)+rate(g))
        if not P: continue
        P=np.array(P,float); d=lambda A:100*(A[:,0].sum()/A[:,1].sum()-A[:,2].sum()/A[:,3].sum())
        rng=np.random.default_rng(0); B=[d(P[rng.integers(0,len(P),len(P))]) for _ in range(10000)]
        print(f'{cell}: si3g4@4x {100*P[:,0].sum()/P[:,1].sum():.1f} (n {int(P[:,1].sum())}) vs {lab} {100*P[:,2].sum()/P[:,3].sum():.1f}; diff {d(P):+.1f} [{np.percentile(B,2.5):+.1f}, {np.percentile(B,97.5):+.1f}]')
