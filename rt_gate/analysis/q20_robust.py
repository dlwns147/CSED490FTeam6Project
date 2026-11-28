# Q20: si3v vs si2 under camera noise (2%) and blur (1.5 px), paired by seed / scene / task. Rule in QUEUE.md Q20.
import json,glob,os,numpy as np
R='/SSD/dl_imp_vla/rt/'
def rate(f):
    X=[r for r in json.load(open(f))['rows'] if not (r['t_lift'] is not None and r['t_lift']<30)]
    return sum(r['ok'] for r in X),len(X)
for cond in ['pnoise0.02','pblur1.5']:
    for cell in ['tri_v0','rand_v5']:
        P=[]
        for f in sorted(glob.glob(R+f'g76_si3v_{cond}/{cond}_{cell}_*.json')):
            g=f.replace('g76_si3v_','g76_si2_')
            if os.path.exists(g): P.append(rate(f)+rate(g))
        if not P: print(cond,cell,'no pairs'); continue
        P=np.array(P,float); d=lambda A:100*(A[:,0].sum()/A[:,1].sum()-A[:,2].sum()/A[:,3].sum())
        rng=np.random.default_rng(0); B=[d(P[rng.integers(0,len(P),len(P))]) for _ in range(10000)]
        print(f'{cond:10} {cell}: files {len(P)}; si3v {100*P[:,0].sum()/P[:,1].sum():.1f} (n {int(P[:,1].sum())}) vs si2 {100*P[:,2].sum()/P[:,3].sum():.1f} (n {int(P[:,3].sum())}); diff {d(P):+.1f} [{np.percentile(B,2.5):+.1f}, {np.percentile(B,97.5):+.1f}]')
