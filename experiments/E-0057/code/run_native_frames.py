# E-0057 native runner + frame saving (diagnosis only; the same episode code as run_native.py native-v1, plus FR: the pictures the policy saw at every 8th tick and a reference picture of the clean base scene at reset).
# E-0057 native runner (one harness, version native-v1). One episode = one manifest unit x one head, on the variant's own (native) environment, observation and reset.
# Control loop of E-0042 p4 (decision every E=8 steps, plan enters D=2 steps (100 ms) after its observation, NFE 4, 520 executed actions at most) with NO forced replans and no phase rule.
# Pictures: drawn from a physics snapshot of each step in the variant's own environment (benchmark render path, equals its own image; sanity.py checks), Sensor noise keyed by (episode seed, tick);
# flow noise keyed by (episode seed, decision tick). Both heads run the same unit one after the other from the same reset.
#   run_native.py --manifest dev_manifest.json --out-dir DIR --dev cuda:4 [--shard k --nshards n] [--heads incumbent,plain] [--only unitfile.json]
import os, sys, json, time, argparse, hashlib, socket, gc, re, numpy as np
C = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, C)
p = argparse.ArgumentParser(); p.add_argument('--manifest', required=True); p.add_argument('--out-dir', required=True); p.add_argument('--dev', default='cuda:4'); p.add_argument('--shard', type=int, default=0); p.add_argument('--nshards', type=int, default=1)
p.add_argument('--heads', default='incumbent,plain'); p.add_argument('--only', default=None, help='json list of unit ids to run'); p.add_argument('--limit', type=int, default=0); p.add_argument('--tag', default=''); p.add_argument('--maxs', type=int, default=520); A = p.parse_args()
W = os.path.abspath(C + '/..'); MAN = json.load(open(A.manifest)); UN = MAN['units']
# ---- guard: a verdict unit needs a valid prereg.lock (sha256 of prereg.md) ---------------------------------------------------------------------------------------------------------
if any(u['split'] == 'verdict' for u in UN):
    try: ok = open(W + '/prereg.lock').read().split()[0] == hashlib.sha256(open(W + '/prereg.md', 'rb').read()).hexdigest()
    except Exception: ok = False
    if not ok: sys.exit('REFUSED: verdict units need a valid prereg.lock (sha256 of prereg.md) next to code/')
HEADS = {'incumbent': 't2_l10_dagger3bcall.pt', 'plain': 't2_l10_p4_plain.pt'}; heads = A.heads.split(',')
CAT = {r['name']: r['id'] for r in json.load(open(W + '/catalog_raw.json'))}
import torch; torch.set_num_threads(int(os.environ.get('OMP_NUM_THREADS', 1))); torch.cuda.set_device(int(A.dev.split(':')[1]))
from scene57 import Scene, CAMS; from policy57 import Head, observation; from phases import Hold
E, D, H, MAXS = 8, 2, 16, A.maxs; os.makedirs(A.out_dir, exist_ok=True)
H5 = lambda s: hashlib.sha256(s.encode()).hexdigest()[:12]
CFG = dict(runner='native-v1', E=E, D=D, H=H, NFE=4, maxs=MAXS, force=0, noise='own')
def key(u, h): return f"{h}/{H5(u['unit'])}"
todo = [u for i, u in enumerate(UN) if i % A.nshards == A.shard]
if A.only: ids = set(json.load(open(A.only))); todo = [u for u in UN if u['unit'] in ids][A.shard::A.nshards]
todo.sort(key=lambda u: u['family'] != 'Sensor Noise')  # Sensor noise episodes are the slowest: first
if A.limit: todo = todo[:A.limit]
valid = lambda f: os.path.exists(f + '.json') and os.path.exists(f + '.npz') and json.load(open(f + '.json')).get('cfg') == CFG | dict(tag=A.tag)
todo = [(u, [h for h in heads if not valid(f'{A.out_dir}/{key(u, h)}')]) for u in todo]; todo = [(u, hs) for u, hs in todo if hs]
if not todo: print('nothing to do'); sys.exit(0)
for h in heads: os.makedirs(f'{A.out_dir}/{h}', exist_ok=True)
T0 = time.time(); HD = {h: Head(HEADS[h], A.dev) for h in heads}; print('heads loaded', round(time.time() - T0, 1), 's', flush=True)
RAN = dict(host=socket.gethostname(), gpu=torch.cuda.get_device_name(), cuda_runtime=torch.version.cuda, torch=torch.__version__, cuda_visible=os.environ.get('CUDA_VISIBLE_DEVICES'), device_arg=A.dev)
import mujoco; RAN['mujoco'] = mujoco.__version__; RAN['manifest_sha256'] = hashlib.sha256(open(A.manifest, 'rb').read()).hexdigest()
rstate = lambda raw: (np.array(raw['robot0_eef_pos']), np.array(raw['robot0_eef_quat']), np.array(raw['robot0_gripper_qpos']))
def episode(S, u, h):
    FR = {}; t0 = time.time(); P = HD[h]; seed = u['ep_seed']; torch.manual_seed(seed); np.random.seed(seed); ids = P.set_text(S.desc)
    raw = S.reset(u['init'], seed, native=False); tr = time.time() - t0; S.nrend = 0; OB = {0: (raw, rstate(raw))}; fs = lambda k: (seed * 1009 + k) % 2 ** 32; PC_ = {}
    def pic(t):
        if t not in PC_: [PC_.pop(k) for k in list(PC_) if k < t - 1]; PC_[t] = S.draw(t, 'P', fs(t))
        if t % 8 == 0 and t not in FR: FR[t] = {c: PC_[t][c].copy() for c in CAMS}
        return PC_[t]
    log = {k: [] for k in ('hand', 'handR', 'fing', 'opos', 'oquat', 'touch', 'held', 'pred', 'dpos', 'fpos', 'fdone', 'joint', 'act', 'plan_t', 'success')}; dec = []; plans = []; norms = []; first = None
    plan = None; t_plan = 0; pend = None; nxt = 0; t = acts = holds = 0; done = ok = False; term = False; grip = -1.0; hold_ticks = []
    while acts < MAXS and not done:
        st = S.state()
        for _ in range(2):
            if pend is None and t >= nxt:
                k0 = max(t - 1, 0); pend = (t, observation(pic(t), OB[t][1]), observation(pic(k0), OB[k0][1])); dec.append((t, 0))
            if pend is not None and t == pend[0] + D:
                plan, nr = P.plan(pend[1], pend[2], seed=seed * 100003 + pend[0]); t_plan = pend[0]; nxt = t + min(E, H - D) - D; dec[-1] = (dec[-1][0], t); plans.append(plan[:E].copy()); norms.append(nr); pend = None
                if first is None: first = plan.copy()
        i = t - t_plan
        if plan is not None and i < H: act = plan[i].astype(np.float64); grip = float(act[6]); acts += 1
        else: act = np.array([0, 0, 0, 0, 0, 0, grip if plan is not None else -1.0]); holds += 1; hold_ticks.append(t)
        for k, x in dict(hand=st['hand'], handR=st['handq'], fing=st['fing'], opos=[o['pos'] for o in st['objs']], oquat=[o['quat'] for o in st['objs']], touch=[o['touch'] for o in st['objs']], held=[o['held'] for o in st['objs']], pred=[o['pred'] for o in st['objs']], dpos=[o['dpos'] for o in st['objs']],
                         fpos=[f['pos'] for f in st['fixt']], fdone=[f['done'] for f in st['fixt']], joint=st['joint'], act=act, plan_t=t_plan).items(): log[k].append(x)
        raw, term = S.step(act); t += 1; OB[t] = (raw, rstate(raw)); OB.pop(t - 3, None); ok = bool(S.P.check_success()); log['success'].append(ok); done = term or ok
    end = S.state(); f = f'{A.out_dir}/{key(u, h)}'; Z = {k: np.array(x) for k, x in log.items()}
    Z.update(dec=np.array(dec), plans_committed=np.array(plans), flow_norms=np.array(norms), first_chunk=first if first is not None else np.zeros((0, 7)), end_opos=np.array([o['pos'] for o in end['objs']]), end_pred=np.array([o['pred'] for o in end['objs']] + [x['done'] for x in end['fixt']]))
    np.savez_compressed(f + '.tmp.npz', **Z); os.replace(f + '.tmp.npz', f + '.npz')
    code = 'success' if ok else ('cap_executed_actions' if acts >= MAXS else 'env_terminated_without_success' if term else 'other')
    J = dict(unit=u['unit'], head=h, ckpt=HEADS[h], cfg=CFG | dict(tag=A.tag), setting=u['setting'], family=u['family'], task=u['task'], name=u['name'], init=u['init'], ep_seed=seed, split=u['split'], instruction=S.desc, token_ids=ids, n_tokens=P.n_tokens, ok=ok, steps=t, acts=acts, hold_ticks=holds, warmup_ticks=10, n_dec=len(dec),
             dispatch=[d[1] for d in dec], obs_ticks=[d[0] for d in dec], plan_len=H, code=code, objs=[o['name'] for o in S.ob], fixt=[x['name'] for x in S.fx], sev=S.sev, nrend=S.nrend, s=round(time.time() - t0, 1), s_reset=round(tr, 1), ran_on=RAN)
    ks = sorted(FR); np.savez_compressed(f + '_frames.npz', ticks=np.array(ks), agentview=np.stack([FR[k][CAMS[0]] for k in ks]), wrist=np.stack([FR[k][CAMS[1]] for k in ks]))
    json.dump(J, open(f + '.json.tmp', 'w'), default=str); os.replace(f + '.json.tmp', f + '.json'); return J
for n, (u, hs) in enumerate(todo):
    for attempt in range(2):  # an infrastructure failure gets one identical retry
        try:
            if u['setting'] == 'perturbed':  # reference picture: the clean base scene of this variant with the same init and seed
                base = [r for r in json.load(open(W + '/catalog_raw.json')) if r['name'] == u['name']][0]['base_raw']; STD = {x['name']: x['lang'] for x in json.load(open(W + '/std_ref.json'))}; R0 = Scene(None, base, STD[base]); R0.reset(u['init'], u['ep_seed'], native=False); REF = R0.draw(0, 'P', None); R0.P.close(); del R0
                np.savez_compressed(f"{A.out_dir}/{H5(u['unit'])}_ref0.npz", agentview=REF[CAMS[0]], wrist=REF[CAMS[1]])
            S = Scene(CAT[u['name']]) if u['setting'] == 'perturbed' else Scene(None, u['name'], u['lang']); assert S.name == u['name'], (S.name, u['name'])
            for h in hs: J = episode(S, u, h); print('done', u['unit'][-60:], h, 'ok', J['ok'], 'steps', J['steps'], 's', J['s'], 'reset', J['s_reset'], f'[{n + 1}/{len(todo)}]', flush=True)
            break
        except Exception as e:
            import traceback; traceback.print_exc(); print('INFRA FAILURE attempt', attempt, u['unit'], repr(e)[:300], flush=True)
    try: S.P.close()
    except Exception: pass
    del S; gc.collect()
print('SHARD DONE', A.shard, round(time.time() - T0, 1), 's', flush=True)
