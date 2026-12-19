# E-0059 p7 part 5: read the fixture and end-to-end runs of results/probes/p7/part5 and check the harness (rt_eval_p7v2.py, tag p7-v2).
import json,os,sys,math,numpy as np
sys.path.insert(0,'experiments/E-0059/code'); import noise_rule as NR
D='experiments/E-0059/results/probes/p7/'+(sys.argv[1] if len(sys.argv)>1 else 'part5b')+'/'; res=dict(fixtures={},e2e={}); T=[]
def chk(name,cond,detail=''): T.append(dict(name=name,ok=bool(cond),detail=str(detail)[:300])); print(('PASS ' if cond else 'FAIL '),name,str(detail)[:200])
def row(f):
    d=json.load(open(D+f+'.json')); return d['rows'][0]
for loop,ms,dd in (('async',60,2),('sync',1200,24)):
    for F in (279,280,281,0):
        f=f'fx_{loop}_{F}'
        if not os.path.exists(D+f+'.json'): chk(f'{f} ran',False); continue
        r=row(f); p=r['p7']; tk=p['ticks']; last=tk[-1]; PR=p['pre_reset']; pre=(PR['term_snapshot'] or PR['after_step'])
        info=dict(ok=r['ok'],acts=r['acts'],holds=r['holds'],t=r['t'],t_ok=r['t_ok'],last_tick_acts=last[2],last_tick_holds=last[3],env_steps=p['env_steps'],dd_set=sorted(set(p['dd'])),n_decisions=len(p['decisions']),reset_inside_step=PR['reset_inside_step'],pre_success=pre['success_flag'],info_is_success=PR['info_is_success'],pre_term=PR['terminated'],pre_trunc=PR['truncated'],post_differs_from_pre=(p['post_loop']['qpos_sha']!=pre['qpos_sha']),episode_wall_s=p['episode_wall_s'],steps_per_s=r['t']/p['episode_wall_s'])
        res['fixtures'][f]=info
        exp_ok=(F in (279,280)); exp_acts=(F if F in (279,280) else 280)
        chk(f'{f}: outcome {"success" if exp_ok else "failure"}',r['ok']==exp_ok,info)
        chk(f'{f}: executed actions == {exp_acts}',r['acts']==exp_acts and last[2]==exp_acts,(r['acts'],last[2]))
        chk(f'{f}: no 281st action (largest action count in the per-tick record <= 280)',max(x[2] for x in tk)<=280)
        chk(f'{f}: holds are not counted as actions (t == acts + holds, holds > 0)',r['t']==r['acts']+r['holds'] and r['holds']>0,(r['t'],r['acts'],r['holds']))
        chk(f'{f}: every env step has a per-tick record (ticks == env steps == t)',len(tk)==p['env_steps']==r['t'],(len(tk),p['env_steps'],r['t']))
        chk(f'{f}: delays are ceil(ms/50) = {dd} ticks',p['dd'] and set(p['dd'])=={dd},sorted(set(p['dd'])))
        chk(f'{f}: pre-reset snapshot success flag {exp_ok} and equals the flag the loop scores (info is_success)',pre['success_flag']==exp_ok==PR['info_is_success'],(pre['success_flag'],PR['info_is_success']))
        chk(f'{f}: the env resets itself inside the terminal step: {exp_ok}',PR['reset_inside_step']==exp_ok,PR['reset_inside_step'])
        chk(f'{f}: the terminal snapshot is before the reset (state after the loop differs from it exactly when a reset ran)',info['post_differs_from_pre']==exp_ok,info['post_differs_from_pre'])
        chk(f'{f}: every decision carries the picture hashes of its two ticks',all(d['pic_now'] and d['pic_prev'] for d in p['decisions']),len(p['decisions']))
        chk(f'{f}: picture hash of every tick recorded (drawn)',len(p['pic_hash'])>=r['t'],len(p['pic_hash']))
        chk(f'{f}: episode wall time recorded',p['episode_wall_s']>0)
for n in ('e2e_ours','e2e_rival','client_test'):
    if not os.path.exists(D+n+'.json'): chk(n+' ran',False); continue
    r=row(n); p=r['p7']; dec=p['decisions']; info=dict(ok=r['ok'],acts=r['acts'],holds=r['holds'],t=r['t'],t_ok=r['t_ok'],dd=p['dd'],n_decisions=len(dec),episode_wall_s=p['episode_wall_s'],s_per_tick=p['episode_wall_s']/max(r['t'],1),noise_rule=p['noise_rule'],pre_success=(p['pre_reset']['term_snapshot'] or p['pre_reset']['after_step'])['success_flag'],info_is_success=p['pre_reset']['info_is_success'],reset_inside_step=p['pre_reset']['reset_inside_step'],p5_fields=sorted(r['p5'])[:6],plan_s=[x[1] for x in r['p5']['plan']][:5])
    # a decision reads picture ticks now and now-hgap: the hashes equal the stored per-tick ones
    info['decision_pics_match_tick_hashes']=all(d['pic_now']==p['pic_hash'].get(str(d['tick_now'])) and d['pic_prev']==p['pic_hash'].get(str(d['tick_prev'])) for d in dec); res['e2e'][n]=info
    chk(f'{n}: success flag and action count consistent (ok == pre-reset snapshot flag == info is_success; acts <= 280)',r['ok']==info['pre_success']==info['info_is_success'] and r['acts']<=280,(r['ok'],info['pre_success'],info['info_is_success'],r['acts']))
    chk(f'{n}: decision pictures equal the per-tick hashes',info['decision_pics_match_tick_hashes'],len(dec))
    chk(f'{n}: distinct picture hashes per tick (pictures drawn, not repeated)',len(set(p['pic_hash'].values()))>0.5*len(p['pic_hash']),(len(set(p['pic_hash'].values())),len(p['pic_hash'])))
    if n=='client_test':
        sv=[x['x7'] for x in p['srv']]; seed=NR.cell_seed(15,0,5000); info['server_fields']=sv[:3]
        chk('client_test: the server echoes (seed, position) = (cell seed, 0,1,2,...)',all(x[2]==seed and x[3]==i for i,x in enumerate(sv)),(seed,[x[3] for x in sv][:6]))
        chk('client_test: arrival time lies between send and receive on the client clock (same host)',all(a['t_send']<=a['x7'][0]<=a['t_recv'] for a in p['srv']),'%d decisions'%len(sv))
        chk('client_test: clock frequency reported (kHz > 0 on this host)',all(x[1]>0 for x in sv),[x[1] for x in sv][:3])
        L=[json.loads(l) for l in open(D+'srv_client_test.jsonl')]; chk('client_test: the server log has one line per decision with the same (seed, pos)',len(L)==len(sv) and all(l['seed']==x[2] and l['pos']==x[3] for l,x in zip(L,sv)),len(L))
    if n=='e2e_ours': chk('e2e_ours: noise rule on and the delays are the recorded ones',p['noise_rule']==1 and p['dd'][:6]==json.load(open('experiments/E-0059/results/probes/p3/dd_ours.json'))['15'][:6],p['dd'][:6])
    if n=='e2e_rival': chk('e2e_rival: delays are the recorded ones',p['dd'][:6]==json.load(open('experiments/E-0059/results/probes/p3/dd_tv.json'))['15'][:6],p['dd'][:6])
res['checks']=T; res['all_pass']=all(t['ok'] for t in T); json.dump(res,open('experiments/E-0059/results/probes/p7/'+(sys.argv[1] if len(sys.argv)>1 else 'part5b')+'.json','w'),indent=1,default=str); print('ALL PASS' if res['all_pass'] else 'FAILED: '+str([t['name'] for t in T if not t['ok']][:10]))
