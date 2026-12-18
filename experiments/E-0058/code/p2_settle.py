# E-0058 p2 Part B: start scenes without a policy. Settled pose (pos + quat) of every object after the 10 wait steps of the released evaluator's reset path, inits 0..49, one task.
# Usage: p2_settle.py OUT.json TASK [N_INITS]
import sys, os, json, re, numpy as np, mujoco
from libero.libero import benchmark, get_libero_path
from libero.libero.envs import OffScreenRenderEnv
t = int(sys.argv[2]); N = int(sys.argv[3]) if len(sys.argv) > 3 else 50
bm = benchmark.get_benchmark_dict()['libero_spatial'](); task = bm.get_task(t)
f = os.path.join(get_libero_path('bddl_files'), task.problem_folder, task.bddl_file)
goal = re.search(r'\(:goal\s*\(And\s*\(On\s+(\S+)\s+(\S+)\)', open(f).read())
env = OffScreenRenderEnv(bddl_file_name=f, camera_heights=256, camera_widths=256); env.seed(7)
R = env.env; out = dict(mujoco=mujoco.__version__, task=t, desc=task.language, target=goal.group(1) if goal else None, dest=goal.group(2) if goal else None, units={})
def pose(): return {n: [float(x) for x in R.sim.data.body_xpos[i]] + [float(x) for x in R.sim.data.body_xquat[i]] for n, i in R.obj_body_id.items()}
S = bm.get_task_init_states(t)
for i in range(N):
    env.reset(); env.set_init_state(S[i]); R.sim.forward(); p0 = pose()
    for k in range(10): env.step([0, 0, 0, 0, 0, 0, -1])
    out['units'][i] = dict(p0=p0, p1=pose())
json.dump(out, open(sys.argv[1], 'w'))
print('done', t, mujoco.__version__, len(out['units']), flush=True)
