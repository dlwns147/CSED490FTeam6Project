# E-0011 (P-REDIRECT) analysis: instruction switched to the other object at env step 16. R = P(first certified lift = post-swap name | swap)
# - P(first lift = that object | no swap), paired by (head, cell, task, reset); task-cluster bootstrap 20k, seed 20261201. Plus post-swap heading.
import json,glob,sys,numpy as np,collections
G=sys.argv[1] if len(sys.argv)>1 else '/SSD/dl_imp_vla/rt/g364'; D=sys.argv[2] if len(sys.argv)>2 else '/SSD/dl_imp_vla/rt/g364d'; HEADS=['hmu','hmr1','bcall']
R={}
for f in glob.glob(f'{G}/*_*_s*_t*.json'):
    c,h,cell=f.split('/')[-1].split('_')[:3]; d=json.load(open(f)); t=d['args']['task']
    for r in d['rows']: R[(c,h,cell,t,r['ep'])]=r
print('rows',collections.Counter((k[0],k[1]) for k in R))
def post(r): x=r['xinst']; return x['B'] if x['instr']=='A' else x['A']   # the object named after the swap
tasks=sorted({k[3] for k in R}); rng=np.random.default_rng(20261201); draws=[rng.choice(len(tasks),len(tasks)) for _ in range(20000)]
def per_task(h,cells=None):
    out={}
    for t in tasks:
        v=[]
        for k,r in R.items():
            if k[0]!='sw' or k[1]!=h or k[3]!=t or (cells and k[2] not in cells): continue
            kn=('ns',)+k[1:]
            if kn not in R: continue
            o=post(r); v.append(float(r['xinst']['first_lift']==o)-float(R[kn]['xinst']['first_lift']==o))
        if v: out[t]=v
    return out
def ci(a,b=None):
    ks=[t for t in tasks if t in a and (b is None or t in b)]
    f=lambda idx:np.mean(sum((a[ks[i]] for i in idx),[]))-(np.mean(sum((b[ks[i]] for i in idx),[])) if b else 0)
    pt=f(range(len(ks))); bs=[f(dr[:len(ks)]%len(ks)) for dr in draws]; return round(float(pt),3),np.round(np.percentile(bs,[2.5,97.5]),3).tolist()
res={h:per_task(h) for h in HEADS}
for h in HEADS:
    sw=[r for k,r in R.items() if k[0]=='sw' and k[1]==h]; ns=[r for k,r in R.items() if k[0]=='ns' and k[1]==h]
    fl=lambda rs:collections.Counter('none' if r['xinst']['first_lift'] is None else 'post' if r['xinst']['first_lift']==post(r) else 'pre' for r in rs)
    print(f'{h}: R = {ci(res[h])} | swap first lifts {dict(fl(sw))} | no-swap {dict(fl(ns))} | by cell:',{c:ci(per_task(h,[c]))[0] for c in ('s0A','s0B','s1A','s1B')})
print('R_UNP - R_rho1',ci(res['hmu'],res['hmr1']),'| R_UNP - R_BCall',ci(res['hmu'],res['bcall']))
rU=ci(res['hmu']); d1=ci(res['hmu'],res['hmr1'])
print('H-use (R_UNP >= 0.20 LB>0 and R_UNP-R_rho1 >= 0.15 LB>0):',rU[0]>=0.2 and rU[1][0]>0 and d1[0]>=0.15 and d1[1][0]>0,'| H-copy (all R upper < 0.10):',all(ci(res[h])[1][1]<0.10 for h in HEADS))
# post-swap heading: executed EE xy over steps 16-24, 24-32, 32-40 toward the post-swap object vs the pre-swap one (reset geometry from dumps)
cos=lambda u,v:float(u@v/(np.linalg.norm(u)*np.linalg.norm(v)+1e-12))
for h in HEADS:
    out={'sw':[], 'ns':[]}
    for k,r in R.items():
        if k[1]!=h: continue
        c,_,cell,t,ep=k; z=np.load(f'{D}/use_s{cell[1]}_t{t}_ep{ep}.npz'); names=list(z['names']); pos={n:z['pos'][i][:2] for i,n in enumerate(names)}
        o=post(r); p=r['xinst']['A'] if o==r['xinst']['B'] else r['xinst']['B']; tr=np.array([x[:8] for x in r['tr']],float); ee=tr[:,4:6]; tc=(r['first_close'] or {}).get('t',len(tr))
        ms=[]
        for a,b in ((16,24),(24,32),(32,40)):
            if b>min(tc,len(ee)-1): ms.append(np.nan); continue
            dd=ee[b]-ee[a]; ms.append(float(cos(dd,pos[o]-ee[a])>cos(dd,pos[p]-ee[a])) if np.linalg.norm(dd)>0.002 else np.nan)
        out[c].append(ms)
    print(h,'share of post-swap windows heading to the post-swap object (16-24, 24-32, 32-40): swap',np.round(np.nanmean(np.array(out['sw']),0),2),'| no swap',np.round(np.nanmean(np.array(out['ns']),0),2))
