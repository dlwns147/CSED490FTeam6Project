# E-0020 finalize: capture jsons (+ optional expert_gate.json) -> record checks, per_unit.jsonl, metrics.json, outputs.jsonl, decision.json.
# usage: python3 finalize.py --cap DIR --out DIR [--expert expert_gate.json] [--tasks 10 --eps 5] [--done results/finalize.done --runs id,id]
# Unit = task (task-weighted fraction): value = mean over that task's eligible episodes of the switch (mean of 4 noise draws).
import sys,os,json,glob,argparse,collections,numpy as np
ap=argparse.ArgumentParser(); ap.add_argument('--cap',required=True); ap.add_argument('--out',required=True); ap.add_argument('--expert',default='')
ap.add_argument('--tasks',type=int,default=10); ap.add_argument('--eps',type=int,default=5); ap.add_argument('--cells',default='s0B,s1A'); ap.add_argument('--done',default=''); ap.add_argument('--runs',default='')
ap.add_argument('--require_expert',type=int,default=0)
A=ap.parse_args()
HERE=os.path.dirname(os.path.abspath(__file__)); sys.argv=[sys.argv[0],A.cap,A.out]
sys.path.insert(0,HERE); import score_nameprobe as S   # reuse the registered scoring functions (hit, disp1, disp8, cos, score_rec, ci)
LAY={'s0B':'decorrelated_layout0','s1A':'decorrelated_layout1'}; TOL=1e-5; D=2
eps=S.load(); raw={}
for f in sorted(glob.glob(f'{A.cap}/hmu_*.json')): raw[os.path.basename(f)]=json.load(open(f))
def to_norm(win,amin,amax): return np.clip(2*(np.asarray(win,float)[:,:2]-amin)/(amax-amin)-1,-1,1)   # clipped normalised planar command, per action
problems=[]; rec_rows=[]; per_unit=[]; outputs=[]
def check_rec(e,kind):
    r=e[kind]
    if not r: return None
    amin=np.array(r['amin'])[:2]; amax=np.array(r['amax'])[:2]
    d=float(np.abs(to_norm(r['replay'],amin,amax)-to_norm(r['fact'],amin,amax)).max()) if 'replay' in r else None
    ok_idx=(r['i']==r['t_arr']-r['t_req']==D)
    ok_pre=(len(r.get('prefix',[]))==D) if kind=='np' else True
    side=f"{A.cap}/exp_{e['cell']}_t{e['task']}_ep{e['ep']}.npz"; side_ok=None
    if kind=='np':
        side_ok=os.path.exists(side)
        if side_ok:
            z=np.load(side,allow_pickle=True); side_ok=all(k in z.files for k in ('rgb','rgb2','rgb_prev','rgb2_prev','state','state_prev','ee','posA','posB','rng_cpu','rng_cuda'))
    ok=bool(d is not None and d<=TOL and ok_idx and ok_pre and (side_ok in (None,True)))
    return dict(cell=e['cell'],task=e['task'],ep=e['ep'],kind=kind,replay_maxabs_norm=d,tol=TOL,index_ok=bool(ok_idx),prefix_ok=bool(ok_pre),sidecar_ok=side_ok,record_ok=ok)
res={}
for cell,lay in LAY.items():
    if cell not in A.cells.split(','): continue
    es=[e for e in eps if e['cell']==cell]; tasks=collections.defaultdict(list)
    for e in es:
        cm=[check_rec(e,'np'),check_rec(e,'nr')]; rec_rows+= [c for c in cm if c]
        if e['np']:
            c=cm[0]
            if not c['record_ok']: problems.append(f"{lay} task {e['task']} ep {e['ep']}: record check failed {c}"); continue
            sc=S.score_rec(e['np']); sr=S.score_rec(e['nr']) if e['nr'] else None
            tasks[e['task']].append((e,sc,sr))
            outputs.append(dict(layout=lay,task=e['task'],ep=e['ep'],t_req=e['np']['t_req'],t_arr=e['np']['t_arr'],i=e['np']['i'],bearing_deg=e['np']['ang'],disp_mm=e['np']['disp_mm'],
                nameA=e['np']['A'],nameB=e['np']['B'],factual_instr=e['np']['instr'],first_action_qA=[q[0] for q in e['np']['qA']],first_action_qB=[q[0] for q in e['np']['qB']],
                n_tokens=None,hitA=sc['hitA'],hitB=sc['hitB'],switch=sc['switch'],switch_per_draw=sc['sw_seeds'],margin_A=sc['marginA'],margin_B=sc['marginB'],commanded_mm=sc['dmm'],
                switch8=sc['switch8'],reset_switch=(sr['switch'] if sr else None),first_lift=e['first_lift'],ok=e['ok']))
    for t in range(A.tasks):
        L=tasks.get(t,[])
        if not L: continue
        def row(metric,vals): per_unit.append(dict(metric=metric,group=lay,unit=f't{t}',value=float(np.mean(vals)),by=dict(task=t,layout=lay,n_eps=len(L))))
        row('first_action_switch_fraction',[x[1]['switch'] for x in L]); row('first_action_switch_fraction_8act',[x[1]['switch8'] for x in L])
        row('first_action_hit_name_to_object',[0.5*(x[1]['hitA']+x[1]['hitB']) for x in L])
        row('commanded_mm_one_action',[x[1]['dmm'] for x in L])
        pr=[x for x in L if x[2]]
        if pr: row('reset_first_action_switch_fraction',[x[2]['switch'] for x in pr]); row('moving_minus_reset_switch',[x[1]['switch']-x[2]['switch'] for x in pr])
    bt={t:[x[1]['switch'] for x in L] for t,L in tasks.items()}; bt8={t:[x[1]['switch8'] for x in L] for t,L in tasks.items()}
    nes=len(es); nel=sum(len(L) for L in tasks.values())
    res[lay]=dict(cell=cell,n_episodes=nes,n_eligible_record_ok=nel,n_tasks=len(tasks),
        excl_no_moving_replan=sum(1 for e in es if (e['npx'] or {}).get('seen',0)==0),
        excl_moving_but_bearing_lt15=sum(1 for e in es if (e['npx'] or {}).get('seen',0)>0 and not e['np']),
        excl_record_failed=sum(1 for e in es if e['np'])-nel,
        switch_1act=S.ci(bt),switch_8act=S.ci(bt8),tasks_with_eligible=sorted(tasks),
        episodes_per_task={t:len([e for e in es if e['task']==t]) for t in range(A.tasks)})
    res[lay]['complete_panel']=bool(nes==A.tasks*A.eps)
exp=None
if A.expert and os.path.exists(A.expert): exp=json.load(open(A.expert))['res']
dec={}
for lay,r in res.items():
    c=r['switch_1act']; q=(exp['layouts'][lay]['qualifies'] if exp and lay in exp['layouts'] else None)
    if c is None: a='open: no eligible record'
    elif q is False: a='open: expert gate failed (horizon left open; qualified 8-action result reported separately)'
    elif q is None: a='pending: expert gate not run'
    elif c[1][0]>0.5: a='above 0.50: record majority steering (C-0025)'
    elif c[1][1]<0.5: a='below 0.50: record infrequent switching'
    else: a='interval spans 0.50: unresolved'
    dec[lay]=dict(interval=c,expert_qualifies=q,action=a)
os.makedirs(A.out,exist_ok=True)
w=lambda n,rows:open(f'{A.out}/{n}','w').write(''.join(json.dumps(x)+'\n' for x in rows))
w('per_unit.jsonl',per_unit); w('outputs.jsonl',outputs); w('record_check.jsonl',rec_rows)
json.dump({'first_action_switch_fraction':{l:[round(float(np.mean([u['value'] for u in per_unit if u['metric']=='first_action_switch_fraction' and u['group']==l])),4)] for l in res if any(u['group']==l and u['metric']=='first_action_switch_fraction' for u in per_unit)}},open(f'{A.out}/metrics.json','w'),indent=2)
json.dump(dict(layouts=res,decision=dec,problems=problems),open(f'{A.out}/finalize_summary.json','w'),indent=2,default=str)
full=all(r['complete_panel'] for r in res.values()) and len(res)==len(A.cells.split(',')) and not problems
if A.require_expert and (exp is None): full=False
print(json.dumps(dict(layouts=res,decision=dec,problems=problems),indent=1,default=str)); print('COMPLETE',full)
if A.done:
    if full: open(A.done,'w').write(A.runs+'\n')
    else: print('NOT WRITING',A.done); sys.exit(2)
