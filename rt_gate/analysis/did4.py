# Generic 2x2 difference-in-differences with a cluster bootstrap (clusters = (init0, task), seed sets nested), no exclusion.
#   python did4.py A0 A1 B0 B1  ->  DiD = (A0 - A1) - (B0 - B1), in points. Refuses partial arms unless --partial.
import sys,json,glob,collections,numpy as np
R='/SSD/dl_imp_vla/rt/'
def cells(pat):
    C=collections.defaultdict(lambda:[0,0])
    for f in glob.glob(R+pat+'_sc*_t*.json'):
        sc,t=f.split('_sc')[-1].split('_t'); k=((int(sc)//1000-1)%4,int(t.split('.')[0]))
        for r in json.load(open(f))['rows']: C[k][0]+=r['ok']; C[k][1]+=1
    return C
arms=[a for a in sys.argv[1:] if not a.startswith('--')]; Cs=[cells(a) for a in arms]
K=sorted(set.intersection(*[set(c) for c in Cs]))
if len(K)<40 and '--partial' not in sys.argv: sys.exit(f'only {len(K)} / 40 clusters in all four arms, no verdict')
X=np.array([sum((c[k] for c in Cs),[]) for k in K],float)
p=lambda A,i:100*A[:,2*i].sum()/A[:,2*i+1].sum()
did=lambda A:(p(A,0)-p(A,1))-(p(A,2)-p(A,3))
rng=np.random.default_rng(0); bs=[did(X[rng.integers(0,len(X),len(X))]) for _ in range(10000)]; lo,hi=np.percentile(bs,[2.5,97.5])
print(' | '.join(f'{a} {p(X,i):.1f}' for i,a in enumerate(arms)))
print(f'drop A {p(X,0)-p(X,1):+.1f}, drop B {p(X,2)-p(X,3):+.1f}, DiD {did(X):+.1f} [{lo:+.1f}, {hi:+.1f}] ({len(K)} clusters)')
