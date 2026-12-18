# Board against sim on the same stored decisions (E40_DUMP npz). Usage: parity.py DUMP_DIR OUT.json cuda:G
# 1 determinism: the same message (same noise key) twice, and once more on a new connection; 2 other key -> other chunk; 3 features: Hailo int8 encoder (port 19911) against the
# float x4dn3 encoder as the sim policy runs it (no 8-bit rounding of the resized image); 4 chunks at equal noise: board reply against the sim head on (a) float, (b) int8 features.
import sys, os, json, glob, socket, struct, numpy as np, torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, '/NAS/SJ/POSTECH/dl_imp/project/enc_sweep'); sys.path.insert(0, '/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); sys.path.insert(0, '/NAS/SJ/POSTECH/dl_imp/project/rt_gate'); os.environ['MODE'] = 'flow'
S = '/SSD/dl_imp_vla'; D, out, dev = sys.argv[1:4]; F = sorted(glob.glob(D + '/M2_mov_*.npz')); Z = [np.load(f) for f in F]; g = lambda k: np.concatenate([z[k] for z in Z])
raw, st, key, tid, act, msg = (g(k) for k in ('raw', 'st', 'key', 'tid', 'act', 'msg')); n = len(raw); print(len(F), 'moving files', n, 'decisions', flush=True)
def conn(p): c = socket.create_connection(('127.0.0.1', p)); c.settimeout(60); return c
def io(c, b, n):
    c.sendall(b); r = bytearray()
    while len(r) < n: x = c.recv(n - len(r)); assert x; r += x
    return bytes(r)
ch = lambda c, m: np.frombuffer(io(c, m, 476)[:448], np.float32).reshape(16, 7)
c = conn(19912); a1 = np.stack([ch(c, m.tobytes()) for m in msg]); a2 = np.stack([ch(c, m.tobytes()) for m in msg]); c.close(); c = conn(19912); a3 = np.stack([ch(c, m.tobytes()) for m in msg[:20]])
alt = np.stack([ch(c, m.tobytes()[:-16] + struct.pack('<qq', int(k[0]) + 7, int(k[1]))) for m, k in zip(msg, key)]); c.close()
c = conn(19911); u = msg[:, 8:8 + 4 * 224 * 224 * 3].reshape(n * 4, -1); hef = np.stack([np.frombuffer(io(c, x.tobytes(), 49 * 64 * 4), np.float32) for x in u]).reshape(n, 4, 49, 64); c.close()
from enc import trunk, MEAN, STD
from train_sp import SpPolicy
C = torch.load(S + '/ckpt/t2_ours_para_t.pt', map_location='cpu', weights_only=False); f, size, G, _ = trunk(C['feat'], dev); p = SpPolicy(H=16, w=1024, blocks=4).eval(); p.load_state_dict(C['sd']); p.to(dev)
y, x = torch.meshgrid(torch.linspace(-1, 1, G), torch.linspace(-1, 1, G), indexing='ij'); p.xy = torch.stack([x.flatten(), y.flatten()], -1).to(dev)
P = np.load(f"{S}/feat/{C['feat']}_pca.npz"); Pm, mu = torch.tensor(P['P'], device=dev), torch.tensor(P['mu'], device=dev); mean = torch.tensor(MEAN, device=dev).view(1, 3, 1, 1); sd = torch.tensor(STD, device=dev).view(1, 3, 1, 1); fl = []
TX = torch.load(S + '/handover/part1/t2_ours_para_t_pi_full.pt', map_location='cpu', weights_only=False)['T'].float().to(dev); sm, ss, lo, hi = (torch.as_tensor(C[k]).float().to(dev) for k in ('smean', 'sstd', 'amin', 'amax'))
with torch.no_grad():
    for im in raw.reshape(n * 4, 3, 256, 256):
        t = torch.tensor(im, device=dev)[None].float() / 255; t = (torch.nn.functional.interpolate(t, size=(size, size), mode='bicubic', align_corners=False, antialias=True).clamp(0, 1) - mean) / sd; h = f(t).float(); h = h.permute(0, 2, 3, 1).reshape(49, 64); fl.append(((h - mu) @ Pm).cpu().numpy())
    fl = np.stack(fl).reshape(n, 4, 49, 64)
    def sim(ft, i, k):
        a = torch.tensor(np.random.default_rng(k).standard_normal(112).astype(np.float32), device=dev).reshape(1, 16, 7); I = torch.tensor(ft[i], device=dev).reshape(1, 2, 2, 49, 64) / float(C['Is']); s = ((torch.tensor(st[i], device=dev).float() - sm) / ss)[None]
        for j in range(4): a = a + .25 * p.vel(I, s, TX[tid[i]:tid[i] + 1], a, torch.full((1,), j * .25, device=dev))
        return ((a[0] + 1) / 2 * (hi - lo) + lo).cpu().numpy()
    k = [[int(v) for v in q] for q in key]; sf = np.stack([sim(fl, i, k[i]) for i in range(n)]); sh = np.stack([sim(hef, i, k[i]) for i in range(n)]); sf2 = np.stack([sim(fl, i, [k[i][0] + 7, k[i][1]]) for i in range(n)])
def chunk(a, b): d = np.abs(a - b); e = d[:, :8]; return dict(max=float(d.max()), mean_first8_xyz=float(e[..., :3].mean()), mean_first8_rot=float(e[..., 3:6].mean()), p95_first8_xyz=float(np.percentile(e[..., :3], 95)), gripper_sign_differs_first8=float((np.sign(a[:, :8, 6]) != np.sign(b[:, :8, 6])).mean()))
now = slice(0, 2); cs = lambda a, b: (a * b).sum(-1) / np.linalg.norm(a, axis=-1) / np.linalg.norm(b, axis=-1); H, L = hef[:, now], fl[:, now]; cf = cs(H.reshape(n, 2, -1), L.reshape(n, 2, -1)); cc = cs(H, L)
R = dict(decisions=n, frames=2 * n, determinism=dict(repeat_max_diff=float(np.abs(a1 - a2).max()), new_connection_max_diff=float(np.abs(a1[:20] - a3).max()), replay_vs_episode_max_diff=float(np.abs(a1 - act).max()), other_key=chunk(a1, alt)),
    features=dict(cos_frame=dict(median=float(np.median(cf)), min=float(cf.min()), by_camera=cf.mean(0).tolist()), cos_cell=dict(median=float(np.median(cc)), p5=float(np.percentile(cc, 5))), corr=float(np.corrcoef(H.ravel(), L.ravel())[0, 1]), err_sd_over_feature_sd=float((H - L).std() / L.std()), bias=float((H - L).mean())),
    chunk_board_vs_sim=chunk(a1, sf), chunk_board_vs_simhead_on_int8=chunk(a1, sh), chunk_int8_vs_float_simhead=chunk(sh, sf), chunk_sim_two_noise_keys=chunk(sf, sf2))
json.dump(R, open(out, 'w'), indent=1); print(json.dumps(R, indent=1))
