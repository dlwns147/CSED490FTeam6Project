# E-0038 sanity (c), scripted known answers for the custom success check on the moving plate (M1; mfam.Success / Belt, the runner's code path:
# per step flags -> belt step -> env.step(no-op, gripper open) -> the patched success check inside env.step). Arm at its home pose (no contact).
#  A  release onto the moving plate: bowl teleported 6 cm above the plate centre, provenance flag set (scripted lift), released -> expect success.
#  R  ride: same drop, success latch disabled (hold = 1e9): the bowl must rest on the moving plate (rest run) >= 60 steps (3 s); >= 9/10.
#  P  bumped onto the plate without a lift: bowl set on the plate surface at its settled height on the plate (rise < 3 cm) -> expect NOT.
#  S  pushed: bowl on the table in the plate's path, touching distance; the plate pushes it -> expect NOT.
#  B  beside: bowl on the table 6 cm outside the plate rim, off the belt axis -> expect NOT.
# (Held over / on the plate: tested in the runner with --m_test held, see sanity_c_held in report.)
# Usage: test_c.py RANGES.json OUT.json
import sys, json, numpy as np
sys.path.insert(0, '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/code'); import mfam as MF
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
RG = json.load(open(sys.argv[1])); TASKS = [int(t) for t in RG['tasks'] if int(t) not in RG['dropped']]
noop = np.zeros((1, 7)); noop[0, 6] = -1.0
out = dict(cases=[], tasks=TASKS)
def put(R, qa, va, xyz):
    R.sim.data.qpos[qa:qa + 3] = xyz; R.sim.data.qpos[qa + 3:qa + 7] = [1, 0, 0, 0] if False else R.sim.data.qpos[qa + 3:qa + 7]; R.sim.data.qvel[va:va + 6] = 0; R.sim.forward()
def run(env, R, S, B, C, n):
    """n steps; returns (ok, t_ok, max rest run, per-step plate speed list, bowl-plate xy offsets)."""
    global NBP; NBP = 0; mr = 0; sp = []; off = []; rb = R.obj_body_id[S.rname]; bb = R.obj_body_id[S.name]
    for k in range(n):
        p0 = R.sim.data.body_xpos[rb][:2].copy(); NBP += int(C.flags()['bp']); B.step(True)
        _, _, term, trunc, info = env.step(noop)
        if term[0]: return True, S.t_ok, max(mr, S.hold), sp, off
        sp.append(float(np.linalg.norm(R.sim.data.body_xpos[rb][:2] - p0)) / 0.05); off.append(float(np.linalg.norm(R.sim.data.body_xpos[bb][:2] - R.sim.data.body_xpos[rb][:2])))
        mr = max(mr, S.run)
    return S.ok, S.t_ok, mr, sp, off
envs = {}
def get(task):
    if task not in envs:
        cfg = LiberoEnv(task='libero_spatial', task_ids=[task], observation_height=256, observation_width=256); env = make_env(cfg, n_envs=1)['libero_spatial'][task]
        w = env.envs[0]; R = w._env.env; R.horizon = 10 ** 8; name, rn = R.obj_of_interest[0], R.obj_of_interest[1]
        C = MF.Contacts(R, name, rn); S = MF.Success(R, w, 'M1', name, rn, None, 20, 0.03, C); envs[task] = (env, w, R, C, S)
    return envs[task]
PLAN = sorted([(TASKS[i % len(TASKS)], case, i // len(TASKS) + 20, 777 + 10 * ci + i) for ci, case in enumerate('ARPSB') for i in range(10)])  # inits 20+ (not the run's 0-9); task-major so one env is open at a time
for task, case, init, trial in PLAN:
        for k_ in [k for k in envs if k != task]: envs.pop(k_)[0].close()  # one LIBERO env (EGL context) at a time
        env, w, R, C, S = get(task); w.init_state_id = init; env.reset(seed=[trial])
        for _ in range(10): env.step(noop)
        name, rn = S.name, S.rname; jb = R.get_object(name).joints[-1]; qa = R.sim.model.get_joint_qpos_addr(jb)[0]; va = R.sim.model.get_joint_qvel_addr(jb)[0]
        jp = R.get_object(rn).joints[-1]; pqa = R.sim.model.get_joint_qpos_addr(jp)[0]; pva = R.sim.model.get_joint_qvel_addr(jp)[0]
        C.build(); MF.make_carriage(R, R.obj_body_id[rn], C.G['plate'], C.G['table']); z0 = float(R.sim.data.body_xpos[R.obj_body_id[name]][2]); S.reset(z0); S.hold = 10 ** 9 if case == 'R' else 20
        pp = R.sim.data.body_xpos[R.obj_body_id[rn]].copy(); bq = R.sim.data.qpos[qa:qa + 3].copy(); boff = bq - R.sim.data.body_xpos[R.obj_body_id[name]]  # qpos vs body frame offset
        rg = RG['tasks'][str(task)]; B = MF.Belt(R, pqa, pva, 1, 10.0, rg['lo'], rg['hi'], 1.0, 0.05, np.random.RandomState(5000 + trial), carriage=True, bid=R.obj_body_id[rn])
        table_z = z0 if z0 < 0.90 else 0.898
        if case in ('A', 'R'): put(R, qa, va, [pp[0], pp[1], pp[2] + 0.06] + boff); S.lifted = True  # scripted lift-and-release (provenance given)
        elif case == 'P':  # set onto the plate with no lift: drop 6 cm onto the still (pinned) plate, settle 30 steps, then the rest height on the plate is its start height
            S.hold = 10 ** 9; put(R, qa, va, [pp[0], pp[1], pp[2] + 0.06] + boff)
            for _ in range(30): B.step(False); env.step(noop)
            S.hold = 20; zr = float(R.sim.data.body_xpos[R.obj_body_id[name]][2]); S.reset(zr)  # provenance cleared: rise counted from its rest on the plate
        elif case == 'S':  # on the table in the plate's path, 1 cm gap; the belt starts towards it (radii: max xy extent of the colliding geoms)
            m = R.sim.model
            def radius(G, c): return max(float(np.linalg.norm(R.sim.data.geom_xpos[g][:2] - c[:2])) + float(m.geom_rbound[g]) for g in G if m.geom_contype[g] or m.geom_conaffinity[g])
            bc = R.sim.data.body_xpos[R.obj_body_id[name]].copy(); brad = radius(C.G['bowl'], bc); rad = radius(C.G['plate'], pp)
            dsg = 1 if rg['hi'] >= 0.05 else -1; B.sign = dsg
            put(R, qa, va, [pp[0], pp[1] + dsg * (rad + brad + 0.01), table_z] + boff)
            for _ in range(5): B.step(False); env.step(noop)
            S.reset(float(R.sim.data.body_xpos[R.obj_body_id[name]][2]))
        elif case == 'B':
            put(R, qa, va, [pp[0] + 0.17, pp[1], table_z] + boff)
            for _ in range(5): B.step(False); env.step(noop)
            S.reset(float(R.sim.data.body_xpos[R.obj_body_id[name]][2]))
        C.ts = None
        ok, t_ok, mr, sp, off = run(env, R, S, B, C, 60 if case != 'R' else 80)
        rec = dict(case=case, task=task, init=init, ok=bool(ok), t_ok=t_ok, max_rest_run=int(mr), lifted=bool(S.lifted), n_goal=S.n_goal, plate_speed_med=round(float(np.median(sp)), 4) if sp else None,
                   bowl_plate_off_max=round(max(off), 4) if off else None, bp_contact_steps=NBP, rad=(round(rad, 4), round(brad, 4)) if case == 'S' else None)
        out['cases'].append(rec); print(rec, flush=True)
exp = dict(A=True, P=False, S=False, B=False)
summ = {c: dict(n=sum(1 for r in out['cases'] if r['case'] == c), ok=sum(r['ok'] for r in out['cases'] if r['case'] == c)) for c in 'ARPSB'}
summ['R']['ride3s'] = sum(r['max_rest_run'] >= 60 for r in out['cases'] if r['case'] == 'R')
out['summary'] = summ; out['pass'] = dict(A=summ['A']['ok'] == summ['A']['n'], P=summ['P']['ok'] == 0, S=summ['S']['ok'] == 0, B=summ['B']['ok'] == 0, R=summ['R']['ride3s'] >= 9)
json.dump(out, open(sys.argv[2], 'w'), indent=1); print('SUMMARY', summ, out['pass'])
