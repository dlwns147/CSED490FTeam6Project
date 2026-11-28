# Q18: under the release belt (--grel 0.06), is ours (si3v, g73a) still ahead of SmolVLA at zero latency (g73b)? Paired by scene seed and task;
# ours pooled over 3 checkpoint seeds. Also shows the same comparison on the standard belt (g69 vs g67). Rule in QUEUE.md Q18.
import json,glob,numpy as np
R='/SSD/dl_imp_vla/rt/'
def rate(f):
    X=[r for r in json.load(open(f))['rows'] if not (r['t_lift'] is not None and r['t_lift']<30)]
    return sum(r['ok'] for r in X),len(X)
for belt,ours,smol in [('release','g73a/grel0.06','g73b/*'),('standard','g69/','g67/*')]:
    for cell in ['rand_v10','tri_v5']:
        P=[]
        for f in sorted(glob.glob(R+f'{smol}_{cell}_s0_*.json')):
            sc,t=f.split('_sc')[1].split('_t'); t=t.split('.')[0]
            o=[rate(g) for g in glob.glob(R+f'{ours}_{cell}_s?_sc{sc}_t{t}.json')]
            if len(o)==3: P.append(list(np.array(o).sum(0))+list(rate(f)))
        if not P: print(belt,cell,'no pairs'); continue
        P=np.array(P,float); d=lambda A:100*(A[:,0].sum()/A[:,1].sum()-A[:,2].sum()/A[:,3].sum())
        rng=np.random.default_rng(0); B=[d(P[rng.integers(0,len(P),len(P))]) for _ in range(10000)]
        print(f'{belt:8} {cell}: files {len(P)}; ours {100*P[:,0].sum()/P[:,1].sum():.1f} (n {int(P[:,1].sum())}) vs SmolVLA {100*P[:,2].sum()/P[:,3].sum():.1f} (n {int(P[:,3].sum())}); ours - SmolVLA {d(P):+.1f} [{np.percentile(B,2.5):+.1f}, {np.percentile(B,97.5):+.1f}]')
