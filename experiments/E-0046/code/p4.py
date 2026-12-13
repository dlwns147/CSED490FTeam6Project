# E-0046 p4: CPU sensitivity / decision-resolution probe. usage: python code/p4.py  (run from experiments/E-0046)
import json,numpy as np,collections
from scipy.stats import chi2
here='code'; R='results/probes'
rows=[json.loads(l) for l in open(f'{R}/p3_pairs.jsonl') if l.strip()]
NTF={(x['task'],x['category']):x['n_tf'] for x in json.load(open(here+'/p3_cells.json'))['strata']}
keys=sorted(NTF); diffs={k:[r['diff'] for r in rows if (r['task'],r['category'])==k] for k in keys}
assert len(keys)==58 and sum(NTF.values())==105 and len(rows)==116
SEED,B=20261201,20000; T=range(10)
out={}; L=[]
def P(*a):
    s=' '.join(str(x) for x in a); print(s); L.append(s)
# ---- step 1 ----
cnt=collections.Counter(r['diff'] for r in rows); nm,n0,npl=cnt[-1],cnt[0],cnt[1]; k=nm+npl; N=len(rows)
q=k/N; lo=chi2.ppf(.025,2*k)/2; hi=chi2.ppf(.975,2*(k+1))/2
P('pairs',N,'counts(-1,0,+1)',(nm,n0,npl),'discordant',k,'q',q,'Poisson95 count',(lo,hi),'rate',(lo/N,hi/N))
stress=hi/N; P('stress rate',stress)
# reproduction of P3 projection (same rng stream as analyze_p3.py)
rng=np.random.RandomState(SEED)
sd_={t:[(NTF[kk],np.array(diffs[kk],float)) for kk in keys if kk[0]==t] for t in T}; sz=np.array([sum(n for n,_ in sd_[t]) for t in T])
est=np.empty(B)
for b in range(B):
    sm=np.array([sum(rng.choice(d,n,replace=True).sum() for n,d in sd_[t]) for t in T]); idx=rng.randint(0,10,10); est[b]=sm[idx].sum()/sz[idx].sum()
e=est-est.mean(); qq=lambda x:float(np.quantile(e,x)); r={'q025':qq(.025),'q20':qq(.2),'q80':qq(.8),'q975':qq(.975)}
r['max']=max(-r['q025']-r['q20'],r['q975']+r['q80'])
ref=json.load(open(f'{R}/p3_analysis.json'))['projection']
P('P3 reproduction',r); P('P3 stored',{x:ref[x] for x in ('q025','q20','q80','q975','max_distance')})
rep_ok=all(abs(r[x]-ref[x])<1e-12 for x in ('q025','q20','q80','q975')); P('reproduction match',rep_ok)
# ---- step 2 ----
pool=np.array([nm,n0,npl],float)/N   # order -1,0,+1
w=np.array([NTF[kk] for kk in keys],float)
def lawA(): return np.tile(pool,(58,1))
def lawB():
    out=[]
    for kk in keys:
        c=np.array([sum(1 for x in diffs[kk] if x==-1),sum(1 for x in diffs[kk] if x==0),sum(1 for x in diffs[kk] if x==1)],float)+2*pool
        out.append(c/c.sum())
    return np.array(out)
def stressed(p):
    rate=(w*(1-p[:,1])).sum()/105; f=(stress-rate)/((w*p[:,1]).sum()/105)
    assert 0<=f<=1,f
    p2=p.copy(); mv=f*p[:,1]; p2[:,1]-=mv; p2[:,0]+=mv/2; p2[:,2]+=mv/2; return p2,f
sc={}
for nme,fn in (('A_pooled',lawA),('B_stratum+pseudo',lawB)):
    p=fn(); sc[nme+' fitted']=(p,None); ps,f=stressed(p); sc[nme+' stress']=(ps,f)
P('stress check: weighted rates',{k:float((w*(1-v[0][:,1])).sum()/105) for k,v in sc.items()}); P('stress fractions f',{k:v[1] for k,v in sc.items()})
for k_,(p,_) in sc.items(): P(k_,'weighted directional mean',float((w*(p[:,2]-p[:,0])).sum()/105))
# ---- step 3/4 ----
tidx=np.array([kk[0] for kk in keys]); DELTAS=(0.0431,0.0535); res={}
for nme,(p,f) in sc.items():
    rng=np.random.RandomState(SEED)
    tot=np.zeros((B,10))
    for s in range(58):
        c=rng.multinomial(int(w[s]),p[s],size=B)   # counts of -1,0,+1
        tot[:,tidx[s]]+=c[:,2]-c[:,0]
    idx=rng.randint(0,10,(B,10)); est=np.take_along_axis(tot,idx,1).sum(1)/sz[idx].sum(1)
    e=est-est.mean(); q_=lambda x:float(np.quantile(e,x)); d=dict(q025=q_(.025),q20=q_(.2),q80=q_(.8),q975=q_(.975))
    d['win_dist']=-d['q025']-d['q20']; d['kill_dist']=d['q975']+d['q80']; d['max']=max(d['win_dist'],d['kill_dist'])
    d['disc_rate']=float((w*(1-p[:,1])).sum()/105); d['sd_rep']=float(est.std())
    d['by_delta']={}
    for dl in DELTAS:
        Lo=dl+e+d['q025']; U=dl+e+d['q975']
        win=Lo>=.15; kill=U<0; excl=(U>=0)&(U<.15); inc=~(win|kill|excl)
        d['by_delta'][dl]=dict(delta_plus_q975=dl+d['q975'],P_U_lt_015=float((U<.15).mean()),WIN=float(win.mean()),KILL=float(kill.mean()),EXCLUDE_LARGE=float(excl.mean()),INCONCLUSIVE=float(inc.mean()))
    res[nme]=d; P(nme,json.dumps(d))
c1=all(d['max']<.15 for d in res.values()); c2=all(v['P_U_lt_015']>=.8 for d in res.values() for v in d['by_delta'].values())
P('CHECK1 max distance <15pp in all scenarios:',c1,{k:round(d['max']*100,2) for k,d in res.items()})
P('CHECK2 P(U<0.15)>=0.80 at both deltas in all scenarios:',c2,{k:[round(v['P_U_lt_015'],3) for v in d['by_delta'].values()] for k,d in res.items()})
json.dump(dict(q=q,poisson=[lo,hi],stress=stress,reproduction=r,repro_ok=rep_ok,scenarios=res,check1=c1,check2=c2),open(f'{R}/p4_analysis.json','w'),indent=1,default=str)
open(f'{R}/p4_analysis.out','w').write('\n'.join(L)+'\n')
