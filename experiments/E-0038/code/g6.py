# E-0038 gate g6 (prereg revision after exec_3): scripted one-finger / hand contacts with the M2 bowl on the belt, same Belt and contact code as the
# runner. The gripper is brought next to the bowl by position control, belt off; then the belt runs in one fixed direction.
#  lateral : open gripper, one finger beside the bowl centre (x side), the other behind the bowl; it presses lightly along x and moves along the belt at
#            half the belt speed (5 cm/s), so the contact lasts -> one finger beside, then behind the bowl.
#  trailing: gripper behind the bowl, following at ~13 cm/s (a push along the belt).
#  blocked : gripper 1.5 cm ahead of the bowl on the leading side, held still -> the bowl must not pass the finger, be pushed into it, or be launched.
# Bowl speed = displacement along the belt per env step, over all steps that start with a gripper contact and no two-finger
# contact, driven or not. Valid trial: >= 5 such steps.
# Gate: mean >= 8 cm/s in >= 9 of 10 trials, in lateral and in trailing. 10 valid trials per case, tasks 0, 1, 2, 6, 8, inits from 32 (off-panel).
# Usage: g6.py OUT.json BELT(sub|step) CASE [valid trials per task, default 2; 18 = every init 32-49]
import sys, json, numpy as np
sys.path.insert(0, '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/code'); import mfam as MF
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
belt, case = sys.argv[2], sys.argv[3]; rows = []; need = {t: int(sys.argv[4]) if len(sys.argv) > 4 else 2 for t in (0, 1, 2, 6, 8)}
for t in need:
    env = make_env(LiberoEnv(task='libero_spatial', task_ids=[t], observation_height=256, observation_width=256), n_envs=1)['libero_spatial'][t]
    w = env.envs[0]; R = w._env.env; R.horizon = 10 ** 8; name, rn = R.obj_of_interest[:2]; C = MF.Contacts(R, name, rn); bid = R.obj_body_id[name]
    for i in range(32, 50):
        if need[t] == 0: break
        w.init_state_id = i; env.reset(seed=[18000 + 100 * t + i]); C.build(); R.horizon = 10 ** 8
        j = R.get_object(name).joints[-1]; qa = R.sim.model.get_joint_qpos_addr(j)[0]; va = R.sim.model.get_joint_qvel_addr(j)[0]
        X = lambda: R.sim.data.body_xpos[bid].copy(); ee = lambda: R.sim.data.site_xpos[R.robots[0].eef_site_id].copy()
        def move(v): a = np.zeros((1, 7)); a[0, :3] = np.clip(np.asarray(v) / 0.0127, -1, 1); a[0, 6] = -1.0 if case == 'lateral' else 1.0; env.step(a)  # v: wanted displacement per env step
        def goto(p, n=80):
            for _ in range(n):
                e = p - ee()
                if np.linalg.norm(e) < 0.004: return True
                move(e * 0.5)
            return np.linalg.norm(p - ee()) < 0.01
        for _ in range(10): move([0, 0, 0])
        b0 = X(); B = MF.Belt(R, qa, va, 1, 10.0, -0.1, 0.1, 1e9, 0.05, np.random.RandomState(1), bid=bid, C=C, sub=belt == 'sub'); B.scan(True); y = float(R.sim.data.qpos[qa + 1]); sg = 1 if B.yhi - y >= y - B.ylo else -1; free = max(B.yhi - y, y - B.ylo)
        if free < 0.06: continue
        B.sign = sg; rad = 0.068; done = False
        for side in ((1, -1) if case == 'lateral' else (0,)):  # try the far, then the near x side
            u = np.array([side, 0, 0]) if case == 'lateral' else np.array([0, -sg if case == 'trailing' else sg, 0]); gap = rad + (0.04 if case == 'lateral' else 0.06)
            p = b0 + u * gap + (np.array([0, -sg * 0.04, 0]) if case == 'lateral' else 0); p[2] = b0[2] + 0.18
            if not goto(p): continue
            p[2] = b0[2] + 0.035
            if not goto(p) or np.linalg.norm(X() - b0) > 0.003: continue
            done = True; break
        if not done: continue
        if case != 'blocked':
            for _ in range(60):  # approach until the gripper touches the bowl
                C.ts = None
                if C.flags()['bg']: break
                move(-u * 0.003)
        C.ts = None; f = C.flags()
        if case != 'blocked' and not f['bg']: continue
        print('start', t, i, 'rise mm', round(1000 * float(X()[2] - b0[2]), 2), 'moved mm', (1000 * (X() - b0)).round(1).tolist(), 'flags', {a: int(b) for a, b in f.items()}, flush=True)
        tr = []; vmax = 0.0; pen = 0.0; lo, hi = (B.ylo, B.yhi); grasp = False
        for k in range(40):
            C.ts = None; f = C.flags(); x0 = X(); e0 = ee(); gr = f['lf'] and f['rf']; grasp |= gr; B.sign = sg
            edge = not B.ok(float(R.sim.data.qpos[qa + 1]), B.v * B.dt * sg)
            if edge: break
            on = f['bt'] or (belt == 'sub' and f['bg'] and abs(x0[2] - b0[2]) < 0.003); dv = B.step(on and x0[2] - b0[2] < 0.03 and not gr, grasped=gr, touch=f['bg'], on_table=on); mode = B.mode
            move(-u * 0.002 + np.array([0, sg * 0.0025, 0]) if case == 'lateral' else np.array([0, sg * 0.0065, 0]) if case == 'trailing' else [0, 0, 0])
            d = R.sim.data; x1 = X(); vmax = max(vmax, float(np.linalg.norm(x1 - x0)) / 0.05, float(np.linalg.norm(d.qvel[va:va + 3])))
            pen = min([pen] + [float(d.contact[c].dist) for c in range(d.ncon) if (int(d.contact[c].geom1) in C.G['bowl'] and int(d.contact[c].geom2) in C.G['grip']) or (int(d.contact[c].geom2) in C.G['bowl'] and int(d.contact[c].geom1) in C.G['grip'])])
            tr.append([mode, round(sg * (x1[1] - x0[1]) / 0.05, 4), int(f['bg']), int(f['lf']), int(f['rf']), round(sg * (ee()[1] - x1[1]), 4), round(float(x1[2] - b0[2]), 4), round(dv, 3)])
        c = [x[1] for x in tr if x[2] and not (x[3] and x[4])]
        if len(c) < 5: print('skip', t, i, 'contact steps', len(c), 'of', len(tr), 'speeds', [round(100 * v, 1) for v in c], flush=True); continue
        r = dict(task=t, init=i, contact_steps=len(c), driven_contact_steps=sum(x[0] == 2 for x in tr), steps=len(tr), mean_cms=round(100 * float(np.mean(c)), 2), untouched_cms=round(100 * float(np.mean([x[1] for x in tr if x[0] == 1])), 2) if any(x[0] == 1 for x in tr) else None, max_speed=round(vmax, 3), max_penetration_mm=round(-1000 * pen, 2),
                 gripper_ahead_start_cm=round(100 * tr[0][5], 1), gripper_ahead_end_cm=round(100 * tr[-1][5], 1), max_rise_cm=round(100 * max(x[6] for x in tr), 2), two_finger=bool(grasp), last10_cms=round(100 * float(np.mean([x[1] for x in tr[-10:]])), 2), trace=tr)
        rows.append(r); need[t] -= 1; print({k: v for k, v in r.items() if k != 'trace'}, flush=True)
    env.close()
n8 = sum(r['mean_cms'] >= 8 for r in rows); json.dump(dict(belt=belt, case=case, n=len(rows), n_over_8=n8, rows=rows), open(sys.argv[1], 'w'))
print('SUMMARY', belt, case, 'trials', len(rows), '>= 8 cm/s:', n8, '| mean of means', round(float(np.mean([r['mean_cms'] for r in rows])), 2) if rows else None, '| max speed', max([r['max_speed'] for r in rows] or [0]), '| max penetration mm', max([r['max_penetration_mm'] for r in rows] or [0]), '| max rise cm', max([r['max_rise_cm'] for r in rows] or [0]))
