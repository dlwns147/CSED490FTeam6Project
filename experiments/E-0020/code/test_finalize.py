# E-0020 smoke: known-answer contrast + decision cases run through the SAME finalize.py (and scripts/score.py) that authorise the full-run action.
# Synthetic captures only (no GPU). usage (project root): python3 experiments/E-0020/code/test_finalize.py experiments/E-0020/results/smoke/synthetic
import sys,os,json,subprocess,shutil,numpy as np
OUT=sys.argv[1]; shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
HERE=os.path.dirname(os.path.abspath(__file__)); FIN=f'{HERE}/finalize.py'
def win(a): return [list(map(float,a))+[0.0]*5+[-1.0] if len(a)==2 else list(a) for _ in range(8)]
def rec(kind,t_req=8):  # kind: 'switch' (opposed directed) | 'dup' (same command under both names) | 'below' (sub-floor)
    amin=[-1.0]*7; amax=[1.0]*7
    if kind=='switch': A,B=[0.6,0.0],[0.0,0.6]
    elif kind=='dup': A,B=[0.5,0.3],[0.5,0.3]
    else: A,B=[0.001,0.0],[0.0,0.001]
    wa=win(A); wb=win(B); f=win(B)
    return dict(ang=90.0,disp_mm=50.0,t_req=t_req,t_arr=t_req+2,i=2,A='a_1',B='b_1',instr='B',swap='0',ee=[0.0,0.0],posA=[0.2,0.0],posB=[0.0,0.2],amin=amin,amax=amax,
                fact=f,replay=f,prefix=[[0.0]*7,[0.0]*7],t_plan_prev=0,t_plan=t_req,np_seeds=[7000,7001,7002,7003],qA=[wa]*4,qB=[wb]*4)
def mk(d,cell,kinds,eps=5,tasks=range(10),replay_err=0.0,lastkinds=None):
    os.makedirs(d,exist_ok=True)
    for t in tasks:
        rows=[]
        for e in range(eps):
            k=kinds(t,e); r=rec(k)
            if replay_err: r['replay']=[[x+replay_err for x in row] for row in r['fact']]
            lk=(lastkinds or kinds)(t,e); rl=rec(lk,t_req=(8 if lastkinds is None else 24))
            if replay_err: rl['replay']=[[x+replay_err for x in row] for row in rl['fact']]
            # series: ordinals 0..2 eligible; the last (ordinal 2) is nl. If lastkinds is None the series is a single decision (first == last).
            ser=[dict(k=0,t_req=0,t_arr=2,ang=90.0,disp_mm=0.0,eligible=False,first=False,rec=None),dict(k=1,t_req=8,t_arr=10,ang=90.0,disp_mm=50.0,eligible=True,first=True,rec=r)]
            if lastkinds is not None: ser.append(dict(k=2,t_req=16,t_arr=18,ang=90.0,disp_mm=60.0,eligible=True,first=False,rec=rec(lk,t_req=16)));
            if lastkinds is not None: ser.append(dict(k=3,t_req=24,t_arr=26,ang=90.0,disp_mm=70.0,eligible=True,first=False,rec=rl))
            rows.append(dict(ep=e,ok=True,xinst=dict(swap=cell[1],instr=cell[2],first_lift=None),np=r,nr=rec(k),nl=rl,ser=ser,npx=dict(seen=3,max_ang=90.0)))
            np.savez(f'{d}/expL_{cell}_t{t}_ep{e}.npz',rgb=0,rgb2=0,rgb_prev=0,rgb2_prev=0,state=0,state_prev=0,ee=0,posA=0,posB=0,rng_cpu=0,rng_cuda=0)
            np.savez(f'{d}/exp_{cell}_t{t}_ep{e}.npz',rgb=0,rgb2=0,rgb_prev=0,rgb2_prev=0,state=0,state_prev=0,ee=0,posA=0,posB=0,rng_cpu=0,rng_cuda=0)
        json.dump(dict(args=dict(task=t),rows=rows),open(f'{d}/hmu_{cell}_t{t}.json','w'))
def expert(path,q0,q1):
    L=lambda q:dict(qualifies=q,n_tasks=10,single_prompt_hit_H=[1.0,[1,1],10],paired_switch=[1.0,[1,1],10])
    json.dump(dict(res=dict(layouts=dict(decorrelated_layout0=L(q0),decorrelated_layout1=L(q1)))),open(path,'w'))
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
check('layout1 arm missing entirely','no finalize.done (rc 2); layout1 action = open: no eligible record',(not done) and rc==2 and s['decision']['decorrelated_layout1']['action'].startswith('open: no eligible'),f'rc={rc}, done={done}, {s["decision"]["decorrelated_layout1"]["action"]}')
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
tr=L0['horizon_trend_by_J']; check('horizon trend (layout0 series = 1,0,0 over three eligible ordinals)','J=3: 5x10=50 episodes kept, 0 lost, mean by ordinal [1,0,0]; J=2 [1,0], lost 0; layout1 single decision: no J>=2',
      tr['3']['n_lost']==0 and tr['3']['n_episodes']==50 and tr['3']['mean_switch_by_ordinal']==[1.0,0.0,0.0] and tr['2']['mean_switch_by_ordinal']==[1.0,0.0] and not L1['horizon_trend_by_J'],str({k:(v['n_episodes'],v['n_lost'],v['mean_switch_by_ordinal']) for k,v in tr.items()}))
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
# --- score.py on the contrast per_unit
p=subprocess.run(['python3','scripts/score.py','experiments/E-0020','--results',os.path.relpath(f'{OUT}/contrast','experiments/E-0020')],capture_output=True,text=True); open(f'{OUT}/contrast/score.out','w').write(p.stdout+p.stderr)
print('| case | expected | actual | result |\n|---|---|---|---|'); print('\n'.join(lines)); print('ALL PASS:',ok_all); sys.exit(0 if ok_all else 1)
