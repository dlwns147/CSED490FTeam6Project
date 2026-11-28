# Q17: si4v (self-imitation round 4, <=7.5 cm/s, g72) vs. si3v (g69), paired by checkpoint seed, scene seed and task. Rule in QUEUE.md Q17.
import json,glob,os,numpy as np
R='/SSD/dl_imp_vla/rt/'
def rate(f):
    X=[r for r in json.load(open(f))['rows'] if not (r['t_lift'] is not None and r['t_lift']<30)]
    return sum(r['ok'] for r in X),len(X),sum(r['t_lift'] is None for r in X)
for cell in ['rand_v10','tri_v5','tri_v0']:
    P=[]; S=[]
    for f in sorted(glob.glob(R+f'g72/_{cell}_s*_sc*_t*.json')):
        g=f.replace('/g72/','/g69/')
        if os.path.exists(g): P.append(rate(f)+rate(g)); S.append(int(f.split(cell+'_s')[1][0]))
    if not P: print(cell,'no pairs'); continue
    P=np.array(P,float); S=np.array(S); d=lambda A:100*(A[:,0].sum()/A[:,1].sum()-A[:,3].sum()/A[:,4].sum())
    rng=np.random.default_rng(0); B=[d(P[rng.integers(0,len(P),len(P))]) for _ in range(10000)]
    seeds='  '.join(f's{s}: {d(P[S==s]):+.0f}' for s in range(3) if (S==s).any())
    print(f'{cell}: files {len(P)}; si4v {100*P[:,0].sum()/P[:,1].sum():.1f} (n {int(P[:,1].sum())}, never lifted {100*P[:,2].sum()/P[:,1].sum():.1f}) vs si3v {100*P[:,3].sum()/P[:,4].sum():.1f} (n {int(P[:,4].sum())}); diff {d(P):+.1f} [{np.percentile(B,2.5):+.1f}, {np.percentile(B,97.5):+.1f}]  ({seeds})')
