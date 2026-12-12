# E-0020 smoke: known-answer contrast + decision cases run through the SAME finalize.py (and scripts/score.py) that authorise the full-run action.
# Synthetic captures only (no GPU). usage (project root): python3 experiments/E-0020/code/test_finalize.py experiments/E-0020/results/smoke/synthetic
import sys,os,json,subprocess,shutil,numpy as np
OUT=sys.argv[1]; shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
HERE=os.path.dirname(os.path.abspath(__file__)); FIN=f'{HERE}/finalize.py'
import socket,struct,pickle,threading,subprocess as _sp
sys.path.insert(0,HERE); import namewin as NW
PA=[-0.8839285969734192,-0.9375,-0.9375,-0.15000000596046448,-0.29035714268684387,-0.32892856001853943,-1.0]   # production checkpoint action bounds
PB=[0.9375,0.8919642567634583,0.9375,0.17678570747375488,0.35035714507102966,0.1810714304447174,1.0]
def act(xy,g=-1.0): return [float(xy[0]),float(xy[1]),0.0,0.0,0.0,0.0,g]
def chunk(prefix_xy,post_xy,n=50,g=-1.0,post_g=None): return [act(prefix_xy,g) for _ in range(2)]+[act(post_xy,g if post_g is None else post_g) for _ in range(n-2)]
def cid(t_req): return NW.capture_id(sidecar(t_req))
def sidecar(t_req):
    return dict(rgb=np.zeros((2,2,3),np.uint8),rgb2=np.zeros((2,2,3),np.uint8),rgb_prev=np.zeros((2,2,3),np.uint8),rgb2_prev=np.zeros((2,2,3),np.uint8),state=np.zeros(8,np.float32),state_prev=np.zeros(8,np.float32),rng_cpu=np.zeros(4,np.uint8),rng_cuda=np.zeros(0,np.uint8),t_req=t_req,i=2,A='a_1',B='b_1',ee=np.zeros(2),posA=np.array([0.2,0.0]),posB=np.array([0.0,0.2]))
def rec(kind,t_req=8):
    # kind: 'switch' | 'dup' | 'below' | 'wrong_window' | 'closure'. Every chunk carries a SLOTWARD queued prefix (chunk indices 0,1: A-query prefix toward B, B-query prefix toward A) and the
    # executable commands after it; the window is selected with the production namewin.select_window at i = t_arr - t_req = 2.
    uA,uB=[0.6,0.0],[0.0,0.6]; i=2; pre=[act([0.1,0.2]),act([0.1,0.1])]
    if kind in ('switch','wrong_window','fact_closes'): cA=chunk(uB,uA); cB=chunk(uA,uB)
    elif kind=='dup': cA=chunk(uB,[0.5,0.3]); cB=chunk(uA,[0.5,0.3])
    elif kind=='below': cA=chunk(uB,[0.001,0.0]); cB=chunk(uA,[0.0,0.001])
    elif kind=='closure':   # 3 directed pre-closure actions, then closure, then large OPPOSED commands that would flip the 8-action sum if they were counted
        cA=[act(uB)]*2+[act([0.2,0.0])]*3+[act([-1.0,0.0],1.0)]*45; cB=[act(uA)]*2+[act([0.0,0.2])]*3+[act([0.0,-1.0],1.0)]*45
    if kind=='closefirst':   # both names command 0.6 planar toward their object AND closure from the first returned action; the FACTUAL action is pre-close (eligible)
        cA=[act(uB)]*2+[act(uA,1.0)]*48; cB=[act(uA)]*2+[act(uB,1.0)]*48
    ii=0 if kind=='wrong_window' else i   # wrong_window = a runner that scores the queued actions
    wa=NW.select_window(cA,ii,8,50); wb=NW.select_window(cB,ii,8,50); f=NW.select_window(cB,i,8,50)
    if kind=='closefirst': f=NW.select_window(chunk(uA,uB),i,8,50)   # factual window: pre-close
    if kind=='fact_closes': f=NW.select_window(chunk(uA,uB,post_g=1.0),i,8,50)   # the factual first executable action closes: not an eligible decision
    return dict(ang=90.0,disp_mm=50.0,t_req=t_req,t_arr=t_req+2,i=2,A='a_1',B='b_1',instr='B',swap='0',ee=[0.0,0.0],posA=[0.2,0.0],posB=[0.0,0.2],amin=PA,amax=PB,cap_id=cid(t_req),
                fact=f,replay=f,prefix=pre,executed=pre,t_plan_prev=0,t_plan=t_req,np_seeds=[7000,7001,7002,7003],qA=[wa]*4,qB=[wb]*4)
def mk(d,cell,kinds,eps=5,tasks=range(10),replay_err=0.0,lastkinds=None,midkinds=None,drop2=None,nr_bad=None,pre_bad=None,replay_dim=0,replay_x=None):
    os.makedirs(d,exist_ok=True)
    for t in tasks:
        rows=[]
        for e in range(eps):
            k=kinds(t,e); r=rec(k)
            if replay_err: r['replay']=[[x+(replay_err if j==replay_dim else 0.0) for j,x in enumerate(row)] for row in r['fact']]
            if replay_x: r['fact']=[list(row) for row in r['fact']]; r['fact'][0][0]=replay_x[0]; r['replay']=[list(row) for row in r['fact']]; r['replay'][0][0]=replay_x[1]   # same chunk, first x differs between factual and replay
            if pre_bad: r['executed']=[[x+0.2 for x in row] for row in r['prefix']]   # same queue length, DIFFERENT commands actually executed
            lk=(lastkinds or kinds)(t,e); rl=rec(lk,t_req=(8 if lastkinds is None else 24))
            if replay_err: rl['replay']=[[x+(replay_err if j==replay_dim else 0.0) for j,x in enumerate(row)] for row in rl['fact']]
            mk_=(midkinds or lastkinds or kinds)(t,e)
            nr=rec(k); nr['prefix']=[]; nr['executed']=[]; nr['t_req']=0; nr['t_arr']=2; nr['t_plan']=0
            if nr_bad and nr_bad(t,e): nr['replay']=[[x+1e-3 for x in row] for row in nr['fact']]
            ser=[dict(k=0,t_req=0,t_arr=2,ang=90.0,disp_mm=0.0,eligible=False,first=False,rec=None),dict(k=1,t_req=8,t_arr=10,ang=90.0,disp_mm=50.0,eligible=True,first=True,rec=r)]
            if lastkinds is not None:
                skip=bool(drop2 and drop2(t,e))
                ser.append(dict(k=2,t_req=16,t_arr=18,ang=90.0,disp_mm=60.0,eligible=not skip,first=False,rec=None if skip else rec(mk_,t_req=16)))
                ser.append(dict(k=3,t_req=24,t_arr=26,ang=90.0,disp_mm=70.0,eligible=True,first=False,rec=rl))
            rows.append(dict(ep=e,ok=True,xinst=dict(swap=cell[1],instr=cell[2],first_lift=None),np=r,nr=nr,nl=rl,ser=ser,npx=dict(seen=3,max_ang=90.0)))
            for pf,tq in (('expL',rl['t_req']),('exp',r['t_req'])): np.savez(f'{d}/{pf}_{cell}_t{t}_ep{e}.npz',np_seeds=np.array([7000,7001,7002,7003]),cap_id=cid(tq),t_arr=tq+2,**sidecar(tq))
        json.dump(dict(args=dict(task=t,seed=9500,init0=60),rows=rows),open(f'{d}/hmu_{cell}_t{t}.json','w'))
def expert(path,q0,q1,q80=None,q81=None,drop=None,cap=None,mut=None):
    L=lambda q,q8:dict(qualifies=q,qualifies_8act=(q if q8 is None else q8),n_tasks=10,single_prompt_hit_H=[1.0,[1,1],10],paired_switch=[1.0,[1,1],10])
    cap=cap or os.path.dirname(path); rows=[]
    for c,l in (('s0B','decorrelated_layout0'),('s1A','decorrelated_layout1')):
        for t in range(10):
            fj=f'{cap}/hmu_{c}_t{t}.json'
            if not os.path.exists(fj): continue
            for rw in json.load(open(fj))['rows']:
                for hz,k in (('first','np'),('last','nl')):
                    if rw.get(k) and not (drop and drop==(c,t,rw['ep'])): rows.append(dict(cell=c,lay=l,task=t,ep=rw['ep'],horizon=hz,t_req=rw[k]['t_req'],cap_id=rw[k].get('cap_id'),i=rw[k]['i'],seeds=rw[k]['np_seeds']))
    if mut: rows=mut(rows)
    json.dump(dict(res=dict(layouts=dict(decorrelated_layout0=L(q0,q80),decorrelated_layout1=L(q1,q81))),rows=rows),open(path,'w'))
def run(name,cap,exp=None,done=True,expl='same'):
    o=f'{OUT}/{name}'; os.makedirs(o,exist_ok=True); cmd=['python3',FIN,'--cap',cap,'--out',o,'--done',f'{o}/finalize.done','--runs','synthetic','--require_expert','1']
    if exp: cmd+=['--expert',exp]
    if exp and expl=='same': cmd+=['--expert_last',exp]
    elif expl: cmd+=['--expert_last',expl]
    p=subprocess.run(cmd,capture_output=True,text=True); open(f'{o}/finalize.out','w').write(p.stdout+p.stderr)
    s=json.load(open(f'{o}/finalize_summary.json')); return p.returncode,os.path.exists(f'{o}/finalize.done'),s
ok_all=True; lines=[]

def check(name,exp_desc,cond,got):
    global ok_all; ok_all&=bool(cond); lines.append(f'| {name} | {exp_desc} | {got} | {"PASS" if cond else "FAIL"} |')
# --- known-answer contrast: layout0 all names direct the action (switch=1), layout1 duplicates one command (switch=0): registered difference layout0-layout1 = 1.0-0.0
c=f'{OUT}/cap_contrast'; mk(c,'s0B',lambda t,e:'switch'); mk(c,'s1A',lambda t,e:'dup'); expert(f'{c}/expert.json',True,True)
rc,done,s=run('contrast',c,f'{c}/expert.json'); v0=s['layouts']['decorrelated_layout0']['switch_1act'][0]; v1=s['layouts']['decorrelated_layout1']['switch_1act'][0]
pu=[json.loads(l) for l in open(f'{OUT}/contrast/per_unit.jsonl')]
dl=np.mean([u['value'] for u in pu if u['metric']=='first_action_switch_fraction' and u['group']=='decorrelated_layout0'])-np.mean([u['value'] for u in pu if u['metric']=='first_action_switch_fraction' and u['group']=='decorrelated_layout1'])
check('contrast: layout0 opposed-directed vs layout1 duplicate','layout0=1.0, layout1=0.0, difference=+1.0 (per_unit)',v0==1.0 and v1==0.0 and abs(dl-1.0)<1e-12,f'layout0={v0}, layout1={v1}, diff={dl}')
check('contrast: decisions','layout0 above 0.50; layout1 below 0.50; finalize.done written',s['decision']['decorrelated_layout0']['action'].startswith('above') and s['decision']['decorrelated_layout1']['action'].startswith('below') and done,f"{s['decision']['decorrelated_layout0']['action']} | {s['decision']['decorrelated_layout1']['action']} | done={done}")
# --- decision cases
c2=f'{OUT}/cap_span'; mk(c2,'s0B',lambda t,e:'switch' if t%2==0 else 'dup'); mk(c2,'s1A',lambda t,e:'switch'); expert(f'{c2}/expert.json',True,True)
rc,done,s=run('span',c2,f'{c2}/expert.json'); a=s['decision']['decorrelated_layout0']['action']
check('interval spans 0.50 (5 of 10 tasks switch)','unresolved; layout1 above',a.startswith('interval spans') and s['decision']['decorrelated_layout1']['action'].startswith('above'),a)
rc,done,s=run('expert_fail',c,None) ; a=s['decision']['decorrelated_layout0']['action']
check('expert gate not run','pending; no finalize.done (require_expert)',a.startswith('pending') and not done,f'{a} | done={done}')
expert(f'{c}/expert_fail.json',True,False); rc,done,s=run('expert_fail2',c,f'{c}/expert_fail.json')
check('expert fails in layout1','layout1 action = open (horizon left open); layout0 unaffected',s['decision']['decorrelated_layout1']['action'].startswith('open: expert') and s['decision']['decorrelated_layout0']['action'].startswith('above'),s['decision']['decorrelated_layout1']['action'])
c3=f'{OUT}/cap_missing_arm'; mk(c3,'s0B',lambda t,e:'switch'); rc,done,s=run('missing_arm',c3,f'{c}/expert.json')
check('layout1 arm missing entirely','no finalize.done (rc 2); layout1 action = open (panel incomplete)',(not done) and rc==2 and s['decision']['decorrelated_layout1']['action'].startswith('open'),f'rc={rc}, done={done}, {s["decision"]["decorrelated_layout1"]["action"]}')
c4=f'{OUT}/cap_partial'; mk(c4,'s0B',lambda t,e:'switch'); mk(c4,'s1A',lambda t,e:'switch',tasks=range(7)); rc,done,s=run('partial_arm',c4,f'{c}/expert.json')
check('layout1 only 7 of 10 tasks captured','no finalize.done (rc 2)',(not done) and rc==2,f'rc={rc}, done={done}, complete_panel={s["layouts"]["decorrelated_layout1"]["complete_panel"]}')
c5=f'{OUT}/cap_replay_bad'; mk(c5,'s0B',lambda t,e:'switch',replay_err=1e-3); mk(c5,'s1A',lambda t,e:'switch'); rc,done,s=run('replay_bad',c5,f'{c}/expert.json')
check('factual replay differs by 1e-3 in layout0 (> 1e-5 tolerance)','records rejected: layout0 eligible=0, no finalize.done',(not done) and s['layouts']['decorrelated_layout0']['n_eligible_record_ok']==0 and len(s['problems'])>0,f"eligible={s['layouts']['decorrelated_layout0']['n_eligible_record_ok']}, problems={len(s['problems'])}, done={done}")
c6=f'{OUT}/cap_sub'; mk(c6,'s0B',lambda t,e:'below'); mk(c6,'s1A',lambda t,e:'below'); rc,done,s=run('subfloor',c6,f'{c}/expert.json')
check('all first actions below 2 mm floor','switch=0 (sub-floor counts as non-switch) -> below 0.50',s['layouts']['decorrelated_layout0']['switch_1act'][0]==0.0 and s['decision']['decorrelated_layout0']['action'].startswith('below'),s['decision']['decorrelated_layout0']['action'])
# --- last pre-close decision: planted control. first decision directed (switch=1), last decision duplicate (switch=0) in layout0; layout1 first == last (single decision, switch=1)
c7=f'{OUT}/cap_last'; mk(c7,'s0B',lambda t,e:'switch',lastkinds=lambda t,e:'dup'); mk(c7,'s1A',lambda t,e:'switch'); expert(f'{c7}/expert.json',True,True)
rc,done,s=run('last',c7,f'{c7}/expert.json'); L0=s['layouts']['decorrelated_layout0']; L1=s['layouts']['decorrelated_layout1']
check('last-decision contrast layout0 (first switch=1, last duplicate=0)','last=0.0, last_minus_first=-1.0, first_equals_last=0.0; layout1 last=1.0, first_equals_last=1.0',
      L0['last_switch_1act'][0]==0.0 and L0['last_minus_first'][0]==-1.0 and L0['first_equals_last'][0]==0.0 and L1['last_switch_1act'][0]==1.0 and L1['first_equals_last'][0]==1.0 and done,
      f"L0 last={L0['last_switch_1act'][0]} diff={L0['last_minus_first'][0]} same={L0['first_equals_last'][0]}; L1 last={L1['last_switch_1act'][0]} same={L1['first_equals_last'][0]}; done={done}")
tr=L0['horizon_trend_by_J']; check('horizon trend (layout0 series = 1,0,0 over captured decision indices 1,2,3)','J=3 (k=1,2,3): 50 episodes kept, 0 lost, mean by index [1,0,0]; J=2 [1,0]; layout1 single decision: no J>=2',
      tr['3']['n_lost']==0 and tr['3']['n_episodes']==50 and tr['3']['mean_switch_by_index']==[1.0,0.0,0.0] and tr['2']['mean_switch_by_index']==[1.0,0.0] and not L1['horizon_trend_by_J'],str({k:(v['n_episodes'],v['n_lost'],v['mean_switch_by_index']) for k,v in tr.items()}))
a=s['decision']['decorrelated_layout0']; check('last-horizon decision (layout0 last=0)','last_action below 0.50; layout1 above',a['last_action'].startswith('below') and s['decision']['decorrelated_layout1']['last_action'].startswith('above'),a['last_action'])
expert(f'{c7}/expert_last_fail.json',True,False); rc,done,s=run('last_expert_fail',c7,f'{c7}/expert.json',expl=f'{c7}/expert_last_fail.json')
check('last-decision expert fails in layout1','layout1 last_action open; first-horizon action unaffected',s['decision']['decorrelated_layout1']['last_action'].startswith('open: expert') and s['decision']['decorrelated_layout1']['action'].startswith('above'),s['decision']['decorrelated_layout1']['last_action'])
rc,done,s=run('last_expert_missing',c7,f'{c7}/expert.json',expl='')
check('last-decision expert gate not run','pending; no finalize.done',s['decision']['decorrelated_layout0']['last_action'].startswith('pending') and not done,f"{s['decision']['decorrelated_layout0']['last_action']} done={done}")
# a missing last record in one layout: layout1 nl absent in all episodes -> last open, no crash
c8=f'{OUT}/cap_nolast'; mk(c8,'s0B',lambda t,e:'switch'); mk(c8,'s1A',lambda t,e:'switch')
import glob as _g
for fjs in _g.glob(f'{c8}/hmu_s1A_t*.json'):
    d_=json.load(open(fjs)); [r_.update(nl=None,ser=[]) for r_ in d_['rows']]; json.dump(d_,open(fjs,'w'))
rc,done,s=run('nolast',c8,f'{c7}/expert.json')
check('layout1 last records missing entirely','layout1 last_action open: no eligible last-decision record; first horizon unaffected; layout0 fine',s['decision']['decorrelated_layout1']['last_action'].startswith('open: no eligible') and s['decision']['decorrelated_layout1']['action'].startswith('above'),s['decision']['decorrelated_layout1']['last_action'])
c9=f'{OUT}/cap_last_replay_bad'; mk(c9,'s0B',lambda t,e:'switch'); mk(c9,'s1A',lambda t,e:'switch')
for fjs in _g.glob(f'{c9}/hmu_s0B_t*.json'):
    d_=json.load(open(fjs)); 
    for r_ in d_['rows']: r_['nl']['replay']=[[x+1e-3 for x in row] for row in r_['nl']['fact']]
    json.dump(d_,open(fjs,'w'))
rc,done,s=run('last_replay_bad',c9,f'{c7}/expert.json')
check('last-decision factual replay off by 1e-3 in layout0','last records rejected (n_last_record_ok=0), problems>0, no finalize.done',s['layouts']['decorrelated_layout0']['n_last_record_ok']==0 and len(s['problems'])>0 and not done,f"n_last_ok={s['layouts']['decorrelated_layout0']['n_last_record_ok']}, problems={len(s['problems'])}, done={done}")
# --- fix-round tests (launch_1 issues 2-8)
# (7) planted slotward prefix + opposed post-prefix commands through production window selection + finalize: switch 1; the same chunks scored from the queued index (wrong_window) -> 0
c10=f'{OUT}/cap_prefix'; mk(c10,'s0B',lambda t,e:'switch'); mk(c10,'s1A',lambda t,e:'wrong_window'); expert(f'{c10}/expert.json',True,True)
rc,done,s=run('prefix',c10,f'{c10}/expert.json'); v0=s['layouts']['decorrelated_layout0']['switch_1act'][0]; v1=s['layouts']['decorrelated_layout1']['switch_1act'][0]
check('(7) slotward queued prefix + opposed post-prefix commands, production window (layout0) vs the queued actions scored (layout1)','layout0 switch 1.0 (executable window); layout1 0.0 (queued action scored: reversed); difference +1.0',v0==1.0 and v1==0.0,f'layout0={v0}, layout1={v1}')
# (5) closure cutoff on the matched windows (moving AND reset), reset 8-action result emitted
c11=f'{OUT}/cap_closure'; mk(c11,'s0B',lambda t,e:'closure'); mk(c11,'s1A',lambda t,e:'closure'); expert(f'{c11}/expert.json',True,True)
rc,done,s=run('closure',c11,f'{c11}/expert.json'); L0=s['layouts']['decorrelated_layout0']
check('(5) closure at action 3 of 8 (post-closure commands opposed): both horizons score the pre-closure actions only','switch_1act 1.0, switch_8act 1.0 (without cutoff the 8-action sum would be reversed); closure_truncated 1.0; matched reset 8-action result emitted (1.0), moving-minus-reset 0.0',
      L0['switch_1act'][0]==1.0 and L0['switch_8act'][0]==1.0 and L0['closure_truncated_moving'][0]==1.0 and L0['reset_switch_8act'][0]==1.0 and L0['moving_minus_reset_8act'][0]==0.0 and done,
      f"1act={L0['switch_1act'][0]} 8act={L0['switch_8act'][0]} trunc={L0['closure_truncated_moving'][0]} reset8={L0['reset_switch_8act'][0]} diff8={L0['moving_minus_reset_8act'][0]} done={done}")
# (5) 8-action fallback gated per layout: expert 1-action qualifies, 8-action does not in layout1
expert(f'{c}/expert_q8.json',True,True,True,False); rc,done,s=run('q8',c,f'{c}/expert_q8.json'); d_=s['decision']
check('(5) eight-action horizon not qualified in layout1 only','layout1 action_8act = open (not qualified), layout0 action_8act reported; 1-action actions unaffected',
      d_['decorrelated_layout1']['action_8act'].startswith('open: expert') and d_['decorrelated_layout0']['action_8act'].startswith('above') and d_['decorrelated_layout1']['action'].startswith('below'),f"{d_['decorrelated_layout0']['action_8act']} | {d_['decorrelated_layout1']['action_8act']} | {d_['decorrelated_layout1']['action']}")
# expert run on different decisions than the learner (a missing state) -> not counted
expert(f'{c}/expert_missing_state.json',True,True,drop=('s1A',3,2)); rc,done,s=run('expert_states',c,f'{c}/expert_missing_state.json')
check('(4) expert states differ from the learner\'s restored decisions (one s1A state missing)','layout1 gate not counted: action pending, problem recorded, no finalize.done; layout0 unaffected',
      s['decision']['decorrelated_layout1']['action'].startswith('pending') and s['decision']['decorrelated_layout0']['action'].startswith('above') and not done,f"{s['decision']['decorrelated_layout1']['action']} done={done}")
# (3) replay check on all seven components: a gripper-channel replay error of 1e-3 (dim 6) and a prefix whose executed commands differ from the queue
c12=f'{OUT}/cap_replay_grip'; mk(c12,'s0B',lambda t,e:'switch',replay_err=1e-3,replay_dim=6); mk(c12,'s1A',lambda t,e:'switch'); rc,done,s=run('replay_grip',c12,f'{c}/expert.json')
check('(3) replay differs only in the gripper component (dim 6) by 1e-3 in layout0','records rejected (eligible 0), no finalize.done',(not done) and s['layouts']['decorrelated_layout0']['n_eligible_record_ok']==0,f"eligible={s['layouts']['decorrelated_layout0']['n_eligible_record_ok']} done={done}")
c13=f'{OUT}/cap_prefix_bad'; mk(c13,'s0B',lambda t,e:'switch',pre_bad=True); mk(c13,'s1A',lambda t,e:'switch'); rc,done,s=run('prefix_bad',c13,f'{c}/expert.json')
check('(3) queued prefix has the right length but differs from the actually executed commands (layout0)','records rejected (eligible 0), no finalize.done',(not done) and s['layouts']['decorrelated_layout0']['n_eligible_record_ok']==0,f"eligible={s['layouts']['decorrelated_layout0']['n_eligible_record_ok']} done={done}")
c14=f'{OUT}/cap_reset_bad'; mk(c14,'s0B',lambda t,e:'switch',nr_bad=lambda t,e:(t==2 and e==1)); mk(c14,'s1A',lambda t,e:'switch'); rc,done,s=run('reset_bad',c14,f'{c}/expert.json')
pu14=[json.loads(l) for l in open(f'{OUT}/reset_bad/per_unit.jsonl')]; L0=s['layouts']['decorrelated_layout0']; L1=s['layouts']['decorrelated_layout1']
check('(3) one reset replay invalid in layout0 (task 2, ep 1)','layout0 moving-minus-reset left open (None, no reset rows in per_unit), first-action interval still reported; layout1 paired interval reported',
      L0['moving_minus_reset_1act'] is None and L0['paired_comparison_open'] and L0['switch_1act'][0]==1.0 and not any(u['metric']=='moving_minus_reset_switch' and u['group']=='decorrelated_layout0' for u in pu14) and L1['moving_minus_reset_1act'] is not None,
      f"L0 diff={L0['moving_minus_reset_1act']} open={L0['paired_comparison_open']} pairs_failed={L0['reset_pairs_failed']}; L1 diff={L1['moving_minus_reset_1act']}")
# (8) panel key set: a duplicate of task 8 replaces task 9 (50 rows per layout, but the key set is wrong)
c15=f'{OUT}/cap_dup'; mk(c15,'s0B',lambda t,e:'switch'); mk(c15,'s1A',lambda t,e:'switch'); shutil.copy(f'{c15}/hmu_s0B_t8.json',f'{c15}/hmu_s0B_t9.json'); rc,done,s=run('dup_panel',c15,f'{c}/expert.json')
check('(8) layout0 task 9 replaced by a copy of task 8 (50 episode rows, wrong key set)','complete_panel False, duplicates reported, no finalize.done',(not done) and not s['layouts']['decorrelated_layout0']['complete_panel'] and len(s['layouts']['decorrelated_layout0']['panel']['duplicates'])==5,f"complete={s['layouts']['decorrelated_layout0']['complete_panel']} dup={len(s['layouts']['decorrelated_layout0']['panel']['duplicates'])} missing={len(s['layouts']['decorrelated_layout0']['panel']['missing'])} done={done}")
c16=f'{OUT}/cap_seed'; mk(c16,'s0B',lambda t,e:'switch'); mk(c16,'s1A',lambda t,e:'switch')
for fjs in _g.glob(f'{c16}/hmu_s1A_t0.json'): d_=json.load(open(fjs)); d_['args']['init0']=61; json.dump(d_,open(fjs,'w'))
rc,done,s=run('wrong_reset',c16,f'{c}/expert.json')
D1=s['decision']['decorrelated_layout1']; D0=s['decision']['decorrelated_layout0']
check('(1) wrong-reset panel: every layout1 horizon verdict is open; layout0 verdict unaffected','layout1 action / action_8act / last_action / last_action_8act all start with "open: panel", estimate still reported; layout0 action above 0.50',
      all(D1[k].startswith('open: panel') for k in ('action','action_8act','last_action','last_action_8act')) and D1['interval'] is not None and D0['action'].startswith('above'),f"{D1['action']} | {D0['action']}")
check('(8) layout1 task 0 captured at resets 61-65 instead of 60-64','key set invalid (reset 60 missing, reset 65 extra: 1 missing, 1 extra), no finalize.done',(not done) and len(s['layouts']['decorrelated_layout1']['panel']['missing'])==1 and len(s['layouts']['decorrelated_layout1']['panel']['extra'])==1,f"missing={len(s['layouts']['decorrelated_layout1']['panel']['missing'])} extra={len(s['layouts']['decorrelated_layout1']['panel']['extra'])} done={done}")
# (6) horizon trend keyed by decision index: tasks 0,1 have no eligible record at k=2 (but do at k=1 and 3)
c17=f'{OUT}/cap_trend'; mk(c17,'s0B',lambda t,e:'switch',lastkinds=lambda t,e:'dup',drop2=lambda t,e:t<2); mk(c17,'s1A',lambda t,e:'switch'); expert(f'{c17}/expert.json',True,True)
rc,done,s=run('trend',c17,f'{c17}/expert.json'); tr=s['layouts']['decorrelated_layout0']['horizon_trend_by_J']
check('(6) episodes eligible at k=1 and k=3 but not k=2 (10 of 50)','J=3 (k=1,2,3): 40 kept, 10 lost, mean by index [1,0,0] (k=3 never enters as second observation); J=2 (k=1,2): 40 kept, 10 lost',
      tr['3']['n_episodes']==40 and tr['3']['n_lost']==10 and tr['3']['mean_switch_by_index']==[1.0,0.0,0.0] and tr['2']['n_episodes']==40 and tr['2']['n_lost']==10 and tr['2']['indices']==[1,2],
      str({k:(v['indices'],v['n_episodes'],v['n_lost'],v.get('mean_switch_by_index')) for k,v in tr.items()}))
# (4) ExpertP gate against a fake pi0.5 server: shared noise across the two names, scoring from the recorded executable index, same 8-action window as the learner
def fake_server(port,log):
    srv=socket.socket(); srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); srv.bind(('127.0.0.1',port)); srv.listen(4)
    def rd(c,n):
        b=bytearray()
        while len(b)<n:
            d=c.recv(n-len(b))
            if not d: return None
            b+=d
        return bytes(b)
    def loop():
        c,_=srv.accept()
        while True:
            h=rd(c,4)
            if h is None: break
            m=pickle.loads(rd(c,struct.unpack('!I',h)[0])); isA=' the a and ' in m['task']; log.append((m['task'],m['seed']))
            nz=0.01*np.random.default_rng(m['seed']).standard_normal(2)   # sampled noise: a function of the seed only, identical for the two names of one draw
            ch=np.array(chunk([0.0,0.6],[0.6,0.0]) if isA else chunk([0.6,0.0],[0.0,0.6]),float); ch[:,:2]+=nz   # slotward prefix at chunk indices 0,1, directed commands after it
            b=pickle.dumps(dict(chunk=ch)); c.sendall(struct.pack('!I',len(b))+b)
    th=threading.Thread(target=loop,daemon=True); th.start(); return srv,th
c18=f'{OUT}/cap_expert'; mk(c18,'s0B',lambda t,e:'switch',tasks=range(8),eps=1); mk(c18,'s1A',lambda t,e:'switch',tasks=range(8),eps=1)
for cell_ in ('s0B','s1A'):
    for t_ in range(8): np.savez(f'{c18}/exp_{cell_}_t{t_}_ep0.npz',np_seeds=np.array([7000,7001,7002,7003]),cap_id=cid(8),t_arr=10,**sidecar(8))
log=[]; srv,th=fake_server(10377,log); p=_sp.run(['python3',f'{HERE}/expert_gate.py',c18,c18,'10377','exp'],capture_output=True,text=True); srv.close(); open(f'{c18}/expert_gate.out','w').write(p.stdout+p.stderr)
g=json.load(open(f'{c18}/expert_gate.json'))['res']['layouts']['decorrelated_layout0']; pairs=[(log[j],log[j+1]) for j in range(0,len(log),2)]
shared=all(a[1]==b[1] and ' the a and ' in a[0] and ' the b and ' in b[0] for a,b in pairs) and len(log)==2*4*16
check('(4) ExpertP gate through a fake pi0.5 server (slotward prefix at chunk indices 0,1; directed commands from index 2)','4 shared-noise draws per state, A and B queried with the same seed; scored from recorded index 2: single-prompt hit 1.0, switch 1.0, qualifies (8 tasks), 8-action qualifies; chunk index 0 would give 0',
      p.returncode==0 and shared and g['single_prompt_hit_H'][0]==1.0 and g['paired_switch'][0]==1.0 and g['qualifies'] and g['qualifies_8act'] and g['i_values']==[2],f"rc={p.returncode} shared_noise={shared} calls={len(log)} H={g['single_prompt_hit_H']} sw={g['paired_switch']} q={g['qualifies']} q8={g['qualifies_8act']} i={g['i_values']}")

# --- fix round 4 (launch_2 issues 1-5)
# (3) closure on the FIRST returned action: both names command 0.6 planar toward their object and closure; the first action is scored directly (switch 1), the chunk sum cut at closure is empty (switch 0)
c19=f'{OUT}/cap_closefirst'; mk(c19,'s0B',lambda t,e:'closefirst'); mk(c19,'s1A',lambda t,e:'closefirst'); expert(f'{c19}/expert.json',True,True)
rc,done,s=run('closefirst',c19,f'{c19}/expert.json'); L0=s['layouts']['decorrelated_layout0']
check('(3) closure on the first returned action, 0.6 planar toward each named object (30 mm)','disp1 scores it directly: switch_1act 1.0; chunk sum cut at closure is empty: switch_8act 0.0; closure_truncated 1.0; no problems',
      L0['switch_1act'][0]==1.0 and L0['switch_8act'][0]==0.0 and L0['closure_truncated_moving'][0]==1.0 and not s['problems'],f"1act={L0['switch_1act'][0]} 8act={L0['switch_8act'][0]} trunc={L0['closure_truncated_moving'][0]} problems={len(s['problems'])}")
c20=f'{OUT}/cap_factclose'; mk(c20,'s0B',lambda t,e:'fact_closes'); mk(c20,'s1A',lambda t,e:'switch'); rc,done,s=run('factclose',c20,f'{c19}/expert.json')
check('(3) factual first executable action closes the gripper (pre-close eligibility from the factual trajectory)','layout0 records rejected (eligible 0), no finalize.done',(not done) and s['layouts']['decorrelated_layout0']['n_eligible_record_ok']==0 and len(s['problems'])>0,f"eligible={s['layouts']['decorrelated_layout0']['n_eligible_record_ok']} done={done}")
# (4) replay comparison in the controller-input space: production x bound 0.9375; factual 0.95 vs replay 0.99 are different controller commands (both clip to 1.0 only in the training-bound space)
c21=f'{OUT}/cap_ctrlspace'; mk(c21,'s0B',lambda t,e:'switch',replay_x=(0.95,0.99)); mk(c21,'s1A',lambda t,e:'switch',replay_x=(1.2,1.5)); rc,done,s=run('ctrlspace',c21,f'{c}/expert.json')
check('(4) replay pair above the training bound 0.9375 but inside the controller range (0.95 vs 0.99) in layout0; a pair above the controller clip (1.2 vs 1.5, both execute as 1.0) in layout1','layout0 records rejected (eligible 0, 4e-2 difference); layout1 accepted (all 50 eligible)',
      s['layouts']['decorrelated_layout0']['n_eligible_record_ok']==0 and s['layouts']['decorrelated_layout1']['n_eligible_record_ok']==50 and not done,f"L0 eligible={s['layouts']['decorrelated_layout0']['n_eligible_record_ok']} L1 eligible={s['layouts']['decorrelated_layout1']['n_eligible_record_ok']}")
# (2) expert rows tied to the learner decisions
c22=f'{OUT}/cap_expmatch'; mk(c22,'s0B',lambda t,e:'switch',lastkinds=lambda t,e:'dup'); mk(c22,'s1A',lambda t,e:'switch'); expert(f'{c22}/expert.json',True,True)
rc,done,s=run('expmatch_ok',c22,f'{c22}/expert.json'); okd=s['decision']['decorrelated_layout0']
check('(2) matched expert rows (both horizons)','layout0 action above 0.50 and last_action below 0.50 (gates qualify); finalize.done',okd['action'].startswith('above') and okd['last_action'].startswith('below') and done,f"{okd['action']} | {okd['last_action']} done={done}")
expert(f'{c22}/expert_firstasl.json',True,True,cap=c22,mut=lambda rows:[dict(x,t_req=8,cap_id=cid(8)) if x['horizon']=='last' else x for x in rows])
rc,done,s=run('exp_first_as_last',c22,f'{c22}/expert.json',expl=f'{c22}/expert_firstasl.json'); d0=s['decision']['decorrelated_layout0']
check('(2) first-decision expert gate (request time 8, its capture id) supplied as the last-horizon gate in layout0 (last decision at request time 24)','layout0 last_action pending (gate not counted), problem recorded, no finalize.done; first-horizon action unaffected; layout1 (first == last) unaffected',
      d0['last_action'].startswith('pending') and d0['action'].startswith('above') and s['decision']['decorrelated_layout1']['last_action'].startswith('above') and not done,f"{d0['last_action']} | {d0['action']} done={done}")
expert(f'{c22}/expert_dup.json',True,True,cap=c22,mut=lambda rows:rows+[dict(rows[0],hA=0)])
rc,done,s=run('exp_dup',c22,f'{c22}/expert_dup.json',expl=f'{c22}/expert.json'); d0=s['decision']['decorrelated_layout0']
check('(2) duplicate expert row for one layout0 first decision (rows 51 vs 50 decisions)','layout0 gate rejected: action pending, problem names the duplicate, no finalize.done',d0['action'].startswith('pending') and any('duplicates' in x and "'first'" in x for x in s['problems']) and not done,f"{d0['action']} done={done}")
expert(f'{c22}/expert_seed.json',True,True,cap=c22,mut=lambda rows:[dict(x,seeds=[1,2,3,4]) if (x['cell']=='s1A' and x['horizon']=='first') else x for x in rows])
rc,done,s=run('exp_seed',c22,f'{c22}/expert_seed.json',expl=f'{c22}/expert.json'); d1=s['decision']['decorrelated_layout1']
check('(2) expert rows recorded with other noise seeds than the learner draws (layout1 first horizon)','layout1 action pending; layout0 above',d1['action'].startswith('pending') and s['decision']['decorrelated_layout0']['action'].startswith('above'),f"{d1['action']}")
expert(f'{c22}/expert_idx.json',True,True,cap=c22,mut=lambda rows:[dict(x,i=0) if (x['cell']=='s1A' and x['horizon']=='first') else x for x in rows])
rc,done,s=run('exp_idx',c22,f'{c22}/expert_idx.json',expl=f'{c22}/expert.json'); d1=s['decision']['decorrelated_layout1']
check('(2) expert rows scored at executable index 0 instead of the recorded 2 (layout1 first horizon)','layout1 action pending',d1['action'].startswith('pending'),f"{d1['action']}")
# a sidecar whose restored inputs differ from the record (capture id mismatch) rejects the record
c23=f'{OUT}/cap_sidecar'; mk(c23,'s0B',lambda t,e:'switch'); mk(c23,'s1A',lambda t,e:'switch')
for e_ in range(5): z_=dict(np.load(f'{c23}/exp_s0B_t0_ep{e_}.npz',allow_pickle=True)); z_['rgb']=np.ones((2,2,3),np.uint8); np.savez(f'{c23}/exp_s0B_t0_ep{e_}.npz',**z_)
rc,done,s=run('sidecar_bad',c23,f'{c22}/expert.json'); L0=s['layouts']['decorrelated_layout0']
check('(2) sidecar of task 0 (layout0) holds other restored inputs than its record (capture id recomputed)','task 0 records rejected (45 of 50 eligible), no finalize.done',L0['n_eligible_record_ok']==45 and not done,f"eligible={L0['n_eligible_record_ok']} done={done}")
# swap only posA/posB in the sidecar (capture id kept): the learner record and the expert bearings would disagree -> record rejected, gate stays open
c25=f'{OUT}/cap_posswap'; mk(c25,'s0B',lambda t,e:'switch'); mk(c25,'s1A',lambda t,e:'switch')
for e_ in range(5): z_=dict(np.load(f'{c25}/exp_s0B_t0_ep{e_}.npz',allow_pickle=True)); z_['posA'],z_['posB']=z_['posB'],z_['posA']; np.savez(f'{c25}/exp_s0B_t0_ep{e_}.npz',**z_)
rc,done,s=run('posswap',c25,f'{c22}/expert.json'); L0=s['layouts']['decorrelated_layout0']; a0=s['decision']['decorrelated_layout0']['action']
check('(2) sidecar of task 0 (layout0) with only posA/posB swapped (capture id and arrays otherwise unchanged)','task 0 records rejected (45 of 50 eligible), layout0 action pending (gate open), no finalize.done',L0['n_eligible_record_ok']==45 and a0.startswith('pending') and not done,f"eligible={L0['n_eligible_record_ok']} action={a0} done={done}")
# (5) trend loss denominator: one captured episode with NO eligible decision (empty index map)
c24=f'{OUT}/cap_trend_empty'; mk(c24,'s0B',lambda t,e:'switch',lastkinds=lambda t,e:'dup'); mk(c24,'s1A',lambda t,e:'switch')
fj=f'{c24}/hmu_s0B_t9.json'; d_=json.load(open(fj)); r_=d_['rows'][4]; r_.update(np=None,nl=None,npx=dict(seen=0,max_ang=0.0),ser=[dict(k=0,t_req=0,t_arr=2,ang=0.0,disp_mm=0.0,eligible=False,first=False,rec=None)]); json.dump(d_,open(fj,'w'))
rc,done,s=run('trend_empty',c24,f'{c22}/expert.json'); tr=s['layouts']['decorrelated_layout0']['horizon_trend_by_J']
check('(5) 50 captured episodes, one entirely ineligible (no index map), 49 complete series','J=2 and J=3: 49 kept, 1 lost (denominator = 50 captured episodes)',tr['3']['n_episodes']==49 and tr['3']['n_lost']==1 and tr['2']['n_episodes']==49 and tr['2']['n_lost']==1,str({k:(v['n_episodes'],v['n_lost']) for k,v in tr.items()}))
# --- score.py on the contrast per_unit
p=subprocess.run(['python3','scripts/score.py','experiments/E-0020','--results',os.path.relpath(f'{OUT}/contrast','experiments/E-0020')],capture_output=True,text=True); open(f'{OUT}/contrast/score.out','w').write(p.stdout+p.stderr)
print('| case | expected | actual | result |\n|---|---|---|---|'); print('\n'.join(lines)); print('ALL PASS:',ok_all); sys.exit(0 if ok_all else 1)
