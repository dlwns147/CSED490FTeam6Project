# Q28 decision: held-out evaluation of the selected PPO checkpoint (g84) vs si3v seed 0 (g69 s0 files), paired by scene seed and task. Rule in QUEUE.md Q28.
import json,glob,os,sys,numpy as np
R='/SSD/dl_imp_vla/rt/'; D=sys.argv[1] if len(sys.argv)>1 else 'g84'
def rate(f):
    X=[r for r in json.load(open(f))['rows'] if not (r['t_lift'] is not None and r['t_lift']<30)]
    return sum(r['ok'] for r in X),len(X)
for cell in ['rand_v10','tri_v5','tri_v0']:
    P=[]
    for f in sorted(glob.glob(R+f'{D}/_{cell}_s0_*.json')):
        g=R+'g69/_'+cell+f.split(cell)[1]
        if os.path.exists(g): P.append(rate(f)+rate(g))
    if not P: print(cell,'no pairs'); continue
    P=np.array(P,float); d=lambda A:100*(A[:,0].sum()/A[:,1].sum()-A[:,2].sum()/A[:,3].sum())
    rng=np.random.default_rng(0); B=[d(P[rng.integers(0,len(P),len(P))]) for _ in range(10000)]
    print(f'{cell}: files {len(P)}; PPO {100*P[:,0].sum()/P[:,1].sum():.1f} (n {int(P[:,1].sum())}) vs si3v seed0 {100*P[:,2].sum()/P[:,3].sum():.1f}; diff {d(P):+.1f} [{np.percentile(B,2.5):+.1f}, {np.percentile(B,97.5):+.1f}]')
