# Q27: speed curve under the release belt (--grel 0.06): ours (si3v, 3 seeds pooled) vs SmolVLA zero latency E=1, paired by scene seed and task.
# 2.5 / 5 / 7.5 cm/s from g83a/g83b, 5 / 10 cm/s also from g73a/g73b. Rule in QUEUE.md Q27.
import json,glob,numpy as np
R='/SSD/dl_imp_vla/rt/'
def rate(f):
    X=[r for r in json.load(open(f))['rows'] if not (r['t_lift'] is not None and r['t_lift']<30)]
    return sum(r['ok'] for r in X),len(X)
for d_ours,d_smol,v in [('g83a','g83b','2.5'),('g83a','g83b','5'),('g73a','g73b','5'),('g83a','g83b','7.5'),('g73a','g73b','10')]:
    P=[]
    for f in sorted(glob.glob(R+f'{d_smol}/*_rand_v{v}_s0_*.json')):
        sc,t=f.split('_sc')[1].split('_t'); t=t.split('.')[0]
        o=[rate(g) for g in glob.glob(R+f'{d_ours}/grel0.06_rand_v{v}_s?_sc{sc}_t{t}.json')]
        if len(o)==3: P.append(list(np.array(o).sum(0))+list(rate(f)))
    if not P: print(v,d_ours,'no pairs'); continue
    P=np.array(P,float); dd=lambda A:100*(A[:,0].sum()/A[:,1].sum()-A[:,2].sum()/A[:,3].sum())
    rng=np.random.default_rng(0); B=[dd(P[rng.integers(0,len(P),len(P))]) for _ in range(10000)]
    print(f'v{v} ({d_ours}): files {len(P)}; ours {100*P[:,0].sum()/P[:,1].sum():.1f} (n {int(P[:,1].sum())}) vs SmolVLA {100*P[:,2].sum()/P[:,3].sum():.1f} (n {int(P[:,3].sum())}); diff {dd(P):+.1f} [{np.percentile(B,2.5):+.1f}, {np.percentile(B,97.5):+.1f}]')
