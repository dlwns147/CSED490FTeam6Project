# E-0041 revision 1: continue recorded states with the arm withdrawn (put at its home pose, gripper open, at rest) and the plate motion running on. No rendering.
# For every saved state: run the real check (recv.Stay) on the continuation, and log plate / table contact per step. Usage: continue.py TASK OUT.json SNAPDIR... ; state files of other tasks are skipped.
import sys, os, json, glob, pickle, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import mfam as MF, recv as RV
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
T, OUT = int(sys.argv[1]), sys.argv[2]; SH = int(os.environ.get('E41_SHARD', 0));  # shard = init parity
P = [(os.path.basename(D.rstrip('/')), p, pickle.load(open(p, 'rb'))) for D in sys.argv[3:] for p in sorted(glob.glob(D + '/*.pkl'))]; P = sorted((x for x in P if x[2]['task'] == T and (x[2]['init'] % 2 == SH)), key=lambda x: x[2]['init'])
cfg = LiberoEnv(task='libero_spatial', task_ids=[T], observation_height=64, observation_width=64); env = make_env(cfg, n_envs=1)['libero_spatial'][T]; w = env.envs[0]; R = w._env.env; R.horizon = 10 ** 8
name, rn = R.obj_of_interest[:2]; C = MF.Contacts(R, name, rn); S = RV.Stay(R, w, name, rn, 20, 0.03, C); S.latch = False; noop = np.zeros(7); noop[6] = -1.0; N = 220 if os.environ.get('E43_ACC') else 420; out = []; cur = None
def step():
    S.st.draw(); R.timestep += 1
    for i in range(int(round(R.control_timestep / R.model_timestep))): R.sim.forward(); R._pre_action(noop, i == 0); R.sim.step()  # = robosuite's env.step without the cameras
    R.sim.forward(); S.check()
for d, p, f in P:
    for j, z in enumerate(f['snaps']):
        if z['mot'][4] == 0 or (z['kind'] != 'acc3' if os.environ.get('E43_ACC') else f['src'][:2] not in ('OU', 'TV') and z['kind'] != 'rel'): continue  # moving plate only; scripted: releases only
        R._e41 = None
        if cur != f['init']: S.reset(None); w.init_state_id = f['init']; env.reset(seed=[f['seed']]); cur = f['init']; C.build()
        m = z['mot']; g = RV.Stage(R, C, name, rn, m[4], m[5], m[6], np.random.RandomState(0)); q = z['qpos'].copy(); v = z['qvel'].copy(); rb = R.robots[0]
        q[np.asarray(rb._ref_joint_pos_indexes)] = np.asarray(rb.init_qpos)[:7]; v[np.asarray(rb._ref_joint_vel_indexes)] = 0; q[np.asarray(rb._ref_gripper_joint_pos_indexes)] = [0.04, -0.04]; v[np.asarray(rb._ref_gripper_joint_vel_indexes)] = 0
        dd = R.sim.data; dd.xfrc_applied[:] = 0; dd.qpos[:] = q; dd.qvel[:] = v; dd.qacc_warmstart[:] = z['warm']; R.sim.forward(); rb.controller.update(force=True); rb.controller.reset_goal()
        g.p0, g.q0 = z['p0'].copy(), z['q0'].copy(); g.off, g.u, g.a, g.sign = m[0], m[1], m[2], int(m[3]); g.last = int(m[7]) or None; st = list(g.rng.get_state()); st[1] = z['rk']; st[2] = z['rpos']; g.rng.set_state(tuple(st))
        S.reset(z['z0'], g); S.up0 = z['up0']; S.lifted = True
        for _ in range(N): step()
        L = np.array(S.log); ix = {c: i for i, c in enumerate(RV.COLS)}; on = (L[:, ix['n_bp']] > 0) & (L[:, ix['c_bt']] == 0); o = np.hypot(L[:, 7] - L[:, 4], L[:, 8] - L[:, 5])
        r = dict(dir=d, src=f['src'], file=os.path.basename(p)[:-4], task=T, init=f['init'], trial=f['trial'], snap=j, kind=z['kind'], k=z['k'], v=float(m[4]), off=round(z['off'], 4), tilt=round(z['tilt'], 2), on=''.join('1' if x else '0' for x in on), hand=int(L[:, ix['c_bg']].sum()), other=int((L[:, ix['only']] == 0).sum()),
                 acc={str(k): x for k, x in S.acc.items()}, off_t=[round(float(x), 4) for x in o[::10]], tilt_t=[round(float(x), 1) for x in np.degrees(np.arccos(np.clip(L[::10, ix['upz']], -1, 1)))], bowl=L[:, 7:10].round(5).tolist() if os.environ.get('E41_BOWL') else None)
        out.append(r); print(r['file'], r['kind'], 'off', r['off'], 'tilt', r['tilt'], 'acc', r['acc'], 'on steps', int(on.sum()), 'end', bool(on[-1]), flush=True)
    json.dump(out, open(OUT + '.tmp', 'w')); os.replace(OUT + '.tmp', OUT)
json.dump(out, open(OUT, 'w')); env.close()
