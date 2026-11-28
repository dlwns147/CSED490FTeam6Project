# T1 rule (QUEUE 2026-11-22 17:57 UTC): confound if [drop 0 -> L on the standard belt] - [drop 0 -> L on the release belt] > 10
# points with cluster-bootstrap CI > 0. pi0.5, sync stop-and-think, 10 cm/s random belt, fresh seeds, no exclusion.
# Standard: g130 pi05_std_sync{0,2,4}; release: g127 (d0) and g130 pi05_rel_sync{2,4}. Clusters = (init0, task), seed sets nested.
import sys,json,glob,collections,numpy as np
R='/SSD/dl_imp_vla/rt/'
def cells(pat):
    C=collections.defaultdict(lambda:[0,0])
    for f in glob.glob(R+pat+'_sc*_t*.json'):
        sc,t=f.split('_sc')[-1].split('_t'); k=((int(sc)//1000-1)%4,int(t.split('.')[0]))
        for r in json.load(open(f))['rows']: C[k][0]+=r['ok']; C[k][1]+=1
    return C
s0,r0=cells('g130/pi05_std_sync0_rand_v10'),cells('g127/pi05_grel_rand_v10')
for d,L in [(2,'100 ms'),(4,'200 ms')]:
    sd,rd=cells(f'g130/pi05_std_sync{d}_rand_v10'),cells(f'g130/pi05_rel_sync{d}_rand_v10')
    K=sorted(set(s0)&set(r0)&set(sd)&set(rd))
    if len(K)<40 and '--partial' not in sys.argv: print(f'{L}: only {len(K)} / 40 clusters, no verdict'); continue
    X=np.array([s0[k]+sd[k]+r0[k]+rd[k] for k in K],float)
    def did(A):
        p=lambda i:A[:,i].sum()/A[:,i+1].sum()
        return 100*((p(0)-p(2))-(p(4)-p(6)))
    rng=np.random.default_rng(0); bs=[did(X[rng.integers(0,len(X),len(X))]) for _ in range(10000)]; lo,hi=np.percentile(bs,[2.5,97.5])
    p=lambda i:100*X[:,i].sum()/X[:,i+1].sum()
    print(f'{L}: standard {p(0):.1f} -> {p(2):.1f} (drop {p(0)-p(2):+.1f}); release {p(4):.1f} -> {p(6):.1f} (drop {p(4)-p(6):+.1f}); DiD {did(X):+.1f} [{lo:+.1f}, {hi:+.1f}] ({len(K)} clusters) ->',
          'CONFOUND' if (did(X)>10 and lo>0) else 'no confound by the rule')
