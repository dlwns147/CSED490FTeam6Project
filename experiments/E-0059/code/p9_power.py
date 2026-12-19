# E-0059 p9 part 1: chance that 70 stratified pairs give both registered ratio lower bounds > 1, resampling the archived g379/g359 pairs.
# One replicate: for each of the 70 family x base-task strata draw one archived pair at random (the archive has 210 pairs in 65 of the 70 strata, 1 to 7 per stratum; an empty stratum draws from the pairs of the same family in other base tasks); registered analysis (two cluster bootstraps, 20,000 draws, PCG64 20261201, fresh generator per replicate).
# True ratio R: ours' charged minutes (all of them, failures included) are multiplied by R0/R, R0 = the archive's equal-family ratio, so the population ratio is R with success untouched. 'archived' = R0 (no scaling).
# usage: p9_power.py OUT.json REPS
import sys,json,numpy as np,multiprocessing as mp; sys.path.insert(0,'experiments/E-0059/code'); import analyze_e0059_throughput as T
P='experiments/E-0059/results/probes/'; d=json.load(open(P+'inputs/p3_ext_g359_g379.json')); U={x['task']:x for x in json.load(open(P+'inputs/universe.json'))['V']}
pairs={}
for x in d.values(): pairs.setdefault(x['task'],{})[x['run']]=x
cells=[dict(task=t,init=0,family=U[t]['family'],base=U[t]['base']) for t in sorted(pairs)]
strata={}
for c in cells: strata.setdefault((c['family'],c['base']),[]).append(c['task'])
famtasks={}
for c in cells: famtasks.setdefault(c['family'],[]).append(c['task'])
ALL=[(f,b) for f in sorted(famtasks) for b in sorted({c['base'] for c in cells})]
def mins(x,key): return (x['t_ok']*0.05/60) if x['ok'] else (1.0 if key=='fixed' else x['t']*0.05/60)
def per_of(tasks,scale):
    per={a:dict(succ=[],min_fixed=[],min_own=[]) for a in T.ARMS}
    for t in tasks:
        for a,run,s in (('ours','g379',scale),('rival','g359',1.0)):
            x=pairs[t][run]; per[a]['succ'].append(int(x['ok'])); per[a]['min_fixed'].append(mins(x,'fixed')*s); per[a]['min_own'].append(mins(x,'own')*s)
    return per
allt=[c['task'] for c in cells]; fam_all=[U[t]['family'] for t in allt]; base_all=[U[t]['base'] for t in allt]
R0=T.estimate(per_of(allt,1.0),fam_all,base_all,'family')['fixed']['ratio']
def rep(args):
    R,seed=args; rng=np.random.default_rng(seed); tasks=[]; 
    for k in ALL: tasks.append(int(rng.choice(strata.get(k) or famtasks[k[0]])))
    fam=[U[t]['family'] for t in tasks]; base=[U[t]['base'] for t in tasks]; per=per_of(tasks,R0/R)
    iv,_=T.intervals(per,fam,base,20000,'family'); est=T.estimate(per,fam,base,'family')['fixed']['ratio']; lo=[iv['ratio'][ax][0] for ax in ('base_task','family')]
    dd=iv['diff']; return dict(lo=lo,est=est,win=bool(min(lo)>1),veto=bool(dd['base_task'][1]<0 and dd['family'][1]<0))
if __name__=='__main__':
    out=sys.argv[1]; reps=int(sys.argv[2]); print('strata sizes',sorted(set(len(v) for v in strata.values())),'n strata filled',len(strata),'of',len(ALL),'R0',R0,flush=True)
    grid=[1.1,1.2,1.3,1.45,1.6,1.8,2.0,2.3,R0]; res={}
    with mp.Pool(8) as pool:
        for R in grid:
            r=pool.map(rep,[(R,1000*i+int(R*1000)) for i in range(reps)]); lo=np.array([min(x['lo']) for x in r])
            res[f'{R:.3f}']=dict(R=R,reps=reps,p_win=float(np.mean([x['win'] for x in r])),lo_p05=float(np.percentile(lo,5)),lo_median=float(np.median(lo)),est_median=float(np.median([x['est'] for x in r])),est_p05_p95=[float(np.percentile([x['est'] for x in r],q)) for q in (5,95)],p_veto=float(np.mean([x['veto'] for x in r])))
            print(R,res[f'{R:.3f}'],flush=True)
    # ratio with 80% win probability by linear interpolation on the grid
    g=sorted(res.values(),key=lambda v:v['R']); r80=None
    for a,b in zip(g,g[1:]):
        if a['p_win']<0.8<=b['p_win']: r80=a['R']+(0.8-a['p_win'])*(b['R']-a['R'])/(b['p_win']-a['p_win'])
    if g[0]['p_win']>=0.8: r80='<=%s'%g[0]['R']
    json.dump(dict(R0=R0,grid=res,ratio_for_80pct_win=r80,note='success untouched; ours minutes scaled by R0/R; one pair per (family, base) stratum; empty strata borrow a pair of the same family'),open(out,'w'),indent=1); print('R80',r80)
