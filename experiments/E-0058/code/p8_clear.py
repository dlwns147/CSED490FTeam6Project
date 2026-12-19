# E-0058 p8 part 1: plate clearance of the 24 development starts along directions in the table plane (angle from +x, 15 degree steps) out to 45 cm: E-0043 mfam.free_range logic
# (2.5 mm steps, pose pinned, back off 7.5 mm, stop at the first contact with another object / the target bowl or a > 3 mm move of another object) with a direction vector instead of an axis. No policy.
# Usage: p8_clear.py OUT.json TASK INITS
import sys, os, json, numpy as np
import mfam as MF
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
noop = np.zeros((1, 7)); noop[0, 6] = -1.0; task = int(sys.argv[2]); per = []; ANG = list(range(-180, 180, 15)); STEP = 0.0025; BACK = 3; AMAX = 0.45
cfg = LiberoEnv(task='libero_spatial', task_ids=[task], observation_height=256, observation_width=256); env = make_env(cfg, n_envs=1)['libero_spatial'][task]; w = env.envs[0]; R = w._env.env; R.horizon = 10 ** 8
for init in [int(x) for x in sys.argv[3].split(',')]:
    w.init_state_id = init; env.reset(seed=[43000 + 100 * task + init]); name, rn = R.obj_of_interest[0], R.obj_of_interest[1]; bid = R.obj_body_id[rn]; j = R.get_object(rn).joints[-1]
    qa = R.sim.model.get_joint_qpos_addr(j)[0]; va = R.sim.model.get_joint_qvel_addr(j)[0]; C = MF.Contacts(R, name, rn); MF.make_carriage(R, bid, C.G['plate'], C.G['table'])
    sI = R.sim.get_state().flatten().copy(); q0 = R.sim.data.qpos[qa:qa + 7].copy(); mg = float(R.sim.model.body_mass[bid]) * 9.81
    def pin(off, n):
        d = R.sim.data; q = q0.copy(); q[:2] += n * off; d.qpos[qa:qa + 7] = q; d.qvel[va:va + 6] = 0; d.xfrc_applied[bid, :] = 0; d.xfrc_applied[bid, 2] = mg; R.sim.forward()
    for _ in range(10): pin(0.0, np.zeros(2)); env.step(noop)
    s0 = R.sim.get_state().flatten().copy(); others = {k: b for k, b in R.obj_body_id.items() if b != bid}; ref = {k: R.sim.data.body_xpos[b].copy() for k, b in others.items()}
    r = dict(task=task, init=init, clear={}, stop={})
    for a in ANG:
        n = np.array([np.cos(np.deg2rad(a)), np.sin(np.deg2rad(a))]); R.sim.set_state_from_flattened(s0); R.sim.forward(); L = AMAX; why = None
        for k in range(1, int(round(AMAX / STEP)) + BACK + 1):
            pin(k * STEP, n); env.step(noop); C.ts = None; f = C.flags(); moved = max((np.linalg.norm(R.sim.data.body_xpos[b] - ref[o]), o) for o, b in others.items())
            if f['po'] or f['bp'] or moved[0] > 0.003: why = 'contact_other' if f['po'] else 'contact_target' if f['bp'] else 'moved:' + moved[1]; L = max((k - BACK) * STEP, 0.0); break
        r['clear'][str(a)] = round(min(L, AMAX), 4); r['stop'][str(a)] = why
    R.sim.set_state_from_flattened(sI); R.sim.data.xfrc_applied[bid, :] = 0; R.sim.forward()
    r['plate0'] = [round(float(x), 4) for x in R.sim.data.body_xpos[bid]]; r['bowl0'] = [round(float(x), 4) for x in R.sim.data.body_xpos[R.obj_body_id[name]]]
    r['objs'] = {k: [round(float(x), 3) for x in R.sim.data.body_xpos[b]] for k, b in R.obj_body_id.items()}; r['eef0'] = [round(float(x), 3) for x in R.sim.data.site_xpos[R.robots[0].eef_site_id]]
    per.append(r); print(task, init, r['clear'], flush=True)
json.dump(per, open(sys.argv[1], 'w'))
env.close()
