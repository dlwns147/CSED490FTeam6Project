# E-0042 runner: one LIBERO-Plus cell, some initial states, some arms. The physics is always the perturbed cell's; an arm only chooses the picture.
#   run_cell.py CELL --inits 0,1 --arms PP,PC,CP,CC --seed 5000 --out-dir DIR --dev cuda:4      (episode seed = --seed + init, as in E-0032)
# Arm XY: view X in FAR steps, view Y in NEAR steps (phases.py); P perturbed, C clean. Control loop of E-0032's base evaluation: a decision every
# 8 steps, its plan (16 actions, flow head, 4 Euler steps) starts 2 steps (100 ms) after its observation, entered at offset 2; 520 actions at most.
# --force 1: a phase change starts a new decision at that step (a decision still being computed is dropped; one due at that step is used first).
# --noise own: flow noise seeded by (episode seed, step of the observation), sensor corruption by (episode seed, step of the frame).
# --noise e32 --force 0: E-0032's streams (sanity 1). --native 1 (implied by e32 on Sensor cells): pictures of view P are the benchmark's own.
# Output per episode: OUT/c<cell>_i<init>_<arm>.npz (per-step log in full precision, decisions, NEAR entries with both frames in both views and the
# simulator state) and .json (outcome and summary), written atomically; an existing json is skipped.
import os, sys, json, time, argparse, numpy as np
C = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, C)  # p5 copy of p4/cc/run_cell.py (only the lines marked p5 differ)
p = argparse.ArgumentParser(); p.add_argument('cell', type=int); p.add_argument('--inits', default='0,1'); p.add_argument('--arms', default='PP,PC,CP,CC'); p.add_argument('--seed', type=int, default=5000); p.add_argument('--out-dir', required=True); p.add_argument('--dev', default='cuda:4')
p.add_argument('--force', type=int, default=1); p.add_argument('--noise', default='own', choices=['own', 'e32']); p.add_argument('--mode', default='region', choices=['region', 'centre']); p.add_argument('--near-pix', type=int, default=1); p.add_argument('--lock-check', type=int, default=1); A = p.parse_args()
PANEL = json.load(open(C + '/panel.json')); INITS = [int(x) for x in A.inits.split(',')]
# p5: development cells of p4; the registered-unit refusal is off as in p4's runs
if any(i in PANEL['inits'] for i in INITS) and A.cell in PANEL['cells'] and False: sys.exit('registered cell and initial state: refused before prereg.lock exists')
import torch; torch.set_num_threads(int(os.environ.get('OMP_NUM_THREADS', 1))); torch.cuda.set_device(int(A.dev.split(':')[1]))
from scene import Scene, CAMS, corrupt; from policy import Head, observation; from phases import Phase
E, D, H, MAXS = 8, 2, 16, 520; T0 = time.time(); os.makedirs(A.out_dir, exist_ok=True)
todo = [(i, a) for i in INITS for a in A.arms.split(',') if not os.path.exists(f'{A.out_dir}/c{A.cell}_i{i}_{a}.json')]
if not todo: print('nothing to do'); sys.exit(0)
S = Scene(A.cell); P = Head(S.desc, A.dev); print('loaded', S.name, round(time.time() - T0, 1), 's', flush=True)
rstate = lambda raw: (np.array(raw['robot0_eef_pos']), np.array(raw['robot0_eef_quat']), np.array(raw['robot0_gripper_qpos']))
def episode(init, arm):
    t0 = time.time(); seed = A.seed + init; native = A.noise == 'e32' and S.sev > 0; torch.manual_seed(seed); np.random.seed(seed)
    raw = S.reset(init, seed, native=native); tr = time.time() - t0; S.nrend = 0; OB = {0: (raw, rstate(raw))}; fs = lambda k: (seed * 1009 + k) % 2 ** 32; phys = dict(S.physdiff); z0 = None
    PC_ = {}
    WANT = set(json.load(open(os.environ['P5STEPS']))['steps'].get(f'{A.cell}:{init}:{arm}', [])) if 'P5STEPS' in os.environ else set(); FR = {}  # p5: pictures (view P or C of the arm's first letter, both cameras) of the listed steps, drawn from the snapshot like the policy's own
    def pic(t, v):  # each picture is drawn (and corrupted) once
        if v == 'P' and native: return {c: OB[t][0][c + '_image'] for c in CAMS}
        if (t, v) not in PC_: [PC_.pop(k) for k in list(PC_) if k[0] < t - 1]; PC_[t, v] = S.draw(t, v, fs(t))
        return PC_[t, v]
    log = {k: [] for k in ('near', 'view', 'hand', 'handR', 'fing', 'opos', 'oquat', 'touch', 'held', 'pred', 'dpos', 'dax', 'dhalf', 'fpos', 'fdone', 'joint', 'act', 'plan_t', 'forced')}; cause = []; dec = []; NE = []; PH = Phase(A.mode)
    plan = None; t_plan = 0; pend = None; nxt = 0; t = acts = holds = nf = nd = 0; done = ok = False; last = None
    while acts < MAXS and not done:
        if t in WANT and t not in FR: FR[t] = np.stack([pic(t, arm[0])[c] for c in CAMS])
        st = S.state(); near, cs = PH(st['hand'][:2], st['opening'], st['objs'], st['fixt']); v = arm[1] if near else arm[0]; forced = False
        if last is not None and near != last and A.force:
            forced = True; nf += 1; nxt = t
            if pend is not None and t != pend[0] + D: pend = None; nd += 1
        if near and not last:  # NEAR entry: what the probes need
            k0 = max(t - 1, 0); e = dict(t=t, cause=cs, qpos=S.R.sim.data.qpos.copy(), qvel=S.R.sim.data.qvel.copy(), time=float(S.R.sim.data.time), ctrl=S.R.sim.data.ctrl.copy(), body_pos=S.R.sim.model.body_pos.copy(), body_quat=S.R.sim.model.body_quat.copy(), hand=st['hand'].copy(), rs1=np.concatenate(OB[t][1]), rs0=np.concatenate(OB[k0][1]), qpos_pic1=np.array(S.snap[t][0].qpos), qpos_pic0=np.array(S.snap[k0][0].qpos))
            if A.near_pix: e['pix'] = np.stack([[[pic(k, vv)[c] for c in CAMS] for k in (t, k0)] for vv in 'PC'])  # view (P, C), frame (now, previous), camera
            NE.append(e)
        last = near
        for _ in range(2):
            if pend is None and t >= nxt:
                k0 = max(t - 1, 0); pend = (t, observation(pic(t, v), OB[t][1]), observation(pic(k0, v), OB[k0][1])); dec.append((t, int(near), 'PC'.index(v), int(forced)))
            if pend is not None and t == pend[0] + D:
                plan = P.plan(pend[1], pend[2], seed=(seed * 100003 + pend[0]) if A.noise == 'own' else None); t_plan = pend[0]; nxt = t if forced else t + min(E, H - D) - D; pend = None
        i = t - t_plan
        if plan is not None and i < H: act = plan[i].astype(np.float64); grip = float(act[6]); acts += 1
        else: act = np.array([0, 0, 0, 0, 0, 0, grip if plan is not None else -1.0]); holds += 1
        for k, x in dict(near=near, view='PC'.index(v), hand=st['hand'], handR=st['handq'], fing=st['fing'], opos=[o['pos'] for o in st['objs']], oquat=[o['quat'] for o in st['objs']], touch=[o['touch'] for o in st['objs']], held=[o['held'] for o in st['objs']], pred=[o['pred'] for o in st['objs']], dpos=[o['dpos'] for o in st['objs']], dax=[o['ax'] for o in st['objs']], dhalf=[o['half'] for o in st['objs']],
                         fpos=[f['pos'] for f in st['fixt']], fdone=[f['done'] for f in st['fixt']], joint=st['joint'], act=act, plan_t=t_plan, forced=forced).items(): log[k].append(x)
        cause.append(cs); raw, term = S.step(act); t += 1; OB[t] = (raw, rstate(raw)); OB.pop(t - 3, None); ok = bool(S.P.check_success()); done = term or ok
    end = S.state(); f = f'{A.out_dir}/c{A.cell}_i{init}_{arm}'; Z = {k: np.array(x) for k, x in log.items()}
    Z.update(cause=np.array(cause), dec=np.array(dec), end_opos=np.array([o['pos'] for o in end['objs']]), end_joint=end['joint'], end_hand=end['hand'], end_pred=np.array([o['pred'] for o in end['objs']] + [x['done'] for x in end['fixt']]))
    for k in (NE[0] if NE else {}): Z['ne_' + k] = np.array([e[k] for e in NE])
    if FR: np.savez_compressed(f + '_frames.npz', steps=np.array(sorted(FR)), pix=np.stack([FR[k] for k in sorted(FR)]))  # p5
    np.savez_compressed(f + '.tmp.npz', **Z); os.replace(f + '.tmp.npz', f + '.npz')
    J = dict(cell=A.cell, name=S.name, base=S.base, desc=S.desc, init=init, seed=seed, arm=arm, ok=ok, t=t, acts=acts, holds=holds, n_dec=len(dec), n_forced=nf, n_dropped=nd, n_near_entry=len(NE), near_steps=int(Z['near'].sum()), objs=[o['name'] for o in S.ob], dests=[o['dest'] for o in S.ob], fixt=[x['name'] for x in S.fx], goals=S.goals, sev=S.sev, mode=A.mode, force=A.force, noise=A.noise, physdiff=phys, nrend=S.nrend, s=round(time.time() - t0, 1), s_reset=round(tr, 1), torch=torch.__version__, gpu=torch.cuda.get_device_name())
    json.dump(J, open(f + '.json.tmp', 'w'), default=str); os.replace(f + '.json.tmp', f + '.json'); print('done', A.cell, init, arm, 'steps', t, 'near', J['near_steps'], 'entries', len(NE), 'forced', nf, 'renders', S.nrend, 's', J['s'], 'reset', J['s_reset'], flush=True)
for i, a in todo: episode(i, a)
print('CELL DONE', A.cell, round(time.time() - T0, 1), 's', flush=True)
