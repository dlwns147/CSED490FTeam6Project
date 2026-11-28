# Q30: recent baselines in our harness vs ours (si3v, delay 2; g69), paired by scene seed and task. Rule in QUEUE.md Q30.
#   python q30_baselines.py g88 MINERVA     python q30_baselines.py g89 TurboVLA
import json,glob,os,sys,numpy as np
R='/SSD/dl_imp_vla/rt/'; D=sys.argv[1]; NAME=sys.argv[2] if len(sys.argv)>2 else D
def rate(f):
    X=[r for r in json.load(open(f))['rows'] if not (r['t_lift'] is not None and r['t_lift']<30)]
    return sum(r['ok'] for r in X),len(X)
for setting in ['d2','d0']:
    for cell in ['tri_v0','tri_v5','rand_v10']:
        for ours_lab,seeds in [('ours 3 seeds','?'),('ours seed 0','0')]:
            P=[]
            for f in sorted(glob.glob(R+f'{D}/{setting}_{cell}_sc*_t*.json')):
                sc,t=f.split('_sc')[1].split('_t'); t=t.split('.')[0]
                o=[rate(g) for g in glob.glob(R+f'g69/_{cell}_s{seeds}_sc{sc}_t{t}.json')]
                if o: P.append(list(np.array(o).sum(0))+list(rate(f)))
            if not P: continue
            P=np.array(P,float); d=lambda A:100*(A[:,0].sum()/A[:,1].sum()-A[:,2].sum()/A[:,3].sum())
            rng=np.random.default_rng(0); B=[d(P[rng.integers(0,len(P),len(P))]) for _ in range(10000)]
            print(f'{NAME} {setting} {cell}: {NAME} {100*P[:,2].sum()/P[:,3].sum():.1f} (n {int(P[:,3].sum())}) vs {ours_lab} {100*P[:,0].sum()/P[:,1].sum():.1f}; ours - {NAME} {d(P):+.1f} [{np.percentile(B,2.5):+.1f}, {np.percentile(B,97.5):+.1f}]')
