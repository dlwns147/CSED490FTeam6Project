# p1: from stored E-0035 N F3_v10 traces. Reconstructs receptacle motion (seeded RNG replay of rt_eval_e35.py L616-796), requests (r_k=8k, arrival r_k+dd_k) and first lifted release.
import json,glob,numpy as np,sys,collections
D='experiments/E-0035/results/rawN/F3_v10_N_t%d.json'
dt=0.05; lo,hi=-0.10,0.10; TAU=1.0; V=10.0; EVERY=8
def recon(seed,ep,t_rel,T):
    ER=np.random.RandomState(seed*1000+ep+3303); ER.randint(5,41); sign=int(ER.choice([-1,1])); off=0.0
    offs=[];rev=[];dirs=[]
    prev=None
    for t in range(T):
        if t_rel is not None and t>=t_rel: offs.append(off); continue   # stopped from the release tick on
        if ER.rand()<dt/TAU: sign=-sign
        s=V/100*dt*sign
        if not(lo<=off+s<=hi): sign=-sign; s=-s
        if not(lo<=off+s<=hi): s=0.0
        off+=s; offs.append(off)
        d=int(np.sign(s)) if s!=0 else 0
        if d!=0:
            if prev is not None and d!=prev: rev.append((t,d))
            prev=d
    return offs,rev,off
out=[];chk=[]
for task in range(10):
    d=json.load(open(D%task)); seed=d['args']['seed']
    for r in d['rows']:
        ep=r['ep']; tr=np.array(r['tr']); T=len(tr)
        g=tr[:,7]; tl=r['t_lift']
        t_rel=None
        if tl is not None:
            for t in range(tl+1,T):
                if g[t]<0: t_rel=t;break
        offs,rev,offf=recon(seed,ep,t_rel,T)
        chk.append((task,ep,offf,r['e33']['roff']))
        rpos0=np.array(r['e33']['rfin'])-np.array([0,r['e33']['roff'],0])  # axis=1 (y)
        rec=np.tile(rpos0,(T,1)); rec[:,1]+=np.array(offs)  # offset after iteration t
        dd=r['dd']; req=[EVERY*k for k in range(len(dd))]; arr=[req[k]+dd[k] for k in range(len(dd))]
        out.append(dict(task=task,ep=ep,ok=r['ok'],T=T,t_lift=tl,t_rel=t_rel,rev=rev,req=req,arr=arr,
                        obj=tr[:,1:4].tolist() if False else None,_tr=tr,_rec=rec))
# reconstruction check
c=np.array(chk); err=np.abs(c[:,2]-c[:,3]); print('recon roff err max',err.max(),'n>1e-6',(err>1e-6).sum(),'of',len(c))
json.dump([[int(a),int(b),float(x),float(y)] for a,b,x,y in chk],open('experiments/E-0042/results/probes/p1_recon_check.json','w'))
def planidx(o,t):  # plan active at tick t
    k=max([i for i,a in enumerate(o['arr']) if a<=t],default=None); return k
res=[]
for o in out:
    tr=o['_tr'];rec=o['_rec'];g=tr[:,7];T=o['T']; t_rel=o['t_rel']
    row=dict(task=o['task'],ep=o['ep'],ok=o['ok'],t_lift=o['t_lift'],t_rel=t_rel,n_rev=len(o['rev']))
    # (a)(b)
    row['rel_within10']=False
    if t_rel is not None:
        rv=[t for t,d in o['rev'] if t<=t_rel]
        if rv and 1<=t_rel-rv[-1]<=10:
            row['rel_within10']=True; trv=rv[-1]; k=planidx(o,t_rel); rk=o['req'][k]
            row['gap']=t_rel-trv; row['req_k']=rk; row['q_minus_rev']=rk-trv
            row['post_strict']=rk>trv; row['post_2']=rk>=trv+2
            ob=tr[t_rel,1:4]; rp=rec[t_rel-1]; row['off_support_at_rel']=bool(np.linalg.norm(ob[:2]-rp[:2])>=0.07)
    # (c) eligible
    elig=[];allrev=0
    for t_rev,dr in o['rev']:
        if o['t_lift'] is None or t_rev<=o['t_lift']: continue
        if t_rel is not None and t_rev>=t_rel: continue
        if g[t_rev]<=0: continue
        # toward carried object (hand/object y vs receptacle y after turn)
        ob=tr[t_rev,1:4]; rp=rec[t_rev]; allrev+=1
        if not dr*(ob[1]-rp[1])>0: continue
        for var,minoff in (('strict',1),('two',2)):
            ks=[k for k,r in enumerate(o['req']) if r>=t_rev+minoff]
            if not ks: continue
            k=ks[0]; a=o['arr'][k]
            ok_t=a<=t_rev+10
            T2=min(o['req'][k],T-1); out_sup=np.linalg.norm(tr[T2,1:3]-rec[T2-1][:2])>=0.07
            if ok_t and out_sup: elig.append((var,t_rev,k,o['req'][k],a))
        # keep going over all reversals
    row['n_rev_toward_held']=allrev
    row['elig_strict']=any(e[0]=='strict' for e in elig); row['elig_two']=any(e[0]=='two' for e in elig)
    res.append(row)
json.dump(res,open('experiments/E-0042/results/probes/p1_rows.json','w'))
import pandas as pd
df=pd.DataFrame(res)
def tab(df):
    g=df.groupby('task').agg(n=('ep','size'),n_rel=('t_rel',lambda s:s.notna().sum()),a_n=('rel_within10','sum'),elig_strict=('elig_strict','sum'),elig_two=('elig_two','sum'),n_rev_held=('n_rev_toward_held','sum'),succ=('ok','sum'))
    return g
g=tab(df); print(g)
w=df[df.rel_within10]
print('total n',len(df),'releases',df.t_rel.notna().sum(),'(a) within 0.5s after reversal:',len(w),'share of releases',len(w)/max(1,df.t_rel.notna().sum()))
print('(b) strict',w.post_strict.sum(),len(w),w.post_strict.mean(),' two',w.post_2.mean())
print(w.q_minus_rev.describe())
print('(c) strict',df.elig_strict.sum(),df.elig_strict.mean(),' two',df.elig_two.sum(),df.elig_two.mean())
print('off-support at release among (a):',w.off_support_at_rel.mean(), 'among all releases?')
g.to_csv('experiments/E-0042/results/probes/p1_by_task.csv'); df.drop(columns=[]).to_csv('experiments/E-0042/results/probes/p1_rows.csv',index=False)
