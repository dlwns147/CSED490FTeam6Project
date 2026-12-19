# E-0059 p4 part 2b: settled scene of every cell (task, init) of the 280-cell lists, no policy, in the stack this process runs in (our env_plus, MuJoCo 3.8.1, or the release env with the LIBERO-Plus package in front, MuJoCo 2.3.7).
# as E-0058 p3_settle_plus.py (reset, set_init_state, 10 no-op steps) but a fresh env per cell and the cell's own init. usage: p4_settle.py OUT.json CELLS.json SHARD NSHARD
import sys,os,json,numpy as np,mujoco
from libero.libero import benchmark, get_libero_path
from libero.libero.envs import OffScreenRenderEnv
OUT,CF,sh,ns=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); cells=json.load(open(CF)); bm=benchmark.get_benchmark_dict()['libero_spatial'](); out=dict(mujoco=mujoco.__version__,units={})
for j,(t,init) in enumerate(cells):
    if j%ns!=sh: continue
    task=bm.get_task(t); f=os.path.join(get_libero_path('bddl_files'),task.problem_folder,task.bddl_file)
    env=OffScreenRenderEnv(bddl_file_name=f,camera_heights=256,camera_widths=256); env.seed(5000); R=env.env
    pose=lambda: {n:[float(x) for x in R.sim.data.body_xpos[i]]+[float(x) for x in R.sim.data.body_xquat[i]] for n,i in R.obj_body_id.items()}
    env.reset(); env.set_init_state(bm.get_task_init_states(t)[init]); R.sim.forward(); p0=pose()
    for k in range(10): env.step([0,0,0,0,0,0,-1])
    out['units'][f'{t}:{init}']=dict(p0=p0,p1=pose()); env.close()
    if len(out['units'])%10==0: json.dump(out,open(OUT,'w')); print('done',len(out['units']),flush=True)
json.dump(out,open(OUT,'w')); print('END',len(out['units']),flush=True)
