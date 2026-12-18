# E-0041 scripted gate tests (no policy). Usage: scripted.py MODE TASK OUT.json [--v 10] [--inits 31,32,33,34] [--belt stage|old] [--frames DIR]
# MODE drop : bowl released by script 1 cm above its rest height on the moving plate, at rest in the world, offset drawn uniformly in a disc of
#             radius --rmax; then 10 s of plate motion with the arm away. (g1; with --rmin/--rmax also the near misses of g3)
#      hand : bowl put into the gripper by script, carried above the moving plate, lowered, released, hand retreats; then 10 s of motion (g1, g2, g3)
#      press: the bowl rests on the moving plate and the closed hand presses it down for 3 s; then the hand pushes the plate sideways, along and across (g2)
# Every env step is logged (cols below). Deterministic given the seed (41000+100*task+init, trial k).
import sys, os, json, argparse, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import mfam as MF, recv as RV
p = argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('task', type=int); p.add_argument('out'); p.add_argument('--v', type=float, default=10); p.add_argument('--inits', default='31,32,33,34'); p.add_argument('--n', type=int, default=3)
p.add_argument('--belt', default='stage'); p.add_argument('--frames', default=''); p.add_argument('--rmin', type=float, default=0.0); p.add_argument('--rmax', type=float, default=0.03); p.add_argument('--ranges', default=''); p.add_argument('--steps', type=int, default=200); p.add_argument('--nooverlap', type=int, default=0, help='drop: raise the start until the bowl touches nothing (beyond 3.5 cm off centre, 1 cm up overlaps the raised plate rim and the overlap throws the bowl)'); p.add_argument('--snaps', default='', help='directory: save the simulator state at each release (revision 1)'); p.add_argument('--tag', default=''); p.add_argument('--end', default='free', help='hand mode: free = release and retreat; held = never release; stay = open but do not retreat'); p.add_argument('--seed_off', type=int, default=0); A = p.parse_args()
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
cfg = LiberoEnv(task='libero_spatial', task_ids=[A.task], observation_height=256, observation_width=256); env = make_env(cfg, n_envs=1)['libero_spatial'][A.task]
w = env.envs[0]; R = w._env.env; R.horizon = 10 ** 8; name, rn = R.obj_of_interest[0], R.obj_of_interest[1]; C = MF.Contacts(R, name, rn)
S = RV.Stay(R, w, name, rn, 20, 0.03, C) if A.snaps else RV.Rest(R, w, name, rn, 20, 0.03, C); S.latch = False; S.cams = ('agentview', 'sideview') if A.frames else ()
eef = lambda: R.sim.data.site_xpos[R.robots[0].eef_site_id].copy(); bb, pb = R.obj_body_id[name], R.obj_body_id[rn]
COLS = 't,cmd_off,cmd_v,act_off,px,py,pz,bx,by,bz,upz,ex,ey,ez,grip,opening,err,err_lat,pen,vb_max,vrel_max,vrel_step,f_handplate,f_bowlplate,c_bp,c_bg,c_bt,c_pg,c_po,rest,run,goal,n_bp'.split(',')
out = dict(args=vars(A), cols=COLS, rows=[])
RNG = json.load(open(A.ranges))['tasks'][str(A.task)] if A.ranges else {}
for init in [int(x) for x in A.inits.split(',')]:
  for k in range(A.n):
    seed = 41000 + 100 * A.task + init; rg = np.random.RandomState(seed * 10 + k + 100000 * A.seed_off); w.init_state_id = init; env.reset(seed=[seed]); noop = np.zeros((1, 7)); noop[0, 6] = -1.0
    for _ in range(10): env.step(noop)
    C.build(); d = R.sim.data; m = R.sim.model
    qa = m.get_joint_qpos_addr(R.get_object(name).joints[-1])[0]; va = m.get_joint_qvel_addr(R.get_object(name).joints[-1])[0]
    lo, hi = next(((q['lo'], q['hi']) for q in RNG.get('per_init', []) if q['init'] == init), (-0.05, 0.10)); lo0 = lo
    z0 = float(d.body_xpos[bb][2])
    if A.belt == 'stage': ST = RV.Stage(R, C, name, rn, A.v, lo, hi, np.random.RandomState(seed * 1000 + k + 41))
    else:  # E-0038 M1 belt, for the cause check only: the Stage object just measures
        MF.make_carriage(R, pb, C.G['plate'], C.G['table']); pa = m.get_joint_qpos_addr(R.get_object(rn).joints[-1])[0]; pv = m.get_joint_qvel_addr(R.get_object(rn).joints[-1])[0]
        OB = MF.Belt(R, pa, pv, 1, A.v, lo, hi, 1.0, 0.05, np.random.RandomState(seed * 1000 + k + 41), carriage=True, bid=pb)
        class Meas(RV.Stage):
            def substep(s):
                x = R.sim.data.xfrc_applied[s.bid].copy(); RV.Stage.substep(s); R.sim.data.xfrc_applied[s.bid] = x
            def command(s): s.off += s.u * s.dts
        ST = Meas(R, C, name, rn, A.v, lo, hi, np.random.RandomState(0)); ST.p0 = OB.q0[:3].copy()
    S.reset(z0, ST); L = []; grip = -1.0
    def step(a, rec=True):
        ST.draw()
        if A.belt != 'stage': o0 = OB.off; ST.u = OB.step(True); ST.off = o0
        S.cmd = float(a[6]); env.step(np.asarray(a, dtype=np.float64)[None]); g = ST.S; f = S.C.flags(); pp, bp, e = d_().body_xpos[pb], d_().body_xpos[bb], eef()
        upz = float((d_().body_xmat[bb].reshape(3, 3) @ S.up0)[2])
        L.append([len(L), ST.off, ST.u, pp[1] - ST.p0[1], *pp, *bp, upz, *e, a[6], S.opening(), g['err'], g['lat'], g['pen'], g['vb'], g['vr'], ST.vmean(), g['fg'], g['fb'], *[int(f[x]) for x in ('bp', 'bg', 'bt', 'pg', 'po')], int(S.rest), S.run, int(S.goal), g['nbp']])
    d_ = lambda: R.sim.data
    def goto(tgt, g, tol=0.004, n=60, track=False):
        """Servo the hand to tgt (world), or to plate + tgt if track."""
        for _ in range(n):
            t = tgt + (d_().body_xpos[pb] if track else 0); er = t - eef(); a = np.zeros(7); a[:3] = er * 25; a[1] += ST.u * 0.05 / 0.0127 if track else 0; a[:3] = np.clip(a[:3], -1, 1); a[6] = g; step(a)
            if np.linalg.norm(er) < tol: return True
        return False
    for _ in range(int(rg.randint(5, 40))): step(noop[0])  # random phase of the motion
    rec = dict(init=init, k=k, seed=seed, rng=[lo, hi], ev={})
    if A.mode in ('drop', 'press'):
        r = np.sqrt(rg.uniform(A.rmin ** 2, A.rmax ** 2)); th = rg.uniform(0, 2 * np.pi); q = d_().qpos[qa:qa + 7].copy()
        q[:3] = d_().body_xpos[pb] + np.array([r * np.cos(th), r * np.sin(th), 0.01]) + (q[:3] - d_().body_xpos[bb]); d_().qpos[qa:qa + 7] = q; d_().qvel[va:va + 6] = 0; R.sim.forward()
        while A.nooverlap and (C.__setattr__('ts', None) or C.flags()['bp']): d_().qpos[qa + 2] += 0.002; R.sim.forward()
        S.lifted = S.held = True; rec['off'] = [float(r), float(th)]; rec['ev']['rel'] = len(L)
        if A.mode == 'drop':
            for _ in range(A.steps): step(noop[0])
        else:
            for _ in range(20): step(noop[0])
            h = np.array([0, 0, 0.12]); goto(h, 1.0, track=True, n=80); rec['ev']['press'] = len(L)
            for _ in range(60): goto(np.array([0, 0, 0.0]), 1.0, track=True, n=1)      # hand pushes the bowl down onto the plate (goal 5 cm below per step at most)
            goto(np.array([0, 0, 0.15]), 1.0, track=True, n=40); rec['ev']['off'] = len(L)
            for ax, sg in ((0, 1), (1, 1), (1, -1)):                                     # sideways pushes against the plate rim, in the world frame
                side = np.zeros(3); side[ax] = -sg * 0.14
                goto(side + [0, 0, 0.12], 1.0, track=True, n=60); goto(side + [0, 0, 0.012], 1.0, track=True, n=40); rec['ev'][f'push{ax}{sg}'] = len(L)
                for _ in range(30): a = np.zeros(7); a[ax] = sg; a[6] = 1.0; step(a)
                goto(np.array([*(eef()[:2] - d_().body_xpos[pb][:2]), 0.15]), 1.0, track=True, n=30)
    else:
        gr = [g for g in C.G['bowl'] if m.geom_contype[g] or m.geom_conaffinity[g]]; X = np.array([d_().geom_xpos[g] - d_().body_xpos[bb] for g in gr]); top = X[:, 2] > X[:, 2].max() - 0.008; rr = float(np.linalg.norm(X[top][:, :2], axis=1).mean()); zt = float(X[top][:, 2].mean())
        goto(d_().body_xpos[pb] + [0, 0.05, 0.20], -1.0, n=80)
        q = d_().qpos[qa:qa + 7].copy(); doff = q[:3] - d_().body_xpos[bb]; rel = np.array([0, -rr, -zt - 0.002])
        for j in range(12):  # bowl held by script between the fingers while they close
            d_().qpos[qa:qa + 3] = eef() + rel + doff; d_().qpos[qa + 3:qa + 7] = q[3:7]; d_().qvel[va:va + 6] = 0; R.sim.forward(); step(np.array([0, 0, 0, 0, 0, 0, 1.0]))
        rec['ev']['grasp'] = len(L); r = np.sqrt(rg.uniform(A.rmin ** 2, A.rmax ** 2)); th = rg.uniform(0, 2 * np.pi); o = np.array([r * np.cos(th), r * np.sin(th), 0.0]); rec['off'] = [float(r), float(th)]
        for _ in range(5): step(np.array([0, 0, 0, 0, 0, 0, 1.0]))
        bo = lambda: eef() - d_().body_xpos[bb]
        goto(o + bo() + [0, 0, 0.08], 1.0, track=True, n=80); 
        for _ in range(100):  # run 2: lower until the bowl body is < 1.0 cm above the plate body (it rests at about 0.5 cm); run 1 stopped on the hand pose and let go from up to 2.1 cm
            h = d_().body_xpos[bb][2] - d_().body_xpos[pb][2]
            if h < 0.010: break
            t = o + bo() + [0, 0, 0.008]; goto(t, 1.0, track=True, n=1)
        rec['rel_h'] = float(h); rec['ev']['rel'] = len(L); rec['held_at_release'] = int(C.flags()['grasp2'])
        if A.end == 'held':
            for _ in range(60): a = np.zeros(7); a[6] = 1.0; a[1] = np.clip(ST.u * 0.05 / 0.0127, -1, 1); step(a)
        for j in range(60 if A.end == 'stay' else 0 if A.end == 'held' else 8): a = np.zeros(7); a[6] = -1.0; a[1] = np.clip(ST.u * 0.05 / 0.0127, -1, 1); step(a)   # open while co-moving with the plate
        e0 = eef(); A.end == 'free' and goto(e0 - d_().body_xpos[pb] + [0, 0, 0.12], -1.0, track=True, n=40); rec['ev']['clear'] = len(L)
        for _ in range(A.steps if A.end == 'free' else 0): step(noop[0])
    rec.update(ok=bool(S.ok), t_ok=S.t_ok, run_end=S.run, why={a: bool(b) for a, b in S.f.items()}, nrev=ST.nrev, log=[[round(float(x), 5) for x in l] for l in L]); out['rows'].append(rec)
    if A.snaps:
        import pickle; os.makedirs(A.snaps, exist_ok=True); pickle.dump(dict(task=A.task, init=init, seed=seed, src=f'{A.tag}_{A.mode}_{A.end}', trial=k, snaps=S.snaps), open(f'{A.snaps}/{A.tag}_{A.mode}_{A.end}_t{A.task}_i{init}_k{k}.pkl', 'wb'))
    if A.frames: os.makedirs(A.frames, exist_ok=True); np.savez_compressed(f'{A.frames}/{A.mode}_t{A.task}_i{init}_k{k}_{A.seed_off}_{A.end}.npz', fr=np.stack([x[1] for x in S.fr]), t=np.array([x[0] for x in S.fr]), run=S.run, ok=S.ok)
    a = np.array(L); r0 = rec['ev'].get('rel', 0); print(A.mode, A.task, init, k, 'off', round(rec['off'][0], 3), 'ok', S.ok, 'run', S.run, {a_: int(b) for a_, b in S.f.items()}, 'n', len(a), 'err max', round(a[:, 16].max() * 1e3, 2), 'pen', round(a[r0:, 18].max() * 1e3, 2), 'vb', round(a[r0:, 19].max(), 3), 'vrel end', round(a[-100:, 21].max(), 4), 'fhand', round(a[:, 22].max(), 1), rec['ev'], flush=True)
    ST.detach()
    json.dump(out, open(A.out + '.tmp', 'w')); os.replace(A.out + '.tmp', A.out)
env.close()
