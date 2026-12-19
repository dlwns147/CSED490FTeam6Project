# E-0058 p9 part 1 (reach test; copy of p8_script.py + --static X: the plate is held still X metres out along the drawn direction for the whole trial, the hand carries the bowl to it and lets go; success = bowl still on the plate after the tail). Original header: E-0058 p8 part 1: the scripted placement (E-0043 scripted.py 'hand' mode: the script carries the bowl, lowers it onto the plate and lets go; no policy) on the one-pass plate.
# Usage: p8_script.py OUT.json PATHS.json TASK INITS [--hover STEPS_LIST] [--noMiss]
#  PATHS.json: per (task, init): angles (free directions), E (exit offset m), F (far offset m), wait (env steps after the lift flag), t_leave (s after the lift flag).
#  For every start and each hover (extra steps the hand waits above the plate before lowering) the script runs with each free angle; records success (3 s stay containing the reversal), miss, release time,
#  plate follow error, plate-other contacts, other objects' displacement, bowl-on-plate through the reversal, and the plate's offset after the miss (second chance).
import sys, os, json, argparse, numpy as np
import mfam as MF, recv58_p8 as RV
p = argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('paths'); p.add_argument('task', type=int); p.add_argument('inits'); p.add_argument('--hover', default='0'); p.add_argument('--nomiss', type=int, default=0); p.add_argument('--v', type=float, default=10); p.add_argument('--rmax', type=float, default=0.02); p.add_argument('--tail', type=int, default=400); p.add_argument('--nang', type=int, default=0); p.add_argument('--ai', type=int, default=-1); p.add_argument('--static', type=float, default=-1)
A = p.parse_args()
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
cfg = LiberoEnv(task='libero_spatial', task_ids=[A.task], observation_height=256, observation_width=256); env = make_env(cfg, n_envs=1)['libero_spatial'][A.task]
w = env.envs[0]; R = w._env.env; R.horizon = 10 ** 8; name, rn = R.obj_of_interest[0], R.obj_of_interest[1]; C = MF.Contacts(R, name, rn)
PATHS = {(q['task'], q['init']): q for q in json.load(open(A.paths))}
eef = lambda: R.sim.data.site_xpos[R.robots[0].eef_site_id].copy(); bb, pb = R.obj_body_id[name], R.obj_body_id[rn]; d_ = lambda: R.sim.data
out = dict(args=vars(A), rows=[])
for init in [int(x) for x in A.inits.split(',')]:
  P = PATHS[(A.task, init)]
  for hover in [int(x) for x in A.hover.split(',')]:
    for ai, ang in enumerate(P['angles']):
        if A.ai >= 0 and ai != A.ai: continue
        if A.nang and ai not in sorted(set([0, len(P['angles']) // 2, len(P['angles']) - 1])): continue
        seed = 41000 + 100 * A.task + init; rg = np.random.RandomState(seed * 10 + ai); w.init_state_id = init; env.reset(seed=[43000 + 100 * A.task + init]); noop = np.zeros((1, 7)); noop[0, 6] = -1.0
        for _ in range(10): env.step(noop)
        C.build(); d = R.sim.data; m = R.sim.model
        qa = m.get_joint_qpos_addr(R.get_object(name).joints[-1])[0]; va = m.get_joint_qvel_addr(R.get_object(name).joints[-1])[0]; z0 = float(d.body_xpos[bb][2])
        S = RV.StayP(R, w, name, rn, 20, 0.03, C, W=3, after=0); S.latch = False
        ST = RV.PassStage(R, C, name, rn, A.v, -0.05, 0.05, np.random.RandomState(seed * 1000 + 41), ctl=S, wait=P['wait'], exit_off=P['E'], far_off=P['F'], angle=ang); S.reset(z0, ST)
        if A.static >= 0: ST.wait = 10 ** 9; ST.off = float(A.static); ST.dir = 1
        if A.nomiss: ST.out = lambda margin=0.03: False
        ref = {k: d.body_xpos[b].copy() for k, b in R.obj_body_id.items() if b not in (bb, pb)}; L = []; rec = dict(init=init, angle=ang, ai=ai, hover=hover, E=P['E'], F=P['F'], wait=P['wait'], t_leave=P['t_leave']); ev = {}; pomax = [0]; ERR = [0.0]
        def step(a):
            ST.draw(); S.cmd = float(a[6]); env.step(np.asarray(a, dtype=np.float64)[None]); g = ST.S; f = C.flags(); pp, bp, e = d_().body_xpos[pb], d_().body_xpos[bb], eef()
            pomax[0] += int(f['po']); ERR[0] = max(ERR[0], g['err'])
            if f['po'] and 'po_first' not in rec:
                dd = d_(); mm = R.sim.model; nm = set()
                for ci in range(dd.ncon):
                    c_ = dd.contact[ci]; a_, b_ = int(c_.geom1), int(c_.geom2)
                    for x_, y_ in ((a_, b_), (b_, a_)):
                        if x_ in C.G['plate'] and y_ in C.G['other']: nm.add(mm.body_id2name(int(mm.geom_bodyid[y_])))
                rec['po_first'] = dict(step=len(L), off=float(ST.off), phase=ST.phase, names=sorted(nm), eef=[round(float(x_), 3) for x_ in eef()], lifted=bool(S.lifted))
            L.append([len(L), ST.off, ST.u, *pp, *bp, *e, int(S.ws is not None), S.run, int(f['bp']), int(f['bg']), int(f['po']), g['err'], g['lat'], ST.phase, int(S.miss), int(S.ok)])
        def goto(tgt, g, tol=0.004, n=60, track=False):
            for _ in range(n):
                t = tgt + (d_().body_xpos[pb] if track else 0); er = t - eef(); a = np.zeros(7); a[:3] = er * 25; a[:2] += ST.u * ST.nv[:2] * 0.05 / 0.0127 if track else 0; a[:3] = np.clip(a[:3], -1, 1); a[6] = g; step(a)
                if S.miss or S.ok: return True
                if np.linalg.norm(er) < tol: return True
            return False
        for _ in range(5): step(noop[0])
        gr = [g for g in C.G['bowl'] if m.geom_contype[g] or m.geom_conaffinity[g]]; X = np.array([d_().geom_xpos[g] - d_().body_xpos[bb] for g in gr]); top = X[:, 2] > X[:, 2].max() - 0.008; rr = float(np.linalg.norm(X[top][:, :2], axis=1).mean()); zt = float(X[top][:, 2].mean())
        goto(d_().body_xpos[pb] + [0, 0.05, 0.20], -1.0, n=80)
        q = d_().qpos[qa:qa + 7].copy(); doff = q[:3] - d_().body_xpos[bb]; rel = np.array([0, -rr, -zt - 0.002])
        for j in range(12): d_().qpos[qa:qa + 3] = eef() + rel + doff; d_().qpos[qa + 3:qa + 7] = q[3:7]; d_().qvel[va:va + 6] = 0; R.sim.forward(); step(np.array([0, 0, 0, 0, 0, 0, 1.0]))
        # lift: raise the held bowl 4 cm (the lift flag starts the plate's wait) - same as the policy's lift event
        for _ in range(30):
            if S.lifted: break
            goto(eef() * 0 + np.array([*eef()[:2], eef()[2] + 0.03]), 1.0, n=1)
        ev['lift'] = len(L) if S.lifted else None; ev['t_lift'] = S.t_lifted
        r = np.sqrt(rg.uniform(0, A.rmax ** 2)); th = rg.uniform(0, 2 * np.pi); o = np.array([r * np.cos(th), r * np.sin(th), 0.0]); bo = lambda: eef() - d_().body_xpos[bb]
        goto(o + bo() + [0, 0, 0.08], 1.0, track=True, n=80)
        for _ in range(hover):
            if S.miss or S.ok: break
            goto(o + bo() + [0, 0, 0.08], 1.0, track=True, n=1)
        for _ in range(100):
            if S.miss or S.ok: break
            h = d_().body_xpos[bb][2] - d_().body_xpos[pb][2]
            if h < 0.010: break
            goto(o + bo() + [0, 0, 0.008], 1.0, track=True, n=1)
        ev['rel'] = len(L); rec['rel_off'] = float(ST.off)
        for _ in range(8):  # open while co-moving with the plate, then withdraw the hand upwards (E-0043 end 'free')
            if S.miss or S.ok: break
            a = np.zeros(7); a[6] = -1.0; a[:2] = np.clip(ST.u * ST.nv[:2] * 0.05 / 0.0127, -1, 1); step(a)
        e0 = eef(); not (S.miss or S.ok) and goto(e0 - d_().body_xpos[pb] + [0, 0, 0.12], -1.0, track=True, n=40)
        for _ in range(A.tail):  # arm away, plate keeps running until success / miss / tail
            if S.miss or S.ok: break
            a = np.zeros(7); a[6] = -1.0; step(a)
        La = np.array(L); mv = max((float(np.linalg.norm(d_().body_xpos[b] - ref[k])) for k, b in R.obj_body_id.items() if k in ref), default=0.0)
        rec.update(static=A.static, bowl_plate_xy_end=float(np.hypot(*(La[-1, 6:8] - La[-1, 3:5]))), bowl_dz_end=float(La[-1, 8] - La[-1, 5]), eef_end=[round(float(x_), 3) for x_ in eef()], plate_end=[round(float(x_), 3) for x_ in d_().body_xpos[pb]], ok=bool(S.ok), miss=bool(S.miss), t_miss=S.t_miss, t_ok=S.t_ok, ev=ev, n=len(L), err_max=float(ERR[0]), po_steps=int(pomax[0]), other_moved_max=mv, nrev=ST.nrev, n_full=len(ST.full), t_exit=ST.t_exit, t_go=ST.t_go, t_lift_sub=ST.t_lift_sub,
                   off_max=float(La[:, 1].max()) if len(La) else None, off_end=float(La[-1, 1]), lat_max=float(La[:, 18].max()), breaks=S.breaks[-3:], acc={str(k): v for k, v in S.acc.items()}, bowl_on_at_end=int(La[-1, 14]) if len(La) else None, off_trace=[round(float(x), 3) for x in La[::10, 1]], dist_bowl_plate_end=float(np.hypot(*(La[-1, 6:8] - La[-1, 3:5]))) if len(La) else None, bowl_plate_dist_trace=[round(float(np.hypot(*(r_[6:8] - r_[3:5]))), 3) for r_ in La[::10]], plate_other_steps=int(La[:, 16].sum()) if len(La) else None)
        out['rows'].append(rec); print(A.task, init, ang, 'hover', hover, 'ok', S.ok, 'miss', S.miss, 'rel_t', ev['rel'], 'lift', ev['lift'], 'err', round(ERR[0], 4), 'po', pomax[0], 'moved', round(mv, 3), flush=True)
        ST.detach()
        json.dump(out, open(A.out + '.tmp', 'w')); os.replace(A.out + '.tmp', A.out)
env.close()
