# E-0059 p4 part 2a (gs09 container, env_plus = MuJoCo 3.8.1, CPU): why cells 1807 / 1811 differ on a second reset, and whether fresh environments always give the same scene.
# usage: p4_part2.py OUT.json TASK:INIT ...   per cell: (A) one env, 4 resets in a row: object poses after set_init_state (p0) and after the 10 wait steps (p1); (B) 5 fresh envs, one reset each, same two moments.
# the reset path is the one of LiberoEnv in lerobot (reset, set_init_state, 10 no-op steps), as in E-0058's p3_settle_plus.py
import sys,os,json,re,numpy as np,mujoco
from libero.libero import benchmark, get_libero_path
from libero.libero.envs import OffScreenRenderEnv
OUT=sys.argv[1]; cells=[tuple(int(x) for x in a.split(':')) for a in sys.argv[2:]]; bm=benchmark.get_benchmark_dict()['libero_spatial']()
res=dict(mujoco=mujoco.__version__,cells={})
def mk(t):
    task=bm.get_task(t); f=os.path.join(get_libero_path('bddl_files'),task.problem_folder,task.bddl_file); env=OffScreenRenderEnv(bddl_file_name=f,camera_heights=256,camera_widths=256); env.seed(5000); return env,task
def pose(R): return {n:[float(x) for x in R.sim.data.body_xpos[i]] for n,i in R.obj_body_id.items()}
def one(env,R,t,init):
    if os.environ.get('P4_RESEED'): env.seed(5000)
    env.reset(); env.set_init_state(bm.get_task_init_states(t)[init]); R.sim.forward(); p0=pose(R); q0=R.sim.data.qpos.copy()
    for k in range(10): env.step([0,0,0,0,0,0,-1])
    return dict(p0=p0,p1=pose(R),q0=q0,q1=R.sim.data.qpos.copy())
def dif(a,b):
    d={n:float(np.abs(np.array(a[n])-np.array(b[n])).max()) for n in a}; return d
for t,init in cells:
    env,task=mk(t); R=env.env; A=[one(env,R,t,init) for _ in range(4)]; m=R.sim.model; JI=[(mujoco.mj_id2name(m._model,mujoco.mjtObj.mjOBJ_JOINT,j),int(m.jnt_qposadr[j]),7 if m.jnt_type[j]==0 else 1) for j in range(m.njnt)]; env.close()
    B=[]
    for _ in range(5):
        e,_t=mk(t); B.append(one(e,e.env,t,init)); e.close()
    row=dict(task=t,init=init,name=task.name)
    row['A_p0_vs_first']=[dif(x['p0'],A[0]['p0']) for x in A[1:]]; row['A_p1_vs_first']=[dif(x['p1'],A[0]['p1']) for x in A[1:]]
    row['A_qpos0_maxdiff_vs_first']=[float(np.abs(x['q0']-A[0]['q0']).max()) for x in A[1:]]; row['A_qpos1_maxdiff_vs_first']=[float(np.abs(x['q1']-A[0]['q1']).max()) for x in A[1:]]
    row['B_p0_vs_first']=[dif(x['p0'],B[0]['p0']) for x in B[1:]]; row['B_p1_vs_first']=[dif(x['p1'],B[0]['p1']) for x in B[1:]]
    row['B_qpos1_maxdiff_vs_first']=[float(np.abs(x['q1']-B[0]['q1']).max()) for x in B[1:]]
    row['A_first_vs_B_first_p1']=dif(A[0]['p1'],B[0]['p1']); row['p1_first']=A[0]['p1']; row['A_p1_all']=[x['p1'] for x in A]; row['n_qpos']=int(len(A[0]['q1']))
    # names of the joints whose qpos differs on the second reset
    row['A_qpos1_diff_joints']=[]
    for nm,a,w in JI:
        d=float(np.abs(A[1]['q1'][a:a+w]-A[0]['q1'][a:a+w]).max())
        if d>1e-9: row['A_qpos1_diff_joints'].append((nm,d))
    res['cells'][f'{t}:{init}']=row; print(t,init,'A p1 max over objects',[round(max(d.values()),4) for d in row['A_p1_vs_first']],'A p0',[round(max(d.values()),6) for d in row['A_p0_vs_first']],'B p1',[round(max(d.values()),6) for d in row['B_p1_vs_first']],flush=True)
json.dump(res,open(OUT,'w'),default=str)
