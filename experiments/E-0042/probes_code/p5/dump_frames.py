# p5 step 2 (frames): replay the p4 gate episodes (held-out, 7 exact tasks) and save, per gate row, the uint8 224x224 pictures exactly as the board client sends them (PiP.fr of rt_eval_exp31.py: bicubic antialias resize of the 256 picture, clamp, round to uint8):
# nominal agentview + wrist (current / previous frame) and the moved agentview of the row's 3 poses (current / previous). Also the float features of the same pictures through the incumbent's float trunk (x4dn3 student) for the known-answer check against p4's cached features.
# usage: runs5.sh dump_frames.py SPLIT OUTDIR DATADIR SHARD NSHARD
import sys, os, json, time, numpy as np, torch
from rollenv import Roll
SPLIT, OUT, DATA, SH, NSH = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]); DEV = os.environ.get('P4DEV', 'cuda:4'); os.makedirs(OUT, exist_ok=True); import policy_std as policy
INCL = {int(x) for x in os.environ.get('P5INCL', '0,1,2,4,5,6,7').split(',')}; ONLY = [x for x in os.environ.get('P5ONLY', '').split(',') if x]; S = json.load(open(SPLIT)); EPS = sorted([e for e in S['episodes'] if e['role'] == 'heldout' and e['rows'] and e['task'] in INCL and (not ONLY or f"{e['file']}:{e['ep']}" in ONLY)], key=lambda e: (e['task'], e['file'], e['ep']))[SH::NSH]  # P5ONLY: file:ep list (the held-out episodes of tasks 3, 8, 9 that replay exactly)
K1, K2 = "observation.images.image", "observation.images.image2"
def u8(o, k):  # the board client's frame
    x = torch.nn.functional.interpolate(o[k].float(), size=(224, 224), mode='bicubic', align_corners=False, antialias=True).clamp(0, 1); return (x * 255).round().byte().permute(0, 2, 3, 1).numpy()[0]
H = None; R = None; cur = None; t0 = time.time()
def ffeat(frames):  # float trunk on uint8 224 frames (list of HxWx3), as Head.feat does on the float picture
    out = []
    with torch.no_grad():
        for i in range(0, len(frames), 64):
            x = torch.tensor(np.stack(frames[i:i + 64])).permute(0, 3, 1, 2).float().div(255).to(DEV); h = H.trunk(H.prep(x)).float(); h = h.permute(0, 2, 3, 1).reshape(len(x), -1, h.shape[1]); out.append(((h - H.mu) @ H.P).cpu().numpy())
    return np.concatenate(out)
for e in EPS:
    fn = f"{OUT}/{e['file']}_ep{e['ep']}.npz"
    if os.path.exists(fn): continue
    z = np.load(f"{DATA}/{e['set']}/{e['file']}.npz", allow_pickle=True); ix = np.where(z['ep'] == e['ep'])[0]; st, act = z['st'][ix], z['act'][ix]; n = len(ix)
    if H is None: H = policy.Head(e['desc'], DEV)
    if R is None or cur != e['task']: R = Roll(e['task']); cur = e['task']
    k_pred = sum(1 for x in S['episodes'] if x['file'] == e['file'] and x['ep'] < e['ep'] and x['ok']); init_used = None
    for k in [k_pred] + [j for j in range(0, e['ep'] + 12) if j != k_pred]:
        obs = R.reset(e['init0'] + e['ep'] + k, e['seed'] + e['ep']); ob = R.proc(obs)
        if np.abs(ob['observation.state'][0].numpy() - st[0]).max() < 1e-4: init_used = e['init0'] + e['ep'] + k; break
    if init_used is None: print('FAIL init', e['file'], e['ep'], flush=True); continue
    rows = e['rows']; need = {}
    for r_i, r in enumerate(rows): need.setdefault(r, []).append((r_i, 0)); need.setdefault(max(r - 1, 0), []).append((r_i, 1))
    K = len(e['poses'][0]); nr = len(rows); ext_n = np.zeros((nr, 2, 224, 224, 3), np.uint8); wr_n = np.zeros((nr, 2, 224, 224, 3), np.uint8); ext_m = np.zeros((nr, K, 2, 224, 224, 3), np.uint8); sdiff = 0.0
    for i in range(n):
        sdiff = max(sdiff, float(np.abs(R.proc(R.last)['observation.state'][0].numpy() - st[i]).max()))
        if i in need:
            R.set_nominal(); p = R.draw_snap(i, ('agentview', 'robot0_eye_in_hand')); o = R.proc_pics(p)
            for (r_i, w) in need[i]:
                ext_n[r_i, w] = u8(o, K1); wr_n[r_i, w] = u8(o, K2)
                for k in range(K):
                    a_, b_, c_ = e['poses'][r_i][k]; R.set_pose(a_, b_, c_); pm = R.draw_snap(i, ('agentview',)); ext_m[r_i, k, w] = u8(R.proc_pics(pm), K1)
                R.set_nominal()
        if i == n - 1: break
        R.step(act[i])
    # float features of these uint8 pictures (the p4 float path, except for the uint8 rounding of the 224 picture)
    Fq_n = ffeat(list(ext_n.reshape(-1, 224, 224, 3))).reshape(nr, 2, 49, 64); Fq_w = ffeat(list(wr_n.reshape(-1, 224, 224, 3))).reshape(nr, 2, 49, 64); Fq_m = ffeat(list(ext_m.reshape(-1, 224, 224, 3))).reshape(nr, K, 2, 49, 64)
    np.savez(fn, rows=np.array(rows), ext_n=ext_n, wr_n=wr_n, ext_m=ext_m, Fq_n=Fq_n.astype(np.float16), Fq_w=Fq_w.astype(np.float16), Fq_m=Fq_m.astype(np.float16), poses=np.array(e['poses'], np.float32), init_used=init_used, state_diff=sdiff, n=n)
    print(f"DONE {e['file']} ep{e['ep']} task{e['task']} init {init_used} rows {nr} state_diff_max {sdiff:.2e} t {time.time()-t0:.0f}s", flush=True)
