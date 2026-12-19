# TurboVLA Pi-vs-GPU check: success of rep / d25 / cpu against the GPU run (gpu/turbo_*) and the real Pi (pi/turbo_*), same 180 starts; paired flips with exact sign tests. usage: tchk_table.py PRO_FINAL
import sys,glob,os,json
from math import comb
P=sys.argv[1]; L=lambda pat:{os.path.basename(f).split('_',1)[1]:bool(json.load(open(f))['rows'][0]['ok']) for f in glob.glob(pat) if '_swap_' not in f}
A={'gpu':L(f'{P}/gpu/turbo_*_r?.json'),'pi':L(f'{P}/pi/turbo_*_r?.json')}
for a in('rep','d25','cpu'): A[a]=L(f'{P}/tchk/{a}_*_r?.json')
K=sorted(set.intersection(*[set(v) for v in A.values()])); print('starts',len(K))
for a,v in A.items():
    s={k:sum(v[q] for q in K if f'_{k}_' in q) for k in('object','lan')}; print(f'{a:4s} {sum(v[q] for q in K):3d}/{len(K)}  object {s["object"]}/90  lan {s["lan"]}/90')
def sg(x,y): n=x+y; return min(1,2*sum(comb(n,i) for i in range(min(x,y)+1))/2**n) if n else 1
for a,b in(('rep','gpu'),('d25','gpu'),('cpu','gpu'),('pi','gpu'),('pi','cpu'),('pi','d25'),('cpu','d25')):
    x=sum(A[a][q] and not A[b][q] for q in K); y=sum(A[b][q] and not A[a][q] for q in K); print(f'{a} vs {b}: only {a} {x}, only {b} {y}, p {sg(x,y):.3f}')
