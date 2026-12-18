# E-0038: does the target bowl start on the table, and does the M2 belt really move it (no policy, gripper open, arm still)? Panel inits and seeds,
# env only. Per task x init 0-19: contacts after the 10 settle steps; then 100 M2 belt steps (runner rule: on the table, no grasp latch, < 3 cm up).
# Usage: table_check.py OUT.json
import sys, json, numpy as np
sys.path.insert(0, '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/code'); import mfam as MF
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
noop = np.zeros((1, 7)); noop[0, 6] = -1.0; out = {}
for t in range(10):
    env = make_env(LiberoEnv(task='libero_spatial', task_ids=[t], observation_height=256, observation_width=256), n_envs=1)['libero_spatial'][t]
    w = env.envs[0]; R = w._env.env; R.horizon = 10 ** 8; name, rn = R.obj_of_interest[:2]; C = MF.Contacts(R, name, rn); bid = R.obj_body_id[name]; P = []
    for i in range(20):
        w.init_state_id = i; env.reset(seed=[12000 + 100 * t + i])
        for _ in range(10): env.step(noop)
        j = R.get_object(name).joints[-1]; qa = R.sim.model.get_joint_qpos_addr(j)[0]; va = R.sim.model.get_joint_qvel_addr(j)[0]; C.build(); f = C.flags()
        X = lambda: R.sim.data.body_xpos[bid].copy(); z0 = X()[2]; oth = {k: R.sim.data.body_xpos[b].copy() for k, b in R.obj_body_id.items() if k != name}
        r = dict(init=i, on_table=f['bt'], z=round(float(z0), 4)); B = MF.Belt(R, qa, va, 1, 10.0, -0.1, 0.1, 1.0, 0.05, np.random.RandomState((12000 + 100 * t + i) * 1000 + 3838), bid=bid); nd = nm = 0; oc = 0
        for _ in range(100):
            f = C.flags(); p = X(); dv = B.step(f['bt'] and p[2] - z0 < 0.03); env.step(noop); nd += dv != 0; nm += np.linalg.norm((X() - p)[:2]) / 0.05 > 0.005
        d = {k: float(np.linalg.norm(R.sim.data.body_xpos[R.obj_body_id[k]] - v)) for k, v in oth.items()}; k = max(d, key=d.get)
        r.update(driven=int(nd), moved=int(nm), other_max=[k, round(d[k], 4)]); P.append(r)
    env.close(); out[t] = P
    print(t, name, 'on table', sum(r['on_table'] for r in P), '/20 | driven %', np.mean([r['driven'] for r in P]), '| moved %', np.mean([r['moved'] for r in P]), '| min moved', min(r['moved'] for r in P), '| inits where the bowl pushed another object > 1 cm', [(r['init'], r['other_max']) for r in P if r['other_max'][1] > 0.01], flush=True)
json.dump(out, open(sys.argv[1], 'w'))
