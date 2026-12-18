# p4 harness v1, part 1: replay stored rollouts (act from the known init state), and at the split's rows draw the agentview from the split's camera poses -> external-view features
# of the current and the previous frame, through the incumbent's trunk / PCA. usage: runs.sh render_feats.py SPLIT.json ROLE SHARD NSHARD OUTDIR DATADIR [MAXEP]
import sys, os, json, time, numpy as np, torch
from rollenv import Roll
SPLIT, ROLE, SH, NSH, OUT, DATA = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6]; MAXEP = int(sys.argv[7]) if len(sys.argv) > 7 else 10 ** 9
DEV = os.environ.get('P4DEV', 'cuda:4'); os.makedirs(OUT, exist_ok=True); import policy_std as policy
S = json.load(open(SPLIT)); EPS = [e for e in S['episodes'] if e['role'] == ROLE and e['rows']]; EPS = sorted(EPS, key=lambda e: (e['task'], e['file'], e['ep']))[SH::NSH][:MAXEP]
H = None; R = None; cur_task = None; t0 = time.time()
def feats_ext(xs):
    out = []
    with torch.no_grad():
        for i in range(0, len(xs), 64):
            x = torch.cat(xs[i:i + 64]).to(DEV).float(); h = H.trunk(H.prep(x)).float(); h = h.permute(0, 2, 3, 1).reshape(len(x), -1, h.shape[1]); out.append(((h - H.mu) @ H.P).half().cpu().numpy())
    return np.concatenate(out)
for e in EPS:
    fn = f"{OUT}/{e['file']}_ep{e['ep']}.npz"
    if os.path.exists(fn): continue
    z = np.load(f"{DATA}/{e['set']}/{e['file']}.npz", allow_pickle=True); ix = np.where(z['ep'] == e['ep'])[0]; st, act, F = z['st'][ix], z['act'][ix], z['F'][ix].astype(np.float32); n = len(ix)
    if H is None: H = policy.Head(e['desc'], DEV)
    if R is None or cur_task != e['task']: R = Roll(e['task']); cur_task = e['task']
    k_pred = sum(1 for x in S['episodes'] if x['file'] == e['file'] and x['ep'] < e['ep'] and x['ok']) + sum(1 for x in S['episodes'] if x['file'] == e['file'] and x['ep'] < e['ep'] and not x['ok'] and False)
    init_used = None
    for k in [k_pred] + [j for j in range(0, e['ep'] + 12) if j != k_pred]:
        obs = R.reset(e['init0'] + e['ep'] + k, e['seed'] + e['ep']); ob = R.proc(obs)
        if np.abs(ob['observation.state'][0].numpy() - st[0]).max() < 1e-4: init_used = e['init0'] + e['ep'] + k; break
    if init_used is None: json.dump(dict(failed='init not resolved'), open(fn + '.fail', 'w')); print('FAIL init', e['file'], e['ep'], flush=True); continue
    rows = e['rows']; need = {}  # frame -> [(row slot, which: 0 current / 1 previous)]
    for r_i, r in enumerate(rows): need.setdefault(r, []).append((r_i, 0)); need.setdefault(max(r - 1, 0), []).append((r_i, 1))
    K = len(e['poses'][0]); Fm = np.zeros((len(rows), K, 2, 49, 64), np.float16); buf, tags = [], []; nomchk = []; sdiff = 0.0; wr_eq = 0; wr_n = 0
    for i in range(n):
        sdiff = max(sdiff, float(np.abs(ob['observation.state'][0].numpy() - st[i]).max()))
        if i in need:
            for (r_i, w) in need[i]:
                for k in range(K):
                    a_, b_, c_ = e['poses'][r_i][k]; R.set_pose(a_, b_, c_); o = R.proc(R.rerender()); buf.append(o['observation.images.image'].clone()); tags.append((r_i, k, w))
                    if k == 0 and w == 0 and len(nomchk) < 40 and r_i % 6 == 0:  # wrist is not moved by an agentview pose: compare with the nominal render's wrist
                        w_m = o['observation.images.image2'].clone(); R.set_nominal(); o2 = R.proc(R.rerender()); wr_n += 1; wr_eq += int(torch.equal(w_m, o2['observation.images.image2']))
                        nf = H.feat(o2)[0].float() * H.C['Is']; nomchk.append((float((nf[0].cpu() - torch.tensor(F[i, 0])).abs().max()), float((nf[1].cpu() - torch.tensor(F[i, 1])).abs().max())))
            R.set_nominal()
        obs, *_ = R.env.step(act[i][None].astype(np.float32)); ob = R.proc(obs)
        if i == n - 1: break
    fe = feats_ext(buf)
    for (r_i, k, w), f in zip(tags, fe): Fm[r_i, k, w] = f
    np.savez(fn, rows=np.array(rows), Fm=Fm, poses=np.array(e['poses'], np.float32), init_used=init_used, state_diff=sdiff, nom_ext_diff=np.array([x[0] for x in nomchk]), nom_wrist_diff=np.array([x[1] for x in nomchk]), wrist_equal=wr_eq, wrist_n=wr_n, n=n)
    print(f"DONE {e['file']} ep{e['ep']} task{e['task']} init {init_used} (pred +{k_pred}) rows {len(rows)} imgs {len(buf)} state_diff_max {sdiff:.2e} nominal ext diff max {max([x[0] for x in nomchk] or [0]):.3f} wrist diff {max([x[1] for x in nomchk] or [0]):.3f} wrist_eq {wr_eq}/{wr_n} t {time.time()-t0:.0f}s", flush=True)
