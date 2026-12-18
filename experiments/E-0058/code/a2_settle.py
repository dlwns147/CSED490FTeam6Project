# E-0058 A2: does the scene settle differently under two MuJoCo versions? Object body positions at the init state and after 10 wait steps (released evaluator's reset path). Usage: a2_settle.py OUT.json TASK INITS
import sys, os, json, numpy as np, mujoco
from libero.libero import benchmark, get_libero_path
from libero.libero.envs import OffScreenRenderEnv
t = int(sys.argv[2]); inits = [int(x) for x in sys.argv[3].split(',')]
bm = benchmark.get_benchmark_dict()['libero_spatial'](); task = bm.get_task(t); f = os.path.join(get_libero_path('bddl_files'), task.problem_folder, task.bddl_file)
env = OffScreenRenderEnv(bddl_file_name=f, camera_heights=256, camera_widths=256); env.seed(7); out = dict(mujoco=mujoco.__version__, task=t, desc=task.language, units={})
R = env.env
def pos(): return {n: R.sim.data.body_xpos[i].copy() for n, i in R.obj_body_id.items()}
for i in inits:
    env.reset(); env.set_init_state(bm.get_task_init_states(t)[i]); R.sim.forward(); p0 = pos(); rows = []
    for k in range(10): env.step([0, 0, 0, 0, 0, 0, -1])
    p1 = pos(); out['units'][i] = {n: dict(z0=round(float(p0[n][2]), 4), dz=round(float(p1[n][2] - p0[n][2]), 4), dxy=round(float(np.linalg.norm(p1[n][:2] - p0[n][:2])), 4)) for n in p0}
    out['units'][i]['_final'] = {n: [round(float(x), 4) for x in p1[n]] for n in p1}; print(mujoco.__version__, 'init', i, 'moved>2mm in 10 wait steps (dz, dxy):', {n: (v['dz'], v['dxy']) for n, v in out['units'][i].items() if n[0] != '_' and (abs(v['dz']) > 0.002 or v['dxy'] > 0.002)}, flush=True)
json.dump(out, open(sys.argv[1], 'w'), indent=1)
