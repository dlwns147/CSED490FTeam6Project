# E-0058 p3 (for D1): LIBERO-Plus Spatial scenes, no policy. For each given task id and init 0 (E-0059's cells: init 0, seed 5000): reset, set_init_state, then the 10 wait steps of the evaluators; record every object's pose before and after.
# Usage: p3_settle_plus.py OUT.json INIT TASK_IDS(comma)
import sys, os, json, re, numpy as np, mujoco
from libero.libero import benchmark, get_libero_path
from libero.libero.envs import OffScreenRenderEnv
init = int(sys.argv[2]); T = [int(x) for x in sys.argv[3].split(',')]
bm = benchmark.get_benchmark_dict()['libero_spatial'](); out = dict(mujoco=mujoco.__version__, ntasks=len(bm.tasks), units={})
for t in T:
    task = bm.get_task(t); f = os.path.join(get_libero_path('bddl_files'), task.problem_folder, task.bddl_file)
    goal = re.search(r'\(:goal\s*\(And\s*\(On\s+(\S+)\s+(\S+?)\)', open(f.split('_view_')[0] + '.bddl' if '_view_' in f else f).read())
    env = OffScreenRenderEnv(bddl_file_name=f, camera_heights=256, camera_widths=256); env.seed(5000); R = env.env
    pose = lambda: {n: [float(x) for x in R.sim.data.body_xpos[i]] + [float(x) for x in R.sim.data.body_xquat[i]] for n, i in R.obj_body_id.items()}
    env.reset(); env.set_init_state(bm.get_task_init_states(t)[init]); R.sim.forward(); p0 = pose()
    for k in range(10): env.step([0, 0, 0, 0, 0, 0, -1])
    out['units'][t] = dict(desc=task.language, name=task.name, target=goal.group(1) if goal else None, dest=goal.group(2) if goal else None, p0=p0, p1=pose()); env.close()
    print('done', t, flush=True)
json.dump(out, open(sys.argv[1], 'w'))
