# E-0020 finalize: capture jsons (+ optional expert_gate.json) -> record checks, per_unit.jsonl, metrics.json, outputs.jsonl, decision.json.
# usage: python3 finalize.py --cap DIR --out DIR [--expert expert_gate.json] [--tasks 10 --eps 5] [--done results/finalize.done --runs id,id]
# Unit = task (task-weighted fraction): value = mean over that task's eligible episodes of the switch (mean of 4 noise draws).
import sys,os,json,glob,argparse,collections,numpy as np
ap=argparse.ArgumentParser(); ap.add_argument('--cap',required=True); ap.add_argument('--out',required=True); ap.add_argument('--expert',default='')
ap.add_argument('--tasks',type=int,default=10); ap.add_argument('--eps',type=int,default=5); ap.add_argument('--cells',default='s0B,s1A'); ap.add_argument('--done',default=''); ap.add_argument('--runs',default='')
ap.add_argument('--reset0',type=int,default=60); ap.add_argument('--seed',type=int,default=9500); ap.add_argument('--k0',type=int,default=1); ap.add_argument('--require_expert',type=int,default=0); ap.add_argument('--expert_last',default='')
A=ap.parse_args()
HERE=os.path.dirname(os.path.abspath(__file__)); sys.argv=[sys.argv[0],A.cap,A.out]
sys.path.insert(0,HERE); import namewin as NW, score_nameprobe as S   # reuse the registered scoring functions (hit, disp1, disp8, cos, score_rec, ci)
LAY={'s0B':'decorrelated_layout0','s1A':'decorrelated_layout1'}; TOL=1e-5; D=2
eps=S.load(); raw={}
for f in sorted(glob.glob(f'{A.cap}/hmu_*.json')): raw[os.path.basename(f)]=json.load(open(f))
problems=[]; rec_rows=[]; per_unit=[]; outputs=[]; series_rows=[]
def check_rec(e,kind):
    r=e[kind] if isinstance(kind,str) else kind[1]
    if isinstance(kind,tuple): kind=kind[0]
    if not r: return None
    d=None
    if 'replay' in r and np.shape(r['replay'])==np.shape(r['fact']) and np.ndim(r['fact'])==2 and np.shape(r['fact'])[1]>=7:
        d=float(np.abs(NW.controller_input(r['replay'])-NW.controller_input(r['fact'])).max())   # all 7 components of every action, in the runner's clipped controller-input space ([-1,1])
    ok_idx=(r['i']==r['t_arr']-r['t_req']==D)
    ok_pc=True
    if kind in ('np','nl','ser'): ok_pc=bool(np.ndim(r['fact'])==2 and len(r['fact'])>0 and not NW.first_action_closes(r['fact'][0]))   # eligible = the FACTUAL first executable action is pre-close
    pre_err=None; ok_pre=True
    if kind in ('np','nl','ser'):   # the queued prefix must equal what env.step actually received at those steps
        pf=np.asarray(r.get('prefix',[]),float); ex=np.asarray(r.get('executed',[]),float)
        ok_pre=bool(len(pf)==D and len(ex)==D and pf.shape==ex.shape and pf.ndim==2 and pf.shape[1]>=7)
        if ok_pre: pre_err=float(np.abs(pf[:,:7]-ex[:,:7]).max()); ok_pre=bool(pre_err<=TOL)
    side=f"{A.cap}/{'expL' if kind=='nl' else 'exp'}_{e['cell']}_t{e['task']}_ep{e['ep']}.npz"; side_ok=None
    if kind in ('np','nl'):
        side_ok=os.path.exists(side)
        if side_ok:
            z=np.load(side,allow_pickle=True); side_ok=all(k in z.files for k in ('rgb','rgb2','rgb_prev','rgb2_prev','state','state_prev','A','B','ee','posA','posB','rng_cpu','rng_cuda','i','np_seeds','t_req','cap_id'))
            if side_ok:   # the sidecar must hold exactly this record's restored inputs: its capture id is recomputed from the arrays and must equal the record's
                zz={k:z[k] for k in ('rgb','rgb2','rgb_prev','rgb2_prev','state','state_prev','rng_cpu','rng_cuda','t_req','i','A','B','ee','posA','posB')}
                side_ok=bool(NW.capture_id(zz)==str(z['cap_id'])==r.get('cap_id') and int(z['t_req'])==r['t_req'] and int(z['i'])==r['i'] and [int(x) for x in z['np_seeds']]==list(r['np_seeds'])
                              and str(z['A'])==str(r['A']) and str(z['B'])==str(r['B']) and all(np.shape(z[k])==(2,) and np.allclose(np.asarray(z[k],float),np.asarray(r[k],float),rtol=0,atol=1e-9) for k in ('ee','posA','posB')))
    ok=bool(d is not None and d<=TOL and ok_idx and ok_pre and ok_pc and (side_ok in (None,True)))
    return dict(cell=e['cell'],task=e['task'],ep=e['ep'],kind=kind,k=(None if not isinstance(r,dict) else r.get('t_req')),replay_maxabs_norm_7comp=d,tol=TOL,index_ok=bool(ok_idx),pre_close_ok=bool(ok_pc),prefix_ok=bool(ok_pre),prefix_vs_executed_maxabs=pre_err,sidecar_ok=side_ok,record_ok=ok)
res={}
# ---- panel validation: the exact (layout, task, reset, seed) key set of the registered panel; duplicates / missing / extra keys reject the panel
def panel_check(es,cell):
    exp_keys={(cell,t,A.reset0+k,A.seed) for t in range(A.tasks) for k in range(A.eps)}
    got=collections.Counter((e['cell'],e['task'],e['reset'],e['seed']) for e in es)
    dup=sorted(k for k,c in got.items() if c>1); miss=sorted(exp_keys-set(got)); extra=sorted(set(got)-exp_keys)
    return dict(ok=bool(not dup and not miss and not extra),duplicates=dup,missing=miss,extra=extra)
for cell,lay in LAY.items():
    if cell not in A.cells.split(','): continue
    es=[e for e in eps if e['cell']==cell]; tasks=collections.defaultdict(list)
    pc=panel_check(es,cell)
    if not pc['ok']: problems.append(f"{lay}: panel key set invalid: duplicates {pc['duplicates'][:5]} missing {len(pc['missing'])} extra {len(pc['extra'])}")
    pairs_failed=[]
    for e in es:
        cm=[check_rec(e,'np'),check_rec(e,'nr')]; rec_rows+= [c for c in cm if c]
        e['nr_ok']=bool(cm[1] and cm[1]['record_ok'])
        e['nl_ok']=False; e['ser_ok']=[]
        if e['nl']:
            cl=check_rec(e,'nl'); rec_rows.append(cl); e['nl_ok']=cl['record_ok']
            if not cl['record_ok']: problems.append(f"{lay} task {e['task']} ep {e['ep']}: LAST-decision record check failed {cl}")
        for d_ in (e['ser'] or []):
            d_['ok']=False
            if d_['rec']:
                cs=check_rec(e,('ser',d_['rec'])); cs['k']=d_['k']; rec_rows.append(cs); d_['ok']=bool(cs['record_ok'])
                if not d_['ok']: problems.append(f"{lay} task {e['task']} ep {e['ep']} decision {d_['k']}: series record check failed {cs}")
        if e['np']:
            c=cm[0]
            if not c['record_ok']: problems.append(f"{lay} task {e['task']} ep {e['ep']}: record check failed {c}"); continue
            if not e['nr_ok']: pairs_failed.append((e['task'],e['ep']))   # reset replay missing / invalid: this reset pair is not usable
            sc=S.score_rec(e['np']); sr=S.score_rec(e['nr']) if e['nr_ok'] else None
            tasks[e['task']].append((e,sc,sr))
            outputs.append(dict(layout=lay,task=e['task'],ep=e['ep'],reset=e['reset'],t_req=e['np']['t_req'],t_arr=e['np']['t_arr'],i=e['np']['i'],bearing_deg=e['np']['ang'],disp_mm=e['np']['disp_mm'],
                nameA=e['np']['A'],nameB=e['np']['B'],factual_instr=e['np']['instr'],first_action_qA=[q[0] for q in e['np']['qA']],first_action_qB=[q[0] for q in e['np']['qB']],
                n_tokens=None,hitA=sc['hitA'],hitB=sc['hitB'],switch=sc['switch'],switch_per_draw=sc['sw_seeds'],margin_A=sc['marginA'],margin_B=sc['marginB'],commanded_mm=sc['dmm'],
                switch8=sc['switch8'],n_exec_8=sc['n_exec_8'],closure_truncated=sc['closure_truncated'],
                reset_switch=(sr['switch'] if sr else None),reset_switch8=(sr['switch8'] if sr else None),reset_n_exec_8=(sr['n_exec_8'] if sr else None),reset_closure_truncated=(sr['closure_truncated'] if sr else None),reset_record_ok=e['nr_ok'],
                first_lift=e['first_lift'],ok=e['ok'],
                last_t_req=(e['nl']['t_req'] if e['nl_ok'] else None),first_equals_last=(bool(e['nl']['t_req']==e['np']['t_req']) if e['nl_ok'] else None),
                last_first_action_qA=([q[0] for q in e['nl']['qA']] if e['nl_ok'] else None),last_first_action_qB=([q[0] for q in e['nl']['qB']] if e['nl_ok'] else None),
                last_switch=(S.score_rec(e['nl'])['switch'] if e['nl_ok'] else None),last_switch8=(S.score_rec(e['nl'])['switch8'] if e['nl_ok'] else None),last_margin_A=(S.score_rec(e['nl'])['marginA'] if e['nl_ok'] else None),last_margin_B=(S.score_rec(e['nl'])['marginB'] if e['nl_ok'] else None),last_commanded_mm=(S.score_rec(e['nl'])['dmm'] if e['nl_ok'] else None),n_decisions_eligible=sum(1 for d in (e['ser'] or []) if d['eligible'])))
    pairs_open=bool(pairs_failed)   # a failed reset replay leaves the moving-minus-reset comparison open for the layout
    for t in range(A.tasks):
        L=tasks.get(t,[])
        if not L: continue
        def row(metric,vals): per_unit.append(dict(metric=metric,group=lay,unit=f't{t}',value=float(np.mean(vals)),by=dict(task=t,layout=lay,n_eps=len(L))))
        row('first_action_switch_fraction',[x[1]['switch'] for x in L]); row('first_action_switch_fraction_8act',[x[1]['switch8'] for x in L])
        row('first_action_hit_name_to_object',[0.5*(x[1]['hitA']+x[1]['hitB']) for x in L])
        row('commanded_mm_one_action',[x[1]['dmm'] for x in L]); row('closure_truncated_fraction',[x[1]['closure_truncated'] for x in L]); row('n_exec_actions_of_8',[x[1]['n_exec_8'] for x in L])
        LL=[x for x in L if x[0]['nl'] and x[0]['nl_ok']]
        if LL:
            lsc={id(x):S.score_rec(x[0]['nl']) for x in LL}
            row_l=lambda metric,vals: per_unit.append(dict(metric=metric,group=lay,unit=f't{t}',value=float(np.mean(vals)),by=dict(task=t,layout=lay,n_eps=len(LL))))
            row_l('last_first_action_switch_fraction',[lsc[id(x)]['switch'] for x in LL]); row_l('last_first_action_switch_fraction_8act',[lsc[id(x)]['switch8'] for x in LL]); row_l('last_minus_first_switch',[lsc[id(x)]['switch']-x[1]['switch'] for x in LL])
            row_l('first_equals_last_fraction',[float(x[0]['nl']['t_req']==x[0]['np']['t_req']) for x in LL])
            prl=[x for x in LL if x[2]]
            if prl and not pairs_open: row_l('last_minus_reset_switch',[lsc[id(x)]['switch']-x[2]['switch'] for x in prl])
        pr=[x for x in L if x[2]]
        if pr and not pairs_open:
            row('reset_first_action_switch_fraction',[x[2]['switch'] for x in pr]); row('moving_minus_reset_switch',[x[1]['switch']-x[2]['switch'] for x in pr])
            row('reset_first_action_switch_fraction_8act',[x[2]['switch8'] for x in pr]); row('moving_minus_reset_switch_8act',[x[1]['switch8']-x[2]['switch8'] for x in pr]); row('reset_closure_truncated_fraction',[x[2]['closure_truncated'] for x in pr])
    bt={t:[x[1]['switch'] for x in L] for t,L in tasks.items()}; bt8={t:[x[1]['switch8'] for x in L] for t,L in tasks.items()}
    nes=len(es); nel=sum(len(L) for L in tasks.values())
    res[lay]=dict(cell=cell,n_episodes=nes,n_eligible_record_ok=nel,n_tasks=len(tasks),panel=pc,
        excl_no_moving_replan=sum(1 for e in es if (e['npx'] or {}).get('seen',0)==0),
        excl_moving_but_bearing_lt15=sum(1 for e in es if (e['npx'] or {}).get('seen',0)>0 and not e['np']),
        excl_record_failed=sum(1 for e in es if e['np'])-nel,
        switch_1act=S.ci(bt),switch_8act=S.ci(bt8),tasks_with_eligible=sorted(tasks),
        closure_truncated_moving=S.ci({t:[x[1]['closure_truncated'] for x in L] for t,L in tasks.items()}),
        episodes_per_task={t:len([e for e in es if e['task']==t]) for t in range(A.tasks)})
    # matched reset decisions (same episodes, same one-action / eight-action metrics, same closure cutoff); open when any reset replay failed
    rt1={t:[x[2]['switch'] for x in L if x[2]] for t,L in tasks.items()}; rt8={t:[x[2]['switch8'] for x in L if x[2]] for t,L in tasks.items()}
    d1={t:[x[1]['switch']-x[2]['switch'] for x in L if x[2]] for t,L in tasks.items()}; d8={t:[x[1]['switch8']-x[2]['switch8'] for x in L if x[2]] for t,L in tasks.items()}
    rcl={t:[x[2]['closure_truncated'] for x in L if x[2]] for t,L in tasks.items()}
    rt1,rt8,d1,d8,rcl=[{t:v for t,v in d.items() if v} for d in (rt1,rt8,d1,d8,rcl)]
    res[lay].update(reset_pairs_failed=pairs_failed,paired_comparison_open=pairs_open,
        reset_switch_1act=(None if pairs_open else S.ci(rt1)),reset_switch_8act=(None if pairs_open else S.ci(rt8)),
        moving_minus_reset_1act=(None if pairs_open else S.ci(d1)),moving_minus_reset_8act=(None if pairs_open else S.ci(d8)),reset_closure_truncated=(None if pairs_open else S.ci(rcl)))
    lt=collections.defaultdict(list); lt8=collections.defaultdict(list); ltd=collections.defaultdict(list); lf=collections.defaultdict(list); lr=collections.defaultdict(list)
    for t,L in tasks.items():
        for x in L:
            if x[0]['nl'] and x[0]['nl_ok']:
                sc_l=S.score_rec(x[0]['nl']); sl=sc_l['switch']; lt[t].append(sl); lt8[t].append(sc_l['switch8']); ltd[t].append(sl-x[1]['switch']); lf[t].append(float(x[0]['nl']['t_req']==x[0]['np']['t_req']))
                if x[2] and not pairs_open: lr[t].append(sl-x[2]['switch'])
    res[lay].update(n_last_record_ok=sum(len(v) for v in lt.values()),last_switch_1act=S.ci(lt),last_switch_8act=S.ci(lt8),last_minus_first=S.ci(ltd),last_minus_reset=S.ci(lr),first_equals_last=S.ci(lf),
        last_horizon_tasks=sorted(lt))
    # per-decision series (horizon trend), keyed by the CAPTURED decision index k (k=0 is the reset arrival). The compared index set for J is k0..k0+J-1;
    # only episodes with a valid eligible record at EVERY requested index are kept; the others are reported as lost.
    obs_k={}
    for e in es:
        o={d['k']:S.score_rec(d['rec'])['switch'] for d in (e['ser'] or []) if d['eligible'] and d.get('ok') and d['k']>=A.k0}
        if o: obs_k[(e['task'],e['ep'])]=o
        for d in (e['ser'] or []):
            if d['rec'] and d.get('ok'): sc_=S.score_rec(d['rec']); series_rows.append(dict(layout=lay,task=e['task'],ep=e['ep'],decision=d['k'],t_req=d['t_req'],t_arr=d['t_arr'],bearing_deg=d['ang'],disp_mm=d['disp_mm'],switch=sc_['switch'],switch8=sc_['switch8'],hitA=sc_['hitA'],hitB=sc_['hitB'],commanded_mm=sc_['dmm'],margin_A=sc_['marginA'],margin_B=sc_['marginB'],closure_truncated=sc_['closure_truncated']))
    ne=len({(e['task'],e['ep']) for e in es}); tr={}; kmax=max([max(o) for o in obs_k.values()]+[A.k0])   # loss denominator ne = distinct captured panel episodes of the layout, including episodes with an empty index map
    per_k={k:dict(n_episodes=sum(1 for o in obs_k.values() if k in o),n_tasks=len({kk[0] for kk,o in obs_k.items() if k in o}),mean_switch=(round(float(np.mean([o[k] for o in obs_k.values() if k in o])),4) if any(k in o for o in obs_k.values()) else None)) for k in range(A.k0,kmax+1)}
    for J in range(2,kmax-A.k0+2):
        ks=list(range(A.k0,A.k0+J)); keep=[kk for kk,o in obs_k.items() if all(k in o for k in ks)]
        if not keep: tr[J]=dict(indices=ks,n_episodes=0,n_lost=ne,n_tasks=0); break
        bt_=collections.defaultdict(list)
        for kk in keep: bt_[kk[0]].append(np.polyfit(np.arange(J),np.array([obs_k[kk][k] for k in ks],float),1)[0])
        tr[J]=dict(indices=ks,n_episodes=len(keep),n_lost=ne-len(keep),n_tasks=len({kk[0] for kk in keep}),mean_switch_by_index=[round(float(np.mean([obs_k[kk][k] for kk in keep])),4) for k in ks],slope_per_decision=S.ci(bt_))
    res[lay]['decisions_per_episode']=collections.Counter(len(v) for v in obs_k.values()); res[lay]['per_decision_index']=per_k; res[lay]['horizon_trend_by_J']=tr
    res[lay]['complete_panel']=bool(pc['ok'] and nes==A.tasks*A.eps)
# ---- expert gates: loaded with their state lists; a gate only counts when it was run on exactly the restored decisions the learner is scored on
def load_exp(path,key):
    """One expert row per learner decision, keyed (cell, task, ep, horizon) and tied to the learner's record by request time, capture id, executable index and noise seeds.
    Duplicates and any key / value difference make the layout's gate unusable (qualifies None) before any rate is read."""
    if not path or not os.path.exists(path): return None
    j=json.load(open(path)); r=j['res']; rows=j.get('rows',[]); hz='first' if key=='np' else 'last'
    for lay,r_ in res.items():
        mine=[x for x in rows if x.get('lay')==lay and x.get('horizon')==hz]
        cnt=collections.Counter((x['cell'],x['task'],x['ep'],x.get('horizon')) for x in mine); dup=sorted(k for k,c in cnt.items() if c>1)
        got={(x['cell'],x['task'],x['ep'],x.get('horizon')):(x.get('t_req'),x.get('cap_id'),x.get('i'),tuple(x.get('seeds',[]))) for x in mine}
        want={(e['cell'],e['task'],e['ep'],hz):(e[key]['t_req'],e[key].get('cap_id'),e[key]['i'],tuple(e[key]['np_seeds'])) for e in eps if e['cell']==r_['cell'] and e[key] and (e['np_ok'] if key=='np' else e['nl_ok'])}
        rl=r['layouts'].get(lay)
        if rl is not None:
            match=bool(not dup and got==want)
            rl['states_match']=match; rl['n_states_expert']=len(got); rl['n_states_student']=len(want)
            if not match:
                rl['qualifies']=None; rl['qualifies_8act']=None
                bad=sorted(k for k in set(got)&set(want) if got[k]!=want[k])
                problems.append(f"{lay}: expert gate ({key}) was not run on exactly the learner's restored decisions (expert {len(got)} rows, learner {len(want)}; duplicates {dup[:3]}; only in expert {sorted(set(got)-set(want))[:3]}, only in learner {sorted(set(want)-set(got))[:3]}; request time / capture id / index / seeds differ {bad[:3]})")
    return r
for e in eps: e['np_ok']=bool(e['np'] and any(c['record_ok'] for c in rec_rows if (c['cell'],c['task'],c['ep'],c['kind'])==(e['cell'],e['task'],e['ep'],'np')))
exp=load_exp(A.expert,'np'); expL=load_exp(A.expert_last,'nl')
def verdict(c,q,what,panel=True):
    if not panel: return 'open: panel incomplete or invalid (wrong or missing task / reset / seed keys); estimates descriptive only'
    if c is None: return f'open: no eligible {what}record'
    if q is False: return f'open: expert gate ({what.strip() or "first decision"}) failed or not qualified'
    if q is None: return f'pending: expert gate ({what.strip() or "first decision"}) not run or not on the same restored decisions'
    if c[1][0]>0.5: return 'above 0.50: record majority steering'+(' at the last pre-close decision' if what.startswith('last') else (' (C-0025)' if not what else ''))
    if c[1][1]<0.5: return 'below 0.50: record infrequent switching'+(' at the last pre-close decision' if what.startswith('last') else '')
    return 'interval spans 0.50: unresolved'
dec={}
for lay,r in res.items():
    q=(exp['layouts'][lay]['qualifies'] if exp and lay in exp['layouts'] else None); q8=(exp['layouts'][lay].get('qualifies_8act') if exp and lay in exp['layouts'] else None)
    ql=(expL['layouts'][lay]['qualifies'] if expL and lay in expL['layouts'] else None); ql8=(expL['layouts'][lay].get('qualifies_8act') if expL and lay in expL['layouts'] else None)
    pn=bool(r['complete_panel'])
    dec[lay]=dict(panel_complete=pn,interval=r['switch_1act'],expert_qualifies=q,action=verdict(r['switch_1act'],q,'',pn),
                  interval_8act=r['switch_8act'],expert_qualifies_8act=q8,action_8act=verdict(r['switch_8act'],q8,'8-action ',pn),   # the eight-action fallback is reported only where that horizon qualifies
                  reset_interval_1act=r['reset_switch_1act'],reset_interval_8act=r['reset_switch_8act'],moving_minus_reset_1act=r['moving_minus_reset_1act'],moving_minus_reset_8act=r['moving_minus_reset_8act'],paired_comparison_open=r['paired_comparison_open'],
                  last_interval=r['last_switch_1act'],last_expert_qualifies=ql,last_action=verdict(r['last_switch_1act'],ql,'last-decision ',pn),
                  last_interval_8act=r['last_switch_8act'],last_expert_qualifies_8act=ql8,last_action_8act=verdict(r['last_switch_8act'],ql8,'last-decision 8-action ',pn))
os.makedirs(A.out,exist_ok=True)
w=lambda n,rows:open(f'{A.out}/{n}','w').write(''.join(json.dumps(x,default=str)+'\n' for x in rows))
w('per_unit.jsonl',per_unit); w('series.jsonl',series_rows); w('outputs.jsonl',outputs); w('record_check.jsonl',rec_rows)
json.dump({'first_action_switch_fraction':{l:[round(float(np.mean([u['value'] for u in per_unit if u['metric']=='first_action_switch_fraction' and u['group']==l])),4)] for l in res if any(u['group']==l and u['metric']=='first_action_switch_fraction' for u in per_unit)}},open(f'{A.out}/metrics.json','w'),indent=2)
json.dump(dict(layouts=res,decision=dec,problems=problems),open(f'{A.out}/finalize_summary.json','w'),indent=2,default=str)
full=all(r['complete_panel'] for r in res.values()) and len(res)==len(A.cells.split(',')) and not problems
if A.require_expert and (exp is None or expL is None): full=False
print(json.dumps(dict(layouts=res,decision=dec,problems=problems),indent=1,default=str)); print('COMPLETE',full)
if A.done:
    if full: open(A.done,'w').write(A.runs+'\n')
    else: print('NOT WRITING',A.done); sys.exit(2)
