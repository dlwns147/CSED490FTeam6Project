# E-0059 p6 part 2/3: p3's calibrated model and functions (exec of code/p3_precision.py up to its result loop, unchanged), registered rule:
# two one-stage cluster bootstraps (base task, family), 20,000 draws each, seed 20261201, 2.5/97.5 percentiles; win = both lower bounds > 0, confirmed loss = both upper bounds <= 0.
# usage: p6_precision.py OUT.json M SCEN PATTERN OUTER INNER   (M cells per family x base stratum: 1/2/3 = 70/140/210 pairs; SCEN obs176|p1noise|wide25; PATTERN observed|diffuse)
import sys,json,time,numpy as np
OUT,M,SC,PAT,OUTER,INNER=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4],int(sys.argv[5]),int(sys.argv[6]); OUTF=OUT
src=open('experiments/E-0059/code/p3_precision.py').read(); src=src[:src.index("res=dict(shrink")]
sys.argv=['p3','/dev/null','1000','2000']; exec(compile(src,'p3_precision.py','exec'))     # defines rng (seed 20261201), calibration SVAL, shrink, layout, draw_qA, make_B, family_leads, runs
kk,s=SVAL[SC]
def interval2(d,m,nb,ch=250):
    R=len(d); cb=d.reshape(R,7,10,m).mean((1,3)); cf=d.reshape(R,7,10*m).mean(2)
    ib=rng.integers(0,10,size=(nb,10)); iff=rng.integers(0,7,size=(nb,7)); out=[]
    for a in range(0,R,ch):
        sb=cb[a:a+ch][:,ib].mean(2); sf=cf[a:a+ch][:,iff].mean(2)
        out.append((np.percentile(sb,[2.5,97.5],axis=1),np.percentile(sf,[2.5,97.5],axis=1)))
    return d.mean(1),np.concatenate([o[0] for o in out],1),np.concatenate([o[1] for o in out],1)
def one(L):
    F,Bk=layout(M); q=draw_qA(OUTER,F,Bk,k=kk); qB=make_B(q,F,s,family_leads(L,PAT,shrink)); d=runs(q,1)-runs(qB,1)
    est,ib,iff=interval2(d,M,INNER); true=(q-qB).mean(1)
    win=(ib[0]>0)&(iff[0]>0); loss=(ib[1]<=0)&(iff[1]<=0)
    wc=np.maximum(est-ib[0],est-iff[0]); lc=np.maximum(ib[1]-est,iff[1]-est)      # estimate must exceed wc to win, be at or below -lc to be a confirmed loss (per simulated panel)
    dis=float((runs(q,1)!=runs(qB,1)).mean())
    return dict(lead=L,true_lead=float(true.mean()),p_win=float(win.mean()),mc_se=float(np.sqrt(win.mean()*(1-win.mean())/OUTER)),p_base=float((ib[0]>0).mean()),p_family=float((iff[0]>0).mean()),p_loss=float(loss.mean()),
      disc_1run=dis,est_mean=float(est.mean()),est_sd=float(est.std()),win_cut_mean=float(wc.mean()),win_cut_sd=float(wc.std()),loss_cut_mean=float(lc.mean()),loss_cut_sd=float(lc.std()),
      gap=float(wc.mean()+lc.mean()),hw_base=float(((ib[1]-ib[0])/2).mean()),hw_family=float(((iff[1]-iff[0])/2).mean()),min_est_win=float(est[win].min()) if win.any() else None,max_est_nowin=float(est[~win].max()) if (~win).any() else None)
rows=[]; t0=time.time(); leads=[0.07]+[round(0.10+0.005*i,3) for i in range(0,61)]; hit=None; after=0
for L in leads:
    r=one(L); r['sec']=round(time.time()-t0); rows.append(r); print(json.dumps(r),flush=True)
    if L<0.10: continue
    if r['true_lead']<L-0.002: r['clipped']=True; print('LEAD NOT REACHABLE IN THE MODEL (family failure mass cap): true',r['true_lead'],flush=True); break
    if r['p_win']>=0.8 and hit is None: hit=L
    if hit is not None:
        after+=1
        if after>=3: break
json.dump(dict(M=M,scenario=SC,pattern=PAT,kappa=kk,s=s,shrink=shrink,outer=OUTER,inner=INNER,seed=20261201,first_80=hit,rows=rows),open(OUTF,"w"),indent=1)
