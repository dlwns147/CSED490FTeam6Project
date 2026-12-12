#!/usr/bin/env python3
"""E-0036 analysis. Usage:
  analyze.py build RAWDIR RESULTS_DIR      raw run jsons -> RESULTS_DIR/per_unit.jsonl, outputs.jsonl, metrics.json, breakdown.md
  analyze.py verdict RESULTS_DIR OUT.json   registered test + decision table (reads RESULTS_DIR/per_unit.jsonl) -> verdict_record.json
Raw names: {F3|F2|static}_{E8|RC}_t{task}_c{chunk}.json. Unit = (family, task, init); both arms share units.
Registered test: task-cluster bootstrap of the paired difference RC - E8 (20k draws, seed 20261201, 95% two-sided percentile, strict bounds)."""
import sys, json, glob, re, os, numpy as np
FAMS=('F3','F2','static'); NBOOT=20000; SEED=20261201
METRIC={'F3':'success_60s','F2':'success_60s_F2','static':'success_220steps_static'}
OFF_TH=0.08  # m, descriptive only (not registered): target-receptacle xy distance 20 steps after a release above which the release counts as off-target

def phase(r):
    rc=r['rc']
    if r['ok']: return 'success'
    if r['t_lift'] is None: return 'grasp'
    if not any(x['lifted'] for x in rc['rel']): return 'carry'
    return 'place'

def build(raw,res):
    os.makedirs(res,exist_ok=True); U=[]; O=[]
    for f in sorted(glob.glob(f'{raw}/*.json')):
        m=re.match(r'(F3|F2|static)_(E8|RC)_t(\d+)_c(\d+)\.json$',os.path.basename(f))
        if not m: continue
        fam,arm,t,c=m.group(1),m.group(2),int(m.group(3)),int(m.group(4)); d=json.load(open(f)); A=d['args']; assert A['rc']==int(arm=='RC'),f
        for r in d['rows']:
            init=A['init0']+r['ep']; unit=f'{fam}_t{t}_i{init}'; rc=r['rc']; ph=phase(r)
            U.append(dict(metric=METRIC[fam],group=arm,unit=unit,value=float(r['ok']),by=dict(task=str(t),init=str(init),family=fam),ran_on='sim'))
            dec=[dict(t_plan=x['t_plan'],d=x['d'],kopen=x['kopen'],post=x['postponed_by_e8'],ext=x['extended'],req=x['req'],exec_prefix=x['exec_prefix'],
                      grip=(x['grip_ch'] if x['kopen'] is not None else ''.join('C' if g>0 else 'O' for g in x['grip_ch']))) for x in rc['dec']]
            O.append(dict(unit=unit,family=fam,arm=arm,task=t,init=init,ok=bool(r['ok']),t=r['t'],t_ok=r['t_ok'],t_lift=r['t_lift'],phase=ph,n_dec=len(dec),dec=dec,rel=rc['rel'],
                          final_off_tgt_rec_xy=rc['final_off_tgt_rec_xy'],tfin=r['e33']['tfin'],rfin=r['e33']['rfin'],drmin=r['e33']['drmin'],ran_on='sim'))
    with open(f'{res}/per_unit.jsonl','w') as fh: [fh.write(json.dumps(u)+'\n') for u in U]
    with open(f'{res}/outputs.jsonl','w') as fh: [fh.write(json.dumps(o)+'\n') for o in O]
    json.dump(dict(n_units=len(U),by_family_arm={f'{fa}/{ar}':sum(1 for o in O if o['family']==fa and o['arm']==ar) for fa in FAMS for ar in ('E8','RC')},
                   success={f'{fa}/{ar}':(float(np.mean([o['ok'] for o in O if o['family']==fa and o['arm']==ar])) if any(o['family']==fa and o['arm']==ar for o in O) else None) for fa in FAMS for ar in ('E8','RC')}),open(f'{res}/metrics.json','w'),indent=1)
    breakdown(O,res)

def breakdown(O,res):
    L=['# E-0036 breakdown (descriptive; numbers computed by code/analyze.py)\n']
    for fa in FAMS:
        o=[x for x in O if x['family']==fa]
        if not o: continue
        L.append(f'\n## {fa}\n\n| task | n E8 | succ E8 | n RC | succ RC | diff |\n|--|--|--|--|--|--|')
        for t in sorted({x['task'] for x in o}):
            e=[x['ok'] for x in o if x['task']==t and x['arm']=='E8']; r=[x['ok'] for x in o if x['task']==t and x['arm']=='RC']
            L.append(f"| {t} | {len(e)} | {np.mean(e) if e else float('nan'):.2f} | {len(r)} | {np.mean(r) if r else float('nan'):.2f} | {(np.mean(r)-np.mean(e)) if e and r else float('nan'):+.2f} |")
        L.append('\n| arm | n | success | failure phase (grasp/carry/place) | decisions/ep | decisions with open postponed by E8 / ep | extended / ep | mean exec prefix | releases/ep | releases lifted | release off20>%.2f m | median off(tgt,rec) at release |\n|--|--|--|--|--|--|--|--|--|--|--|--|'%OFF_TH)
        for ar in ('E8','RC'):
            q=[x for x in o if x['arm']==ar]
            if not q: continue
            ph={p:sum(1 for x in q if x['phase']==p) for p in ('grasp','carry','place')}
            dd=[y for x in q for y in x['dec']]; pf=[y['exec_prefix'] for y in dd if y['exec_prefix'] is not None]
            rl=[y for x in q for y in x['rel']]; lf=[y for y in rl if y['lifted']]; o20=[y['off20'] for y in lf if y['off20'] is not None]; of=[y['off_tgt_rec_xy'] for y in lf if y['off_tgt_rec_xy'] is not None]
            L.append(f"| {ar} | {len(q)} | {np.mean([x['ok'] for x in q]):.3f} | {ph['grasp']}/{ph['carry']}/{ph['place']} | {len(dd)/len(q):.1f} | {sum(y['post'] for y in dd)/len(q):.2f} | {sum(y['ext'] for y in dd)/len(q):.2f} | {np.mean(pf) if pf else float('nan'):.2f} | {len(rl)/len(q):.2f} | {len(lf)} | {sum(1 for v in o20 if v>OFF_TH)}/{len(o20)} | {np.median(of) if of else float('nan'):.3f} |")
        ts=[x['t_ok'] for x in o if x['ok'] and x['t_ok'] is not None]
    open(f'{res}/breakdown.md','w').write('\n'.join(L)+'\n')

def boot(diff_by_task,rng):
    """diff_by_task {task: [unit diffs]}; resample tasks; statistic = pooled mean of unit diffs."""
    ts=sorted(diff_by_task); S=np.array([sum(diff_by_task[t]) for t in ts],float); N=np.array([len(diff_by_task[t]) for t in ts],float)
    ix=rng.integers(0,len(ts),(NBOOT,len(ts))); v=S[ix].sum(1)/N[ix].sum(1); return float(S.sum()/N.sum()),float(np.percentile(v,2.5)),float(np.percentile(v,97.5))

def pairs(U,fam):
    g={}
    for u in U:
        if u['by']['family']==fam: g.setdefault(u['group'],{})[u['unit']]=(u['value'],u['by']['task'])
    e,r=g.get('E8',{}),g.get('RC',{}); both=sorted(set(e)&set(r))
    return both,e,r

def decide(U,n_f3=200,n_static=100):
    out={}; rng=np.random.default_rng(SEED)
    for fam,n in (('F3',n_f3),('F2',100),('static',n_static)):
        both,e,r=pairs(U,fam)
        if not both: out[fam]=None; continue
        dbt={}
        for u in both: dbt.setdefault(e[u][1],[]).append(r[u][0]-e[u][0])
        m,lo,hi=boot(dbt,rng)
        out[fam]=dict(n_pairs=len(both),n_expected=n,n_E8=len(e),n_RC=len(r),E8=float(np.mean([e[u][0] for u in both])),RC=float(np.mean([r[u][0] for u in both])),diff=m,lo=lo,hi=hi,
                      task_diffs={t:float(np.mean(v)) for t,v in sorted(dbt.items())},discordant=dict(rc_only=sum(1 for u in both if r[u][0]>e[u][0]),e8_only=sum(1 for u in both if r[u][0]<e[u][0])))
    f3,st=out['F3'],out['static']
    if f3 is None or f3['n_pairs']<n_f3 or f3['n_E8']!=f3['n_RC'] or st is None or st['n_pairs']<n_static or st['n_E8']!=st['n_RC']:
        d,a='INCOMPLETE','no decision: a registered arm or cell is missing (F3 needs %d pairs, static %d); re-run the missing cells'%(n_f3,n_static)
    elif f3['diff']>=0.10 and f3['lo']>0 and st['lo']>-0.05: d,a='WIN','RC becomes the deployed loop for D2; board stage (own prereg: E8, RC, TurboVLA)'
    elif f3['hi']<0.10: d,a='KILL','keep E8; release postponement is not the F3 limit for this head'
    else: d,a='INCONCLUSIVE','keep E8, no board stage'
    out['decision']=d; out['action']=a; return out

def verdict(res,outp):
    U=[json.loads(l) for l in open(f'{res}/per_unit.jsonl') if l.strip()]; o=decide(U)
    o['rule']=dict(win='F3 diff>=+0.10 and lo>0 and static lo>-0.05',kill='F3 hi<+0.10',test='task-cluster bootstrap 20k seed 20261201, 95% percentile, strict bounds')
    json.dump(o,open(outp,'w'),indent=1); print(json.dumps({k:v for k,v in o.items() if k in('decision','action')}),{f:(o[f] and {k:round(v,3) if isinstance(v,float) else v for k,v in o[f].items() if k in('n_pairs','E8','RC','diff','lo','hi')}) for f in FAMS})

if __name__=='__main__':
    if sys.argv[1]=='build': build(sys.argv[2],sys.argv[3])
    elif sys.argv[1]=='verdict': verdict(sys.argv[2],sys.argv[3])
