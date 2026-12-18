# E-0059 p3 part 5: p2_precision.py (same model, seeds, calibration) with leads 0 / 5 / 7 / 8 / 10 and designs 70 / 140 / 210 pairs with one or two runs per cell. Unchanged otherwise.
# E-0059 p2 part 4: chance that both interval lower bounds clear 0 for a true lead of ours over the adapted TurboVLA, for 140 / 210 cells (1 run per cell) and 210 cells with 2 runs.
# Simulation only. Model = p1's (s4_precision.py: Beta cell success with kappa, logit base-task shift sigma_b, percentile bootstrap resampling base tasks once and families once, 2.5/97.5), changed in three places:
#  (1) the second arm is ours-minus-lead: q_B = q_B0 * (1 - lambda_f), q_B0 = ours with logit noise s (centred), lambda_f chosen so the family lead is l_f;
#  (2) family leads l_f = diffuse (all equal) or "observed" (offsets of the 7 family differences of part 2, shrunk by the share of their spread that is not binomial noise), clipped to the failure mass;
#  (3) s is calibrated so one run of each arm disagree on 0.176 of the cells at a true lead of 10 (part 2: 37 of 210), or on a higher share.
# usage: p2_precision.py OUT.json [outer inner] [--check]
import json,sys,numpy as np,time
OUT=sys.argv[1]; OUTER=int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2].isdigit() else 1000; INNER=int(sys.argv[3]) if len(sys.argv)>3 and sys.argv[3].isdigit() else 2000; CHECK='--check' in sys.argv
rng=np.random.default_rng(20261201); P='experiments/E-0059/results/probes/'
cal=json.load(open(P+'p1_precision_calib.json')); K=cal['kappa']; SB=cal['sigma_b']; fam=['Backg','Camer','Langu','Light','Objec','Robot','Senso']; mf=np.array([cal['m_f'][f] for f in fam])
pairs=json.load(open(P+'p2_pairs.json')); dfam=np.array([pairs['fam_diff'][f] for f in fam])      # observed family differences (fractions), ours - adapted TV
dbase=np.array(list(pairs['base_diff'].values()))
def sig(x): return 1/(1+np.exp(-x))
def logit(p): p=np.clip(p,1e-9,1-1e-9); return np.log(p/(1-p))
def layout(m):  # m cells per family x base: F family index, Bk base index
    return np.repeat(np.arange(7),10*m),np.tile(np.repeat(np.arange(10),m),7)
def draw_qA(R,F,Bk,k=K,sb=SB):
    u=np.clip(rng.beta(mf[F]*k,(1-mf[F])*k,size=(R,len(F))),1e-6,1-1e-6); b=rng.normal(0,sb,size=(R,10))[:,Bk]; return sig(logit(u)+b)
def centre(qA,qB):
    lo=np.full(len(qA),-3.0); hi=np.full(len(qA),3.0); l=logit(qB); t=qA.mean(1)
    for _ in range(30):
        mid=(lo+hi)/2; v=sig(l+mid[:,None]).mean(1); up=v>t; hi=np.where(up,mid,hi); lo=np.where(up,lo,mid)
    return sig(l+((lo+hi)/2)[:,None])
def family_leads(L,pattern,shrink):
    cap=0.9*mf
    if pattern=='diffuse': off=np.zeros(7)
    else: off=shrink*(dfam-dfam.mean())
    lo,hi=-1.0,1.0
    for _ in range(60):
        c=(lo+hi)/2; v=np.clip(c+off,0,cap).mean()
        if v>L: hi=c
        else: lo=c
    return np.clip((lo+hi)/2+off,0,cap)
def make_B(qA,F,s,lead_f):
    qB0=centre(qA,sig(logit(qA)+rng.normal(0,s,size=qA.shape))) if s>0 else qA.copy()
    lam=np.zeros_like(qB0)
    for f in range(7):
        m=qB0[:,F==f].mean(1); lam[:,F==f]=(lead_f[f]/np.maximum(m,1e-9))[:,None]
    return qB0*(1-np.minimum(lam,1.0))
def runs(q,r): return rng.binomial(r,q)/r
def interval(d,m,nb,lq=2.5,hq=97.5):
    R=len(d); cb=d.reshape(R,7,10,m).mean((1,3)); cf=d.reshape(R,7,10*m).mean(2)
    ib=rng.integers(0,10,size=(nb,10)); iff=rng.integers(0,7,size=(nb,7))
    sb=cb[:,ib].mean(2); sf=cf[:,iff].mean(2); return d.mean(1),np.percentile(sb,[lq,hq],axis=1),np.percentile(sf,[lq,hq],axis=1)
def disc(s,L,pattern,shrink,R=3000,k=K):
    F,Bk=layout(3); q=draw_qA(R,F,Bk,k=k); qB=make_B(q,F,s,family_leads(L,pattern,shrink)); return float((runs(q,1)!=runs(qB,1)).mean())
if CHECK:   # known-answer check: constant q_A=0.8, q_B=0.7 (no noise, no clustering): SD of the estimate must equal sqrt((.8*.2+.7*.3)/n); lower bounds clear 0 with the probability implied by a normal estimate
    F,Bk=layout(3); n=len(F); R=4000; qA=np.full((R,n),0.8); qB=np.full((R,n),0.7); d=runs(qB,1)-runs(qA,1)
    est=-d.mean(1); an=np.sqrt((.8*.2+.7*.3)/n); print('SD of estimate',est.std(),'analytic',an,'mean',est.mean(),'(0.10)'); 
    d2=runs(qA,1)-runs(qB,1); pt,ib,iff=interval(d2,3,INNER); print('P(base lower>0)',float((ib[0]>0).mean()),'P(family lower>0)',float((iff[0]>0).mean()),'normal approx P(est>1.96*SE)',float(1-0.5*(1+__import__("math").erf((1.96*an-0.10)/an/2**0.5))))
    qB0=np.full((R,n),0.8); print('no-op arm: disagreement',float((runs(qA,1)!=runs(qB0,1)).mean()),'analytic',2*.8*.2); sys.exit()
# observed excess spread: variance of cluster-mean differences minus binomial sampling variance (disagreement 0.176), as a shrink factor for the family offsets
dis=pairs['disagree']/210; sd_f_obs=float(np.std(dfam,ddof=1)); se_f=np.sqrt(dis/30); shrink=float(np.sqrt(max(sd_f_obs**2-se_f**2,0))/sd_f_obs)
sd_b_obs=float(np.std(dbase,ddof=1)); se_b=np.sqrt(dis/21); excess_b=float(np.sqrt(max(sd_b_obs**2-se_b**2,0)))
print('family SD obs',sd_f_obs,'noise SE',se_f,'shrink',shrink,'| base SD obs',sd_b_obs,'noise SE',se_b,'excess',excess_b,flush=True)
SVAL={}
# 'obs176': no interaction noise, kappa lowered until single runs of the two arms disagree on 0.176 at a lead of 10 (the observed share); 'p1noise': p1's kappa 1.2 and no interaction noise (disagreement 0.207 at lead 10);
# 'wide25': kappa 1.2 plus interaction noise s until the share is 0.25
lo,hi=0.05,1.2   # smaller kappa = more cells near 0 or 1 = fewer disagreements
for _ in range(14):
    k=(lo+hi)/2; v=disc(0.0,0.10,'observed',shrink,R=2000,k=k)
    if v>0.176: hi=k
    else: lo=k
SVAL['obs176']=(( lo+hi)/2,0.0); SVAL['p1noise']=(K,0.0)
lo,hi=0.0,8.0
for _ in range(14):
    s_=(lo+hi)/2; v=disc(s_,0.10,'observed',shrink,R=2000)
    if v>0.25: hi=s_
    else: lo=s_
SVAL['wide25']=(K,(lo+hi)/2)
for nm,(k,s_) in SVAL.items(): print('config',nm,'kappa',k,'s',s_,'disagreement at lead 10',disc(s_,0.10,'observed',shrink,k=k),flush=True)
res=dict(shrink=shrink,sd_f_obs=sd_f_obs,se_f=se_f,sd_b_obs=sd_b_obs,se_b=se_b,excess_b=excess_b,config={k:list(v) for k,v in SVAL.items()},outer=OUTER,inner=INNER,rows=[]); t0=time.time()
for dn,(kk,s) in SVAL.items():
  for pat in ('diffuse','observed'):
    for L in (0.0,0.05,0.07,0.08,0.10):
      if pat=='observed' and L==0.0: continue
      lead_f=family_leads(L,pat,shrink)
      for name,m,r in (('70x1',1,1),('140x1',2,1),('210x1',3,1),('70x2',1,2),('140x2',2,2),('210x2',3,2)):
        F,Bk=layout(m); q=draw_qA(OUTER,F,Bk,k=kk); qB=make_B(q,F,s,lead_f); d=runs(q,r)-runs(qB,r)
        pt,ib,iff=interval(d,m,INNER); pb=ib[0]>0; pf=iff[0]>0; both=pb&pf
        true=(q-qB).mean(1); disc1=float((runs(q,1)!=runs(qB,1)).mean())
        res['rows'].append(dict(disc=dn,pattern=pat,lead=L,design=name,true_lead=float(true.mean()),p_base=float(pb.mean()),p_family=float(pf.mean()),p_both=float(both.mean()),hw_base=float(((ib[1]-ib[0])/2).mean()),hw_family=float(((iff[1]-iff[0])/2).mean()),est_sd=float(pt.std()),est_mean=float(pt.mean()),disagree_1run=disc1))
    print(dn,pat,round(time.time()-t0),'s',flush=True)
json.dump(res,open(OUT,'w'),indent=1)
