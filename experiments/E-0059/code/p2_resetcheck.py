# E-0059 p2 part 3: reset check without any policy. (1) init-state file shape of every Spatial variant (how many start states each family has, which file); (2) for one variant per family of one base task
# (next_to_the_ramekin) reset at inits 0, 5, 7 and record the arm joints, gripper and object positions after reset. Runs on gs09 with the same env as rt_eval_exp (lerobot LiberoEnv on LIBERO-plus).
import sys,json,collections,numpy as np,torch,os
OUT='/SSD/dl_imp_vla/e59p2/resetcheck.json'
from libero.libero import benchmark
bm=benchmark.get_benchmark_dict()['libero_spatial'](); res=dict(shapes={},files={})
U=json.load(open('/SSD/dl_imp_vla/e59p2/universe.json'))['V']; fam={v['task']:v['family'] for v in U}; base={v['task']:v['base'] for v in U}
n=len(bm.tasks); print('n tasks',n,flush=True)
cnt=collections.defaultdict(collections.Counter)
for i in range(n):
    try: s=bm.get_task_init_states(i); sh=tuple(s.shape)
    except Exception as e: sh=('ERR',str(e)[:60])
    res['shapes'][i]=sh; cnt[fam.get(i,'?')][sh[0] if sh[0]!='ERR' else 'ERR']+=1
    if i in (1725,): res['files'][i]=bm.tasks[i].init_states_file
res['count_by_family']={f:dict(c) for f,c in cnt.items()}; print(res['count_by_family'],flush=True)
res['file_1725']=bm.tasks[1725].init_states_file; print('1725',res['file_1725'],fam.get(1725),base.get(1725),flush=True)
json.dump(res,open(OUT,'w'))
B='next_to_the_ramekin'; pick={}
for v in U:
    if v['base']==B and v['task']>=10 and v['family'] not in pick: pick[v['family']]=v['task']
pick['Objec']=next(v['task'] for v in U if v['base']==B and v['family']=='Objec'); print(pick,flush=True)
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
rows=[]
for f,t in pick.items():
    cfg=LiberoEnv(task='libero_spatial',task_ids=[t],observation_height=256,observation_width=256); env=make_env(cfg,n_envs=1)['libero_spatial'][t]; w=env.envs[0]; R=w._env.env
    for init in (0,5,7):
        try:
            w.init_state_id=init; env.reset(seed=[5000]); q=R.sim.data.qpos; ai=np.asarray(R.robots[0]._ref_joint_pos_indexes); gi=np.asarray(R.robots[0]._ref_gripper_joint_pos_indexes)
            ob={k:np.round(R.sim.data.body_xpos[R.obj_body_id[k]][:3],4).tolist() for k in R.objects_dict}
            rows.append(dict(task=t,family=f,init=init,arm=np.round(q[ai],4).tolist(),grip=np.round(q[gi],4).tolist(),eef=np.round(R.sim.data.site_xpos[R.robots[0].eef_site_id],4).tolist(),objs=ob,home=np.round(np.asarray(R.robots[0].init_qpos),4).tolist(),desc=env.call('task_description')[0]))
        except Exception as e: rows.append(dict(task=t,family=f,init=init,err=repr(e)[:300]))
        print(f,t,init,'done' if 'err' not in rows[-1] else rows[-1]['err'],flush=True)
    env.close()
res['resets']=rows; json.dump(res,open(OUT,'w'))
