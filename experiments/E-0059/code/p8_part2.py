# E-0059 p8 part 2: chance of a clear result (both registered lower bounds > 0) for the 14-second score at 70 / 140 / 210 pairs.
# Model (stated, simple): cell success of each arm = independent Bernoulli(p[arm, family, base]); ours p = archived 280-tick rate of the (family, base) stratum shrunk to its family rate (weight 2 cells);
# rival p = ours p minus a lead that follows the archived family spread (lead_f = L * archived family lead / mean archived family lead), clipped to [0,1], scaled (bisection) so the mean lead over the 70 strata is exactly L.
# 'archive' scenario: rival p = the archived rival stratum rates shrunk the same way (lead about +82). Rule: one-stage cluster bootstraps over 10 base tasks and 7 families (registered), 2.5/97.5, win = both lower bounds > 0.
# usage: p8_part2.py M(1|2|3) OUTER INNER OUT.json
import sys,json,numpy as np
M,OUTER,INNER,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
P='experiments/E-0059/results/probes/'; I=P+'inputs/'; d=json.load(open(I+'p3_ext_g359_g379.json')); U={v['task']:v for v in json.load(open(I+'universe.json'))['V']}
F=['Backg','Camer','Langu','Light','Objec','Robot','Senso']; B=sorted({U[v['task']]['base'] for v in d.values()}); assert len(B)==10
cnt=np.zeros((7,10)); so=np.zeros((7,10)); sr=np.zeros((7,10))
for v in d.values():
    f=F.index(U[v['task']]['family']); b=B.index(U[v['task']]['base']); cnt[f,b]+=1; ok=bool(v['ok']) and v['t_ok']<=280
    if v['run']=='g379': so[f,b]+=ok
    else: sr[f,b]+=ok
cnt=cnt/2  # each cell appears twice (two runs)
def shrink(s):
    pf=s.sum(1)/cnt.sum(1); return (s+2*pf[:,None])/(cnt+2)
po=shrink(so); pr_=shrink(sr); fo=so.sum(1)/cnt.sum(1); fr=sr.sum(1)/cnt.sum(1); fl=fo-fr
rng=np.random.Generator(np.random.PCG64(20261201))
def rival_for(L):
    if L is None: return pr_
    w=fl/fl.mean(); lo,hi=0.0,3.0
    f=lambda c: np.clip(po-(c*L*w)[:,None],0,1)
    for _ in range(60):
        c=(lo+hi)/2
        if (po-f(c)).mean()<L: lo=c
        else: hi=c
    return f((lo+hi)/2)
def boot(d,nb=INNER,ch=100):
    R=d.shape[0]; cb=d.reshape(R,7,10,M).mean((1,3)); cf=d.reshape(R,7,10*M).mean(2); ib=rng.integers(0,10,size=(nb,10)); iff=rng.integers(0,7,size=(nb,7)); lb=[];lf=[];ub=[];uf=[]
    for a in range(0,R,ch):
        sb=cb[a:a+ch][:,ib].mean(2); sf=cf[a:a+ch][:,iff].mean(2); q=np.percentile(sb,[2.5,97.5],axis=1); r=np.percentile(sf,[2.5,97.5],axis=1); lb.append(q[0]);ub.append(q[1]);lf.append(r[0]);uf.append(r[1])
    return [np.concatenate(x) for x in (lb,ub,lf,uf)]
rows=[]
for name,L in [('archive',None),('60',0.60),('40',0.40),('20',0.20),('10',0.10)]:
    pa=po; pb=rival_for(L); lead=float((pa-pb).mean()); A=rng.random((OUTER,7,10,M))<pa[None,:,:,None]; Bm=rng.random((OUTER,7,10,M))<pb[None,:,:,None]; dd=(A.astype(float)-Bm).reshape(OUTER,-1)
    lb,ub,lf,uf=boot(dd); est=dd.mean(1); win=(lb>0)&(lf>0); loss=(ub<=0)&(uf<=0)
    r=dict(M=M,pairs=70*M,scenario=name,model_lead=100*lead,ours_mean=100*float(pa.mean()),rival_mean=100*float(pb.mean()),p_win=float(win.mean()),p_base=float((lb>0).mean()),p_family=float((lf>0).mean()),p_loss=float(loss.mean()),est_mean=100*float(est.mean()),est_sd=100*float(est.std()),mc_se=float(np.sqrt(max(win.mean()*(1-win.mean()),1e-9)/OUTER)),hw_base=50*float((ub-lb).mean()),hw_family=50*float((uf-lf).mean()),min_est_win=100*float(est[win].min()) if win.any() else None)
    rows.append(r); print(json.dumps(r),flush=True)
json.dump(dict(M=M,outer=OUTER,inner=INNER,seed=20261201,family_leads_archive=[float(x) for x in fl],rows=rows),open(OUT,'w'),indent=1)
