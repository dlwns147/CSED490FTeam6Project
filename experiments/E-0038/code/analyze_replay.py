# E-0038 p1 (b): HEF vs float on identical frames. Features: cosine per image (4 per request), HEF repeatability; actions: first chunk (16x7) error / action std per dim (LIBERO action std).
import numpy as np,json,collections
R=np.load('results/raw/replay_A.npy',allow_pickle=True); std=np.array(json.load(open('results/raw/action_stats.json'))['std'],np.float32)
FAM=['Backg','Camer','Langu','Light','Objec','Robot','Senso']; by=collections.defaultdict(list); rows=[]
cos=lambda a,b:(a*b).sum(-1)/(np.linalg.norm(a,axis=-1)*np.linalg.norm(b,axis=-1)+1e-9)
for r in R:
    f=FAM[int(r['sd']//1000003)-6100]; c=cos(r['hef'],r['flt']); c2=cos(r['hef'],r['hef2']); d=np.abs(r['act_hef']-r['act_flt'])/std
    rel=np.linalg.norm(r['hef']-r['flt'],axis=-1)/np.linalg.norm(r['flt'],axis=-1)
    rows.append(dict(family=f,k=int(r['k']),tid=int(r['tid']),cos_min=float(c.min()),cos_mean=float(c.mean()),cos_hef_rep=float(c2.min()),relerr=float(rel.mean()),a_mean=float(d.mean()),a_max=float(d.max()),a_step0_mean=float(d[0].mean()),a_rms=float(np.sqrt((d**2).mean())),t_hef=float(r['t_hef']),t_flt=float(r['t_float'])))
    by[f].append(rows[-1])
json.dump(rows,open('results/replay_rows.json','w'))
out=['| family | requests | images | feat cos min | feat cos median | rel L2 err (median) | HEF vs HEF cos min | action err mean-abs/std: median | max (over requests) | action err max-abs/std: median | max | HEF ms/img | float ms/img |','|---|---|---|---|---|---|---|---|---|---|---|---|---|']
def line(n,v):
    g=lambda k:np.array([x[k] for x in v]); return f"| {n} | {len(v)} | {4*len(v)} | {g('cos_min').min():.5f} | {np.median(g('cos_mean')):.5f} | {np.median(g('relerr')):.4f} | {g('cos_hef_rep').min():.6f} | {np.median(g('a_mean')):.4f} | {g('a_mean').max():.4f} | {np.median(g('a_max')):.4f} | {g('a_max').max():.4f} | {np.median(g('t_hef')):.1f} | {np.median(g('t_flt')):.1f} |"
for f in FAM: out.append(line(f,by[f]))
out.append(line('all',rows)); open('results/replay_table.md','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
# per-dimension action error, all requests
D=np.concatenate([(np.abs(r['act_hef']-r['act_flt'])/std).reshape(-1,7) for r in R]); print('per-dim mean/std',np.round(D.mean(0),4),'max',np.round(D.max(0),3)); print('std used',std)
# error over the horizon index
H=np.stack([(np.abs(r['act_hef']-r['act_flt'])/std).mean(-1) for r in R]).mean(0); print('mean err by chunk step',np.round(H,4))
# is HEF itself deterministic? and where the cosine is lowest
w=sorted(rows,key=lambda x:x['cos_min'])[:3]; print('lowest cos',[(x['family'],x['cos_min']) for x in w]); print('hef repeat cos min',min(x['cos_hef_rep'] for x in rows))
