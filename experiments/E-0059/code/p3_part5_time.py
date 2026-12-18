# E-0059 p3 part 5: board hours for 70 / 140 / 210 pairs (bootstrap from the recorded episode times by outcome, swaps included) and what the time of an episode is made of. Records only; the board is not touched.
import json,numpy as np,math
P='experiments/E-0059/results/probes/'; d=json.load(open(P+'inputs/p3_ext_g359_g379.json')); ls=json.load(open(P+'inputs/p3_logsec.json')); out=[]; pr=lambda *a: out.append(' '.join(str(x) for x in a))
R={}; BETA={}
for run in ('g359','g379'):
    ks=sorted([k for k in d if d[k]['run']==run],key=lambda k:ls[k]['mtime']); m=np.array([ls[k]['mtime'] for k in ks]); gap=np.diff(m,prepend=np.nan)
    R[run]={d[k]['task']:dict(gap=g,sec=ls[k]['sec'],ok=d[k]['ok'],acts=d[k]['acts'],holds=d[k]['holds'],ninf=d[k]['ninf'],t=d[k]['t'],dd=d[k]['dd'],pi_ms=d[k]['pi_ms']) for k,g in zip(ks,gap)}
    # first episode of a run has no gap: use its logged seconds + the median (gap - sec) of the others
    ov=np.nanmedian([v['gap']-v['sec'] for v in R[run].values()]); 
    for v in R[run].values():
        if np.isnan(v['gap']): v['gap']=v['sec']+ov
    g=np.array([v['gap'] for v in R[run].values()]); s=np.array([v['sec'] for v in R[run].values()])
    pr(f'## {run}: episode seconds from consecutive output times (all-inclusive) mean {g.mean():.1f}, median {np.median(g):.1f}; harness-printed episode loop seconds mean {s.mean():.1f}; per-episode overhead outside the loop (gap - loop): median {ov:.1f} s, mean {np.mean(g-s):.1f} s; whole run {g.sum()/3600:.2f} h')
    for ok in (True,False):
        sel=[v for v in R[run].values() if v['ok']==ok]; pr(f'- {"success" if ok else "failure"}: n {len(sel)}, gap mean {np.mean([v["gap"] for v in sel]):.1f} s (median {np.median([v["gap"] for v in sel]):.1f}), ticks mean {np.mean([v["t"] for v in sel]):.0f}, decisions mean {np.mean([v["ninf"] for v in sel]):.1f}')
    # regression of the loop seconds on executed actions, hold ticks, decisions
    X=np.array([[1,v['acts'],v['holds']] for v in R[run].values()],float); beta,res,rk,sv=np.linalg.lstsq(X,s,rcond=None); pred=X@beta   # decisions = executed actions / E exactly in both runners (collinear): their cost sits in b
    se=np.sqrt(np.diag(np.linalg.pinv(X.T@X))*((s-pred)**2).sum()/(len(s)-3))
    pr(f'- (poorly identified: acts and holds are nearly collinear in the rival, holds are about constant in ours; R2 below; do not read the split) loop seconds = a + b*executed actions (incl. 1/E of a decision) + c*hold ticks: a {beta[0]:.1f}+-{se[0]:.1f}, b {beta[1]:.3f}+-{se[1]:.3f} s/action, c {beta[2]:.3f}+-{se[2]:.3f} s/hold tick; R2 {1-((s-pred)**2).sum()/((s-s.mean())**2).sum():.3f}')
    tot=s.sum(); parts=dict(actions=beta[1]*X[:,1].sum(),holds=beta[2]*X[:,2].sum(),const=beta[0]*len(s))
    pr('- (same caveat) share of the loop time (fit): '+', '.join(f'{k} {100*v/tot:.0f}%' for k,v in parts.items()))
    BETA[run]=beta.tolist()
# Pi compute time (what the policy is shown as delay): TV stored delays x 50 ms (upper bound of ms), ours the four timings per decision
tvd=np.mean([sum(v['dd'])*0.05 for v in R['g359'].values()]); pr(f'- rival: stored delays sum to {tvd:.1f} s of Pi time per episode (decision time ceil(ms/50)*50 ms; mean {np.mean([np.mean(v["dd"]) for v in R["g359"].values()])*50:.0f} ms per decision), i.e. {100*tvd/np.mean([v["sec"] for v in R["g359"].values()]):.0f}% of its loop seconds')
pm=[np.array(v['pi_ms']) for v in R['g379'].values() if v['pi_ms']]; 
pr(f'- ours: per decision the four recorded timings (ms) mean {np.mean(np.concatenate(pm),0).round(1).tolist()} (the last is the wall time of plan() incl. link); per episode {np.mean([a[:,3].sum() for a in pm])/1000:.1f} s of {np.mean([v["sec"] for v in R["g379"].values()]):.0f} s loop seconds')
# bootstrap of board hours: resample cells (pair of ours+rival times of the same cell), swaps 2 x 2 min per stage of <=3.5 h block
rng=np.random.RandomState(20261219); tasks=sorted(set(R['g359'])&set(R['g379']),key=lambda x:x if isinstance(x,int) else 0); tasks=[t for t in R['g359'] if t in R['g379'] and isinstance(t,int)]
A=np.array([R['g379'][t]['gap'] for t in tasks]); B=np.array([R['g359'][t]['gap'] for t in tasks]); okA=np.array([R['g379'][t]['ok'] for t in tasks]); okB=np.array([R['g359'][t]['ok'] for t in tasks])
def hours(n,swap_min=2.0,stage_h=4.0,runs=1):
    idx=rng.randint(0,len(tasks),size=n); s=(A[idx].sum()+B[idx].sum())*runs/3600; st=1
    while True:
        st2=math.ceil((s+st*2*swap_min/60)/stage_h); 
        if st2==st: break
        st=st2
    return s+st*2*swap_min/60,st
pr('\n## board hours, pairs of cells, one run per policy per cell, swaps 2 x 2 min per stage (stages of at most 4 h, swaps counted: two per stage), 20,000 resamples of cells (seed 20261219)')
pr('| pairs | mean h | median h | 2.5-97.5% | stages | without swaps (mean) | at medians of ours/rival (h) | two runs per cell (mean h) |\n|---|---|---|---|---|---|---|---|')
res={}
for n in (70,140,210):
    H=np.array([hours(n)[0] for _ in range(20000)]); H2=np.array([hours(n,runs=2)[0] for _ in range(2000)]); st=hours(n)[1]
    med=n*(np.median(A)+np.median(B))/3600
    pr(f'| {n} | {H.mean():.1f} | {np.median(H):.1f} | {np.percentile(H,2.5):.1f}-{np.percentile(H,97.5):.1f} | {st} | {n*(A.mean()+B.mean())/3600:.1f} | {med:.1f} | {H2.mean():.1f} |'); res[n]=dict(mean=float(H.mean()),lo=float(np.percentile(H,2.5)),hi=float(np.percentile(H,97.5)),stages=st)
# time saved if the hold ticks were not rendered / the recorded delays were replayed
bb=BETA['g359']; bo=BETA['g379']
hold_save_tv=bb[2]*sum(R['g359'][t]['holds'] for t in tasks)/3600; hold_save_o=bo[2]*sum(R['g379'][t]['holds'] for t in tasks)/3600
pr(f'\n- time attributed to hold ticks (fit): rival {hold_save_tv:.1f} h of {B.sum()/3600:.1f} h (210 cells), ours {hold_save_o:.1f} h of {A.sum()/3600:.1f} h; per-episode overhead outside the loop: rival {np.mean([R["g359"][t]["gap"]-R["g359"][t]["sec"] for t in tasks])/60:.1f} min x 210 = {np.sum([R["g359"][t]["gap"]-R["g359"][t]["sec"] for t in tasks])/3600:.1f} h, ours {np.sum([R["g379"][t]["gap"]-R["g379"][t]["sec"] for t in tasks])/3600:.1f} h')
json.dump(res,open(P+'p3/board_hours.json','w'),indent=1)
open(P+'p3_part5_time.md','w').write('\n'.join(out)); print('\n'.join(out))
