# E-0032 stage-S analyzer (rev 3). python code/analyze.py EVAL_ROOT [--out results/analysis]  with EVAL_ROOT/{base,C,R}/e_p<id>.json (1 ep) and e_s<task>.json (20 eps)
# Primary: the 105 Plus L10 cells; paired difference per cell vs base; task-cluster bootstrap (10 LIBERO-10 tasks, 20000 draws, seed 20261201), two-sided 95% percentile interval, bounds inclusive.
# Missing rule: a cell missing for any arm (after the single re-run) is dropped for all arms and counted. GO / FUTILE / INCONCLUSIVE per prereg rev 3; R-C reported; secondary (std 10x20) descriptive.
# Mechanism per arm and task: no-lift failures (rev 3 lift rule: a close counts as a lift if the target object rises > 2 cm within the next 40 control steps), closes per episode, failure phase.
import json,glob,os,sys,hashlib,collections
import numpy as np
root=sys.argv[1]; out=sys.argv[sys.argv.index('--out')+1] if '--out' in sys.argv else os.path.dirname(os.path.abspath(__file__))+'/../results/analysis'; os.makedirs(out,exist_ok=True)
here=os.path.dirname(os.path.abspath(__file__)); ARMS=['base','C','R']
CL=json.load(open('/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/bench/libero_plus/libero/libero/benchmark/task_classification.json'))['libero_10']
ST=['KITCHEN_SCENE3_turn_on','KITCHEN_SCENE4_put_the_black_bowl','KITCHEN_SCENE6_put_the_yellow','KITCHEN_SCENE8_put_both','LIVING_ROOM_SCENE1_put_both','LIVING_ROOM_SCENE2_put_both_the_alphabet','LIVING_ROOM_SCENE2_put_both_the_cream','LIVING_ROOM_SCENE5','LIVING_ROOM_SCENE6','STUDY_SCENE1']
task_of={}; cat_of={}
for e in CL:
    for i,s in enumerate(ST):
        if e['name'].startswith(s): task_of[e['id']-1]=i; cat_of[e['id']-1]=e['category']; break
def lift_info(tr,win=40,rise=0.02):
    g=[r[7]>0 for r in tr]; z=[r[3] for r in tr]; cl=[i for i in range(len(tr)) if g[i] and (i==0 or not g[i-1])]
    lifts=[c for c in cl if z[c+1:c+1+win] and max(z[c+1:c+1+win])-z[c]>rise]; return len(cl),len(lifts)
def load(arm):
    U={}
    for f in glob.glob(f'{root}/{arm}/e_*.json'):
        nm=os.path.basename(f)[2:-5]; d=json.load(open(f))
        for r in d['rows']:
            ncl,nlf=lift_info(r['tr']); ok=bool(r['ok'])
            ph='success' if ok else ('no_lift' if nlf==0 else 'lifted_not_completed')
            U[f'{nm}_{r["ep"]}']=dict(unit=f'{nm}_{r["ep"]}',cell=nm,ok=ok,t=r['t'],closes=ncl,lifts=nlf,phase=ph,t_lift=r.get('t_lift'),task=(task_of[int(nm[1:])] if nm[0]=='p' else int(nm[1:])),suite='plus' if nm[0]=='p' else 'std',family=cat_of.get(int(nm[1:])) if nm[0]=='p' else 'standard')
    return U
D={a:load(a) for a in ARMS}
plus=sorted({u for a in ARMS for u in D[a] if u.startswith('p')}); present=[u for u in plus if all(u in D[a] for a in ARMS)]; dropped=[u for u in plus if u not in present]
rng=np.random.default_rng(20261201)
def boot(units,fa,fb):   # paired diff fa-fb, cluster = task
    T=sorted({D['base'][u]['task'] for u in units}); idx={t:[u for u in units if D['base'][u]['task']==t] for t in T}
    d={u:float(fa(u))-float(fb(u)) for u in units}; pt=100*np.mean([d[u] for u in units])
    s=np.array([[sum(d[u] for u in idx[t]) for t in T],[len(idx[t]) for t in T]],float); n=len(T); B=np.empty(20000)
    for b in range(20000):
        k=rng.integers(0,n,n); B[b]=100*s[0][k].sum()/s[1][k].sum()
    return dict(diff_pp=pt,lo=float(np.percentile(B,2.5)),hi=float(np.percentile(B,97.5)),n_cells=len(units),n_tasks=n)
okf=lambda a:(lambda u:D[a][u]['ok'])
res={'n_plus_cells_total':len(plus),'n_plus_cells_used':len(present),'dropped_cells':dropped,'rates_pct':{a:100*np.mean([D[a][u]['ok'] for u in present]) for a in ARMS} if present else {}}
if present:
    for a in ('C','R'): res['diff_'+a+'_vs_base']=boot(present,okf(a),okf('base'))
    res['diff_R_minus_C']=boot(present,okf('R'),okf('C'))
    best='R' if res['diff_R_vs_base']['diff_pp']>res['diff_C_vs_base']['diff_pp'] else 'C'   # exact tie -> C
    bd=res['diff_'+best+'_vs_base']
    if bd['diff_pp']>=8 and bd['lo']>0: dec='GO'
    elif res['diff_C_vs_base']['hi']<5 and res['diff_R_vs_base']['hi']<5: dec='FUTILE'
    else: dec='INCONCLUSIVE'
    res.update(best_arm=best,decision=dec,board_candidate=best if dec=='GO' else None)
# secondary: standard panel, descriptive (per task rate, 20 eps)
sec={}
for a in ARMS:
    for u,v in D[a].items():
        if v['suite']=='std': sec.setdefault(a,collections.defaultdict(list))[v['task']].append(v['ok'])
res['secondary_std_rate_by_task']={a:{int(t):round(100*np.mean(x),1) for t,x in sorted(sec[a].items())} for a in sec}
res['secondary_std_rate']={a:round(100*np.mean([y for x in sec[a].values() for y in x]),1) for a in sec}
# per-task paired table (primary)
rows=[]
for t in range(10):
    us=[u for u in present if D['base'][u]['task']==t]
    if us: rows.append(dict(task=t,n=len(us),**{a:round(100*np.mean([D[a][u]['ok'] for u in us]),1) for a in ARMS}))
res['primary_by_task']=rows
# mechanism table per arm and task (all units of both panels)
mech=[]
for a in ARMS:
    for t in range(10):
        us=[v for v in D[a].values() if v['task']==t]
        if not us: continue
        f=[v for v in us if not v['ok']]
        mech.append(dict(arm=a,task=t,episodes=len(us),fail=len(f),no_lift=sum(v['phase']=='no_lift' for v in f),lifted_not_completed=sum(v['phase']=='lifted_not_completed' for v in f),closes_per_ep=round(float(np.mean([v['closes'] for v in us])),2),closes_per_nolift_fail=round(float(np.mean([v['closes'] for v in f if v['phase']=='no_lift'])),2) if any(v['phase']=='no_lift' for v in f) else None,mean_t=round(float(np.mean([v['t'] for v in us])),0)))
res['mechanism']=mech
# discordant cells (primary)
res['discordant']={a:dict(gain=[u for u in present if D[a][u]['ok'] and not D['base'][u]['ok']],loss=[u for u in present if D['base'][u]['ok'] and not D[a][u]['ok']]) for a in ('C','R')}
json.dump(res,open(out+'/analysis.json','w'),indent=1,default=float)
with open(out+'/outputs.jsonl','w') as f:
    for a in ARMS:
        for v in D[a].values(): f.write(json.dumps(dict(arm=a,**v))+'\n')
with open(out+'/per_unit.jsonl','w') as f:
    for a in ARMS:
        for v in D[a].values(): f.write(json.dumps(dict(metric='success',group=a,unit=v['unit'],value=float(v['ok']),split=v['suite'],by=dict(task=v['task'],arm=a,failure_phase=v['phase'])))+'\n')
print(json.dumps({k:v for k,v in res.items() if k not in('mechanism','primary_by_task','discordant','secondary_std_rate_by_task','dropped_cells')},default=float,indent=1))
