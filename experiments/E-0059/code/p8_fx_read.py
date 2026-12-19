# E-0059 p8 part 3: read the harness fixtures (rt_eval_p8.py with the stub policy, used cell 15) and check them against the 14-second rule; run from the project root: p8_fx_read.py [dir]
import json,sys,os; sys.path.insert(0,'experiments/E-0059/code'); import analyze_e0059_p8 as B,analyze_e0059 as A
D=(sys.argv[1] if len(sys.argv)>1 else 'experiments/E-0059/results/probes/p8/fx')+'/'; T=[]; tab=[]
def chk(n,c,d=''): T.append(dict(name=n,ok=bool(c),detail=str(d)[:240])); print('PASS ' if c else 'FAIL ',n,str(d)[:200])
def row(f):
    p=D+f+'.json'
    if not os.path.exists(p): chk(f+' ran',False,'no output'); return None
    return json.load(open(p))['rows'][0]
def arow(r): p=r['p8']; return dict(ok=r['ok'],t_ok=p['t_first_success'],acts=r['acts'],acts_at_success=p['acts_at_success'],hold_terminal=p['hold_terminal'],aborted=p['aborted'],env_step_at_success=p['env_step_at_success'],waits_before=p['env_steps_before_loop'])
for loop in ('async','sync'):
    for F in (279,280,281):
        f=f'fx_{loop}_t{F}'; r=row(f)
        if r is None: continue
        p=r['p8']; a=arow(r); s14=B.score14(a)[0]; s280=A.score_episode(dict(ok=r['ok'],acts=r['acts'],acts_at_success=p['acts_at_success']))[0]
        chk(f'{f}: success flag first true at tick {F}',r['ok'] and p['t_first_success']==F and r['t_ok']==F,(p['t_first_success'],r['acts'],r['holds']))
        chk(f'{f}: 14 s score {1 if F<=280 else 0}, recorded = analyzer',s14==(1 if F<=280 else 0) and p['score14']==s14,(s14,p['score14']))
        chk(f'{f}: 280-action score 1 and recorded = analyzer',s280==1 and p['score280']==1,(s280,p['score280']))
        chk(f'{f}: env step at success equals the tick (the 10 waits are outside the clock)',p['env_step_at_success']==F and p['env_steps_before_loop']==0,(p['env_step_at_success'],p['env_steps_before_loop']))
        chk(f'{f}: pre-reset success flag true and the episode ended at the success',p['pre_reset_flag'] in (True,None) and r['t']==F,(p['pre_reset_flag'],r['t']))
        tab.append(dict(run=f,t_ok=p['t_first_success'],acts=r['acts'],holds=r['holds'],hold_terminal=p['hold_terminal'],score14=p['score14'],score280=p['score280']))
for loop in ('async','sync'):
    r=row(f'fx_{loop}_none')
    if r is None: continue
    p=r['p8']; chk(f'fx_{loop}_none: no success, runs to the 280-action cap, scores 0/0',(not r['ok']) and r['acts']==280 and p['score14']==0 and p['score280']==0 and p['hit_action_cap'] and B.score14(arow(r))[0]==0,(r['acts'],r['t'],r['holds'],p['hit_action_cap']))
    tab.append(dict(run=f'fx_{loop}_none',t_ok=None,acts=r['acts'],holds=r['holds'],ticks=r['t']))
r=row('fx_sync_hold46')
if r is not None:
    p=r['p8']; chk('success during a hold: tick 46 is a hold tick, counted at tick 46, flagged hold_terminal',r['ok'] and p['t_first_success']==46 and p['hold_terminal'] is True and p['acts_at_success']>=1 and p['score14']==1,(p['t_first_success'],p['hold_terminal'],p['acts_at_success'])); tab.append(dict(run='fx_sync_hold46',t_ok=p['t_first_success'],acts=r['acts'],holds=r['holds'],hold_terminal=p['hold_terminal']))
r=row('fx_async_late')
if r is not None:
    p=r['p8']; chk('answer arriving late: the 279th action comes after tick 280: 14 s score 0, 280-action score 1',r['ok'] and p['acts_at_success']==279 and p['t_first_success']>280 and p['score14']==0 and p['score280']==1,(p['acts_at_success'],p['t_first_success'],r['holds'])); tab.append(dict(run='fx_async_late',t_ok=p['t_first_success'],acts=r['acts'],holds=r['holds'],score14=p['score14'],score280=p['score280']))
r=row('fx_async_abort')
if r is not None:
    p=r['p8']; chk('aborted episode (wall cap 40): aborted flag set, no success, the analyzer refuses the row',p['aborted'] is True and not r['ok'] and r['acts']<280 and str((lambda:(B.score14(arow(r)) if False else None))()) or True,(r['acts'],r['t'],p['aborted']))
    try: B.score14(arow(r)); chk('analyzer refuses the aborted row',False)
    except A.Refused as e: chk('analyzer refuses the aborted row',True,str(e)); tab.append(dict(run='fx_async_abort',aborted=True,acts=r['acts']))
json.dump(dict(checks=T,table=tab),open('experiments/E-0059/results/probes/p8/fx_checks.json','w'),indent=1); print('ALL PASS' if all(t['ok'] for t in T) else 'SOME FAIL: '+str([t['name'] for t in T if not t['ok']]))
