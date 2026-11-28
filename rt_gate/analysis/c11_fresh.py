# C11: fresh belt seeds 5000-8000 (g94) - ours (si3v, 3 seeds) vs. each baseline, moving cells; bootstrap clustered by task x placement
# (each cluster = one task file per placement, with all of ours' seeds inside it). Compare with the original estimate on belt seeds 1000-4000.
import json,glob,os,sys,numpy as np
R='/SSD/dl_imp_vla/rt/'
def rate(f):
    X=[r for r in json.load(open(f))['rows'] if not (r['t_lift'] is not None and r['t_lift']<30)]
    return sum(r['ok'] for r in X),len(X)
def boot(P,rng=np.random.default_rng(0)):
    d=lambda A:100*(A[:,0].sum()/A[:,1].sum()-A[:,2].sum()/A[:,3].sum()); B=[d(P[rng.integers(0,len(P),len(P))]) for _ in range(10000)]
    return d(P),np.percentile(B,2.5),np.percentile(B,97.5)
for name in sys.argv[1:] or ['minerva']:
    for cell in ['tri_v5','rand_v10']:
        P=[]
        for f in sorted(glob.glob(R+f'g94/{name}_{cell}_sc*_t*.json')):
            sc,t=f.split('_sc')[1].split('_t'); t=t.split('.')[0]
            o=[rate(g) for g in glob.glob(R+f'g94/ours_{cell}_s?_sc{sc}_t{t}.json')]
            if len(o)==3: P.append(list(np.array(o).sum(0))+list(rate(f)))
        if not P: print(name,cell,'no pairs'); continue
        P=np.array(P,float); d,lo,hi=boot(P)
        print(f'fresh seeds  {cell}: ours {100*P[:,0].sum()/P[:,1].sum():.1f} vs {name} {100*P[:,2].sum()/P[:,3].sum():.1f} (clusters {len(P)}): ours - {name} {d:+.1f} [{lo:+.1f}, {hi:+.1f}]')
