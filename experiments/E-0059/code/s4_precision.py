# E-0059 p1 step 4: precision of the planned paired comparison on the 210-cell panel (30 per family, 3 per family x base cell). Simulation only.
# model: cell success prob q_c ~ Beta(m_f k, (1-m_f) k) with a logit base-task shift; arm B = interaction noise eta (sd s, mean-centred), then a gain on failure prob
# on a chosen set of cells; each run is Bernoulli(q). Intervals: percentile bootstrap resampling base tasks once (10 clusters) and families once (7 clusters).
import json,sys,numpy as np,collections,time,argparse
ap=argparse.ArgumentParser(); ap.add_argument('--calib',action='store_true'); ap.add_argument('--outer',type=int,default=1000); ap.add_argument('--inner',type=int,default=2000)
ap.add_argument('--out',default='experiments/E-0059/results/probes/p1_precision.json'); ap.add_argument('--tag',default='main'); ap.add_argument('--seed',type=int,default=20261201)
A=ap.parse_args(); rng=np.random.default_rng(A.seed)
fam=['Backg','Camer','Langu','Light','Objec','Robot','Senso']
# layout (b): 3 cells per family x base
F=np.repeat(np.arange(7),30); Bk=np.tile(np.repeat(np.arange(10),3),7)
# --- calibration inputs from E-0049 executions (board, fresh inits, same head): family success, base-task rate variance, pair flip rate
EX=[json.loads(l) for l in open('experiments/E-0049/results/executions.jsonl')]
fr=collections.defaultdict(list); br=collections.defaultdict(list); sc=collections.defaultdict(dict)
bases=sorted({e['base_task'] for e in EX})
for e in EX:
    fr[e['family']].append(e['success']); br[e['base_task']].append(e['success']); sc[(e['arm'],e['task'],e['init'])][e['pair']]=e['success']
mf=np.array([np.mean(fr[f]) for f in fam]); brate=np.array([np.mean(br[b]) for b in bases])
flip=np.mean([v[1]!=v[2] for v in sc.values()]); obs_var_base=float(np.var(brate,ddof=1))
def sig(x): return 1/(1+np.exp(-x))
def logit(p): p=np.clip(p,1e-9,1-1e-9); return np.log(p/(1-p))
def draw_qA(R,k,sb):
    u=rng.beta(mf[F]*k,(1-mf[F])*k,size=(R,210)); u=np.clip(u,1e-6,1-1e-6)
    b=rng.normal(0,sb,size=(R,10))[:,Bk]
    return sig(logit(u)+b)
def centre(qA,qB):  # shift logit of qB per panel so that mean(qB)=mean(qA)
    lo=np.full(len(qA),-3.0); hi=np.full(len(qA),3.0); l=logit(qB); t=qA.mean(1)
    for _ in range(30):
        mid=(lo+hi)/2; v=sig(l+mid[:,None]).mean(1); up=v>t; hi=np.where(up,mid,hi); lo=np.where(up,lo,mid)
    return sig(l+((lo+hi)/2)[:,None])
def make_B(qA,s,g,mask):
    R=len(qA); qB=sig(logit(qA)+rng.normal(0,s,size=qA.shape)) if s>0 else qA.copy()
    qB=centre(qA,qB) if s>0 else qB
    if g>0:
        fail=(1-qB)*mask; rho=np.minimum(1.0,g/np.maximum(fail.mean(1),1e-12))
        qB=1-(1-qB)*(1-rho[:,None]*mask)
    return qB
def runs(q,r): return rng.binomial(r,q)/r
if A.calib:
    # kappa from the pair flip rate; sigma_b from the variance of base-task rates (4 runs per scene in E-0049: use r=4 mean)
    res={}
    for k in (0.5,0.8,1.0,1.2,1.5,2,3,5):
        q=draw_qA(4000,k,0.0); res[k]=float((2*q*(1-q)).mean())
    kbest=min(res,key=lambda k:abs(res[k]-flip)); res_b={}
    for sb in (0,0.25,0.5,0.75,1.0,1.5):
        q=draw_qA(3000,kbest,sb); x=runs(q,4); bm=x.reshape(3000,7,10,3).mean((1,3)); res_b[sb]=float(np.median(bm.var(1,ddof=1)))
    sbest=min(res_b,key=lambda s:abs(res_b[s]-obs_var_base))
    # interaction s for target discordance of two single runs (no gain)
    def disc(s,k,sb):
        q=draw_qA(3000,k,sb); qB=make_B(q,s,0,np.ones_like(q)); a=runs(q,1);b=runs(qB,1); return float((a!=b).mean())
    d0=disc(0,kbest,sbest); dd={s:disc(s,kbest,sbest) for s in (0.5,1,2,3,4,6)}
    json.dump(dict(m_f=dict(zip(fam,mf.round(3))),flip_obs=flip,flip_by_kappa=res,kappa=kbest,obs_var_base=obs_var_base,var_base_by_sigma=res_b,sigma_b=sbest,disc_s0=d0,disc_by_s=dd,overall_m=float(mf.mean())),open(A.out.replace('.json','_calib.json'),'w'),indent=1)
    print(open(A.out.replace('.json','_calib.json')).read()); sys.exit()
cal=json.load(open('experiments/E-0059/results/probes/p1_precision_calib.json')); K=cal['kappa']; SB=cal['sigma_b']; S_BY={'1x':0.0,'2x':cal['s_2x']}
def interval(d,nb,lo_q,hi_q):  # d (R,210) cell diffs -> base-cluster and family-cluster percentile intervals
    R=len(d); cb=d.reshape(R,7,10,3).mean((1,3)); cf=d.reshape(R,7,30).mean(2)
    ib=rng.integers(0,10,size=(nb,10)); iff=rng.integers(0,7,size=(nb,7))
    sb=cb[:,ib].mean(2); sf=cf[:,iff].mean(2)
    return d.mean(1),np.percentile(sb,[lo_q,hi_q],axis=1),np.percentile(sf,[lo_q,hi_q],axis=1)
def masks(pat):
    if pat=='diffuse': return np.ones(210)
    if pat=='fam2': return np.isin(F,[0,5]).astype(float)       # Background + Robot (two families with the most failures on the panel)
    if pat=='base2': return np.isin(Bk,[BASE_HARD[0],BASE_HARD[1]]).astype(float)
BASE_HARD=[int(i) for i in np.argsort(brate)[:2]]   # two base tasks with the lowest success in E-0049 (indices into sorted base list == panel base index order)
out=dict(calib=cal,base_hard=[bases[i] for i in BASE_HARD],results=[])
t0=time.time()
for mult in ('1x','2x'):
  for pat in ('diffuse','fam2','base2'):
    for g in (0.0,0.03,0.05,0.08):
      if g==0 and pat!='diffuse': continue
      for r in (1,2,3):
        R=A.outer; q=draw_qA(R,K,SB); mk=masks(pat)[None,:]
        # candidate 1 and 2 (independent noise); gain on cand 1 only ("one") or both
        for scen in (('one',) if g==0 else ('one','both')):
          qB1=make_B(q,S_BY[mult],g,mk); qB2=make_B(q,S_BY[mult],g if scen=='both' else 0.0,mk)
          xa=runs(q,r) if True else None
          # r repeats: mean of r runs per cell with different policy seeds
          x1=runs(qB1,r); x2=runs(qB2,r); d1=x1-xa; d2=x2-xa
          true1=(qB1-q).mean(1)
          rec=dict(mult=mult,pattern=pat,gain=g,repeats=r,scenario=scen,true_gain_mean=float(true1.mean()),true_gain_sd=float(true1.std()),
                   disc_cell=float((np.abs(runs(q,1)-runs(qB1,1))).mean()))
          for lab,(lq,hq) in (('95',(2.5,97.5)),('bonf',(1.25,98.75))):
              pt,ib,iff=interval(d1,A.inner,lq,hq); pt2,ib2,if2=interval(d2,A.inner,lq,hq)
              pb=ib[0]>0; pf=iff[0]>0; pb2=ib2[0]>0; pf2=if2[0]>0
              rec[lab]=dict(p_lo_base=float(pb.mean()),p_lo_family=float(pf.mean()),p_both=float((pb&pf).mean()),hw_base=float(((ib[1]-ib[0])/2).mean()),hw_family=float(((iff[1]-iff[0])/2).mean()),est_sd=float(pt.std()),est_mean=float(pt.mean()),
                  p_any_of_two_both=float(((pb&pf)|(pb2&pf2)).mean()),p_sel_both=float(np.where(pt>=pt2,pb&pf,pb2&pf2).mean()))
          out['results'].append(rec)
    print(mult,pat,round(time.time()-t0),'s',flush=True)
json.dump(out,open(A.out,'w'))
