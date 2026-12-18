# E-0038: does the target bowl start on the table, and does the M2 belt really move it (no policy, gripper open, arm still)? Inits 0-49 (panel 0-19) with the belt range of m2_ranges.json,
# env only. Per task x init: contacts after the 10 settle steps; then 300 M2 belt steps (15 s) (runner rule: on the table, no grasp latch, < 3 cm up).
# Usage: table_check.py OUT.json M2_RANGES.json TASK
import sys, json, numpy as np
sys.path.insert(0, '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/code'); import mfam as MF
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
noop = np.zeros((1, 7)); noop[0, 6] = -1.0; out = {}
for t in (int(sys.argv[3]),):
    env = make_env(LiberoEnv(task='libero_spatial', task_ids=[t], observation_height=256, observation_width=256), n_envs=1)['libero_spatial'][t]
    w = env.envs[0]; R = w._env.env; R.horizon = 10 ** 8; name, rn = R.obj_of_interest[:2]; C = MF.Contacts(R, name, rn); bid = R.obj_body_id[name]; P = []
    for i in range(50):
        w.init_state_id = i; env.reset(seed=[13000 + 100 * t + i])
        for _ in range(10): env.step(noop)
        j = R.get_object(name).joints[-1]; qa = R.sim.model.get_joint_qpos_addr(j)[0]; va = R.sim.model.get_joint_qvel_addr(j)[0]; C.build(); f = C.flags()
        X = lambda: R.sim.data.body_xpos[bid].copy(); z0 = X()[2]; oth = {k: R.sim.data.body_xpos[b].copy() for k, b in R.obj_body_id.items() if k != name}
        rg = next(p for p in json.load(open(sys.argv[2]))['tasks'][str(t)]['per_init'] if p['init'] == i); lo, hi = rg['lo'], rg['hi']
        if hi - lo < 0.05: continue
        r = dict(init=i, on_table=f['bt'], z=round(float(z0), 4)); B = MF.Belt(R, qa, va, 1, 10.0, lo, hi, 1.0, 0.05, np.random.RandomState((13000 + 100 * t + i) * 1000 + 3838), bid=bid, C=C); nd = nm = 0; vm = 0.0; ex = -1.0; y0 = float(X()[1])
        rr = np.random.RandomState(77000 + 100 * t + i); dropat = None
        for s_ in range(300):
            if s_ == 150:  # second half: the bowl is put down somewhere else (2 cm above the table, contact-free pose), as after a drop by the hand; the belt must find its range there
                v1 = vm; vm = 0.0; st = R.sim.get_state().flatten().copy(); q = R.sim.data.qpos[qa:qa + 3].copy()
                for _ in range(200):
                    R.sim.data.qpos[qa:qa + 3] = [q[0] + rr.uniform(-.15, .15), q[1] + rr.uniform(-.15, .15), q[2] + z0 - X()[2] + 0.0]; R.sim.data.qvel[va:va + 6] = 0; R.sim.forward()
                    if not any(MF.bowl_contacts(R, C)): dropat = R.sim.data.qpos[qa:qa + 2].copy(); break
                    R.sim.set_state_from_flattened(st); R.sim.forward()
                if dropat is None: v2 = None; vm = v1; break
                R.sim.data.qpos[qa + 2] += 0.02; R.sim.forward(); B.stale = 'drop'; n1 = nd
            f = C.flags(); p = X(); dv = B.step(f['bt'] and p[2] - z0 < 0.03, touch=f['bg'], on_table=f['bt']); env.step(noop); nd += dv != 0; vm = max(vm, float(np.linalg.norm(R.sim.data.qvel[va:va + 3])), float(np.linalg.norm(X() - p)) / 0.05); ex = ex if s_ >= 150 else max(ex, float(X()[1] - y0) - hi, lo - float(X()[1] - y0)); nm += np.linalg.norm((X() - p)[:2]) / 0.05 > 0.005
        if dropat is not None: v2 = vm; vm = max(v1, 0.0)
        d = {k: float(np.linalg.norm(R.sim.data.body_xpos[R.obj_body_id[k]] - v)) for k, v in oth.items()}; k = max(d, key=d.get)
        r.update(driven=int(nd), moved=int(nm), vmax=round(vm, 3), vmax_after_drop=None if v2 is None else round(v2, 3), driven_after_drop=None if v2 is None else int(nd - n1), rescans=B.rescans, range_excess=round(ex, 4), undone=B.n_undo, other_max=[k, round(d[k], 4)]); P.append(r)
    env.close(); out[t] = P
    print(t, name, 'on table', sum(r['on_table'] for r in P), '/', len(P), '| driven %', np.mean([r['driven'] for r in P]), '| moved %', np.mean([r['moved'] for r in P]), '| max bowl speed m/s', max(r['vmax'] for r in P), '| launches > 1 m/s', sum(r['vmax'] > 1 for r in P), '| after the drop: n', sum(r['vmax_after_drop'] is not None for r in P), 'max speed', max([r['vmax_after_drop'] or 0 for r in P]), 'launches', sum((r['vmax_after_drop'] or 0) > 1 for r in P), 'mean driven of 150', round(float(np.mean([r['driven_after_drop'] for r in P if r['driven_after_drop'] is not None])), 1), '| before: > 0.3 m/s', sum(r['vmax'] > 0.3 for r in P), '| max travel past the range cm', round(100 * max(r['range_excess'] for r in P), 2), '| min moved', min(r['moved'] for r in P), '| inits where the bowl pushed another object > 1 cm', [(r['init'], r['other_max']) for r in P if r['other_max'][1] > 0.01], flush=True)
json.dump(out, open(sys.argv[1], 'w'))
