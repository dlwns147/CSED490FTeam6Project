# Q-Pi1 comparisons on the real board (g156): clusters = (scene seed, task), 5 episodes each, cluster bootstrap. Usage: pi_cmp.py A B
import json,glob,collections,sys,numpy as np
def cells(pat):
    C=collections.defaultdict(lambda:[0,0])
    for f in glob.glob('/SSD/dl_imp_vla/rt/'+pat+'_sc*.json'):
        sc,t=f.split('_sc')[-1].split('_t'); k=(sc,t.split('.')[0])
        for r in json.load(open(f))['rows']: C[k][0]+=r['ok']; C[k][1]+=1
    return C
A,B=cells(sys.argv[1]),cells(sys.argv[2]); K=sorted(set(A)&set(B))
X=np.array([A[k]+B[k] for k in K],float); d=lambda M:100*(M[:,0].sum()/M[:,1].sum()-M[:,2].sum()/M[:,3].sum())
rng=np.random.default_rng(0); bs=[d(X[rng.integers(0,len(X),len(X))]) for _ in range(10000)]
print(f'{sys.argv[1]} vs {sys.argv[2]}: {len(K)} clusters  {100*X[:,0].sum()/X[:,1].sum():.1f} vs {100*X[:,2].sum()/X[:,3].sum():.1f}  diff {d(X):+.1f} [{np.percentile(bs,2.5):+.1f}, {np.percentile(bs,97.5):+.1f}]')
