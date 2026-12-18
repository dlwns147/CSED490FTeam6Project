# E-0059 p3 part 3: file-level reset check of all 280 cells (panel 210 + dev 70): the stored start-state row of (task, init) against the rows of every init of the same variant with a stored use (marks.json), and the rows of the same (base task, init) shared by cells.
import sys,json,numpy as np,collections
W='/SSD/dl_imp_vla/e59p3/'; c=json.load(open(W+'cells_d1.json')); m=json.load(open(W+'marks.json')); used={}
for k in m: t,i=map(int,k.split('_')); used.setdefault(t,set()).add(i)
from libero.libero import benchmark
bm=benchmark.get_benchmark_dict()['libero_spatial'](); res=[]; cache={}
def rows(t):
    if t not in cache: cache[t]=np.asarray(bm.get_task_init_states(t))
    return cache[t]
for l in ('panel210','half140','dev70'):
    for x in c[l]:
        t,i=x['task'],x['init']; S=rows(t); r=dict(list=l,task=t,init=i,family=x['family'],nstates=int(S.shape[0]),row_ok=bool(i<S.shape[0] and np.isfinite(S[min(i,S.shape[0]-1)]).all()))
        ds={o:float(np.abs(S[min(o,S.shape[0]-1)]-S[min(i,S.shape[0]-1)]).max()) for o in sorted(used.get(t,set())) if o!=i}
        r['used_inits']=sorted(used.get(t,set())); r['min_diff_to_used_rows']=min(ds.values()) if ds else None; r['cell_init_in_used']=i in used.get(t,set()); res.append(r)
json.dump(res,open(sys.argv[1],'w')); print(len(res))
