# E-0043: TurboVLA on the Pi: same chunk as on the GPU, time per decision with preparation, memory, steadiness. Real frames: stored decisions of E-0040's sanity episodes (read only).
# Usage: tv_board_test.py rel|bc cuda:G OUT.json [STEADY_MIN] [B2B_MIN]. Steady use = one request per 1.8 s (24 steps of waiting + 12 of motion), as in the run; then back to back.
import sys, os, glob, json, time, socket, struct, pickle, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from serve_tv43 import Model
ck, dev, out = sys.argv[1:4]; SM, BM = (float(x) for x in (sys.argv[4:6] + ['0', '0'])[:2]); NM = json.load(open('/SSD/dl_imp_vla/rt/g339_names.json')); F = []
for f in sorted(glob.glob('/SSD/dl_imp_vla/work/E-0040/out/dump/*.npz')):
    z = np.load(f)
    for i in range(0, len(z['raw']), 3): F.append((z['raw'][i][0].transpose(1, 2, 0).copy(), z['raw'][i][1].transpose(1, 2, 0).copy(), z['st'][i][0].astype(np.float32), NM[int(z['tid'][i])]))
c = socket.create_connection(('127.0.0.1', 19913)); c.settimeout(60); c.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
def rd(n):
    b = bytearray()
    while len(b) < n: x = c.recv(n - len(b)); assert x, 'closed'; b += x
    return bytes(b)
def io(m): b = pickle.dumps(m); t = time.time(); c.sendall(struct.pack('!I', len(b)) + b); r = pickle.loads(rd(struct.unpack('!I', rd(4))[0])); r['rtt'] = 1e3 * (time.time() - t); return r
q = lambda x: [round(float(v), 1) for v in (*np.percentile(x, [50, 5, 95]), np.min(x), np.max(x))]; ask = lambda f: io(dict(images={'observation.images.image': f[0], 'observation.images.image2': f[1]}, state=f[2], task=f[3]))
R = dict(ck=ck, server=io(dict(reset=True))); assert R['server']['ck'] == ck and R['server']['where'] == 'pi'; M = Model(ck, dev); P = [ask(f) for f in F]; G = [M.act(*f) for f in F]; a, g = np.stack([r['chunk'] for r in P]), np.stack(G); d = np.abs(a - g)
rep = np.abs(np.stack([ask(f)['chunk'] for f in F[:20]]) - a[:20]).max(); other = np.abs(g - np.roll(g, 1, 0))
R['parity'] = dict(decisions=len(F), tasks=sorted({f[3] for f in F}), max_abs_diff=float(d[..., :6].max()), mean_abs_diff=float(d[..., :6].mean()), gripper_sign_differs=int((a[..., 6] != g[..., 6]).sum()), gripper_values=int(a[..., 6].size), repeat_max_diff=float(rep), scale_mean_abs_action=float(np.abs(g[..., :6]).mean()), between_successive_decisions_mean=float(other[..., :6].mean()))
def run(minutes, gap):
    L = []; T0 = time.time(); i = 0
    while time.time() - T0 < 60 * minutes: t = time.time(); r = ask(F[i % len(F)]); L.append((t - T0, r['ms'], r['prep'], r['net'], r['post'], r['rtt'])); i += 1; time.sleep(max(0, gap - (time.time() - t)))
    L = np.array(L); h = [L[(L[:, 0] >= 120 * j) & (L[:, 0] < 120 * (j + 1)), 1] for j in range(int(minutes // 2) or 1)]; st = np.ceil(L[:, 1] / 50).astype(int)
    return dict(minutes=minutes, request_every_s=gap, decisions=len(L), order='median p5 p95 min max', ms=q(L[:, 1]), prep=q(L[:, 2]), net=q(L[:, 3]), post=q(L[:, 4]), round_trip=q(L[:, 5]), steps={int(k): int((st == k).sum()) for k in np.unique(st)}, median_ms_per_2min=[round(float(np.median(x)), 1) for x in h if len(x)])
if SM: R['steady'] = run(SM, 1.8)
if BM: R['back_to_back'] = run(BM, 0)
json.dump(R, open(out, 'w'), indent=1); print(json.dumps(R, indent=1))
