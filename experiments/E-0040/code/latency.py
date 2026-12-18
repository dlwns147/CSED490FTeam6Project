# Decision latency on the board by number of clients and request spacing. Replays stored decision messages (E40_DUMP npz of the sanity episodes) through the tunnel.
# Usage: latency.py DUMP_DIR OUT.json RESIZE_MS. Each client: requests spaced `gap` s start to start (a 20 Hz robot replanning every 8 steps = 0.4 s), or back to back.
# Delay steps = max(1, ceil((server total - previous-frame encoding + RESIZE_MS) / 50)); queue wait and network excluded, as in the runner.
import sys, json, glob, time, socket, threading, numpy as np
D, out, RS = sys.argv[1], sys.argv[2], float(sys.argv[3]); M = np.concatenate([np.load(f)['msg'] for f in sorted(glob.glob(D + '/*.npz'))]); M = [m.tobytes() for m in M]; NB = 16 * 7 * 4 + 12 + 16
def ask(c, m):
    t = time.time(); c.sendall(m); b = bytearray()
    while len(b) < NB:
        x = c.recv(NB - len(b)); assert x, 'closed'; b += x
    return np.frombuffer(bytes(b[448:]), np.float32).astype(float), 1e3 * (time.time() - t), np.frombuffer(bytes(b[:448]), np.float32)
def conn(): c = socket.create_connection(('127.0.0.1', 19912)); c.settimeout(60); c.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1); return c
def run(k, gap, n):
    L = []; lk = threading.Lock(); T0 = time.time()
    def cl(j):
        c = conn(); nx = T0 + gap * j / k
        for i in range(n):
            time.sleep(max(0, nx - time.time())); nx = max(nx, time.time() - gap) + gap; x, rt, _ = ask(c, M[(i + 37 * j) % len(M)])
            if i >= 5:
                with lk: L.append((x[0], x[1], x[2], x[5], x[6], rt))
        c.close()
    th = [threading.Thread(target=cl, args=(j,)) for j in range(k)]; [t.start() for t in th]; [t.join() for t in th]
    a = np.array(L); dec = a[:, 3] - a[:, 1] + RS; e31 = a[:, 0] + a[:, 2]; q = lambda x: [round(float(v), 1) for v in (*np.percentile(x, [50, 95]), x.max())]; s1 = lambda x: round(float(np.mean(np.ceil(x / 50) <= 1)), 3)
    return dict(clients=k, gap_s=gap, n=len(a), decision=q(dec), npu_head=q(e31), npu_now=q(a[:, 0]), head=q(a[:, 2]), wait=q(a[:, 4]), round_trip=q(a[:, 5]), share_1step=s1(dec), share_1step_npu_head=s1(e31), share_3plus=round(float(np.mean(dec > 100)), 4), raw=dec.round(2).tolist())
R = []
for k, gap, n in ((1, .4, 205), (1, .25, 155), (1, 0., 155), (2, .4, 155), (3, .4, 105), (4, .4, 105), (8, .4, 55), (1, .4, 205), (1, 2., 45)):
    r = run(k, gap, n); R.append(r); print({a: b for a, b in r.items() if a != 'raw'}, flush=True); time.sleep(3)
from scipy.stats import ks_2samp
for r in R: r['ks_p_vs_1client_0.4'] = float(ks_2samp(R[0]['raw'], r['raw']).pvalue)
json.dump(R, open(out, 'w')); print([(r['clients'], r['gap_s'], r['ks_p_vs_1client_0.4']) for r in R])
