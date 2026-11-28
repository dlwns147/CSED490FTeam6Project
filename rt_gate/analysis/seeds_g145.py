# g145 rule (QUEUE 2026-11-23 08:25 UTC): DAgger effect replicates over training seeds if the mean over seeds 0-2 of (dagger2_s - demo_s),
# 10 cm/s, no exclusion, has a (cluster x seed) bootstrap CI > 0 and each seed's point estimate is > 0. Refuses partial arms.
import json,glob,collections,numpy as np,sys
R='/SSD/dl_imp_vla/rt/'
def cells(pat):
    C=collections.defaultdict(lambda:[0,0])
    for f in glob.glob(R+pat+'_sc*_t*.json'):
        sc,t=f.split('_sc')[-1].split('_t'); k=((int(sc)//1000-1)%4,int(t.split('.')[0]))
        for r in json.load(open(f))['rows']: C[k][0]+=r['ok']; C[k][1]+=1
    return C
PAIRS={0:('g141/t2dagger2_rand_v10','g132/t2ours_rand_v10'),1:('g145/t2dag2_s1_rand_v10','g145/t2demo_s1_rand_v10'),2:('g145/t2dag2_s2_rand_v10','g145/t2demo_s2_rand_v10')}
X={}
for s,(a,b) in PAIRS.items():
    A,B=cells(a),cells(b); K=sorted(set(A)&set(B))
    if len(K)<40: sys.exit(f'seed {s}: {len(K)} / 40 clusters, no verdict')
    X[s]=np.array([[A[k][0],A[k][1],B[k][0],B[k][1]] for k in K],float)
d=lambda M:100*(M[:,0].sum()/M[:,1].sum()-M[:,2].sum()/M[:,3].sum())
for s in X: print(f'seed {s}: dagger2 {100*X[s][:,0].sum()/X[s][:,1].sum():.1f}  demo {100*X[s][:,2].sum()/X[s][:,3].sum():.1f}  diff {d(X[s]):+.1f}')
rng=np.random.default_rng(0); bs=[]
for _ in range(10000):
    ss=rng.integers(0,3,3); bs.append(np.mean([d(X[s][rng.integers(0,40,40)]) for s in ss]))
m=np.mean([d(X[s]) for s in X]); lo,hi=np.percentile(bs,[2.5,97.5])
ok=lo>0 and all(d(X[s])>0 for s in X)
print(f'mean over seeds {m:+.1f} [{lo:+.1f}, {hi:+.1f}] (cluster x seed bootstrap) ->','REPLICATES' if ok else 'DOES NOT REPLICATE by the rule')
