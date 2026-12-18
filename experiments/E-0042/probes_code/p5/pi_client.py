# p5 step 3: decisions through the board's policy server (pi_policy_server31.py on the Pi, tunnel 127.0.0.1:9912), as the E-0031 client sends them (PiP.plan): task id, nfe | 0x10000, 4 uint8 frames [now ext, now wrist, prev ext, prev wrist], 2 raw states, (seed, decision) for the flow noise.
# Real frames of the p4 gate rows (nominal view). usage: pi_client.py HEADNAME OUT.npz NDEC [NWARM]; also compares the first decisions with the torch head on the HEF features of the same pictures (same noise).
import sys, os, json, struct, socket, time, glob, numpy as np
S = '/SSD/dl_imp_vla'; P5 = S + '/work/E-0042/p5work'; HEAD, OUT, NDEC = sys.argv[1], sys.argv[2], int(sys.argv[3]); NW = int(sys.argv[4]) if len(sys.argv) > 4 else 20
import torch; sys.path[:0] = ['/NAS/SJ/POSTECH/dl_imp/project/vla_gate', '/NAS/SJ/POSTECH/dl_imp/project/enc_sweep']; os.environ['MODE'] = 'flow'
Z = torch.load(f'{P5}/export/{HEAD}_pi_full.pt', weights_only=False, map_location='cpu'); names = Z['names']; TXT = Z['T'].float(); Is = float(Z['Is']); smean, sstd, amin, amax = [np.asarray(Z[k], np.float32) for k in ('smean', 'sstd', 'amin', 'amax')]
sp = json.load(open(P5 + '/data/p4_split.json')); EP = {(e['file'], e['ep']): e for e in sp['episodes']}
M = []  # messages: (tid, frames bytes, state, row ref)
for fn in sorted(glob.glob(P5 + '/frames/*.npz')):
    b = os.path.basename(fn)[:-4]; file, ep = b.rsplit('_ep', 1); e = EP[(file, int(ep))]; fr = np.load(fn); h = np.load(f'{P5}/hef/{b}.npz'); z = np.load(f"{P5}/data/{e['set']}/{e['file']}.npz", allow_pickle=True); ix = np.where(z['ep'] == int(ep))[0]; st = z['st'][ix]; rows = fr['rows']; prev = np.maximum(rows - 1, 0)
    for r in range(len(rows)): M.append((names.index(e['desc']), [fr['ext_n'][r, 0], fr['wr_n'][r, 0], fr['ext_n'][r, 1], fr['wr_n'][r, 1]], np.stack([st[rows[r]], st[prev[r]]]).astype(np.float32), (b, r), np.stack([h['Hn'][r], h['Hw'][r]], 1)))  # HEF features (frame, view, 49, 64)
rs = np.random.RandomState(20261218); order = rs.permutation(len(M)); order = np.concatenate([order, order, order])[:NDEC + NW]
c = socket.create_connection(('127.0.0.1', 9912)); c.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
def rd(n):
    b = bytearray()
    while len(b) < n:
        d = c.recv(n - len(b))
        if not d: raise ConnectionError('server closed')
        b += d
    return bytes(b)
SEED = 20261218; A, T7, EXT = [], [], []; rtt = []; ref_idx = []
for j, oi in enumerate(order):
    tid, fr4, st, ref, _ = M[oi]; msg = struct.pack('ii', tid, 4 | 0x10000) + b''.join(np.ascontiguousarray(f).tobytes() for f in fr4) + st.tobytes() + struct.pack('<qq', SEED, j)
    t0 = time.perf_counter(); c.sendall(msg); rep = rd(16 * 7 * 4 + 3 * 4 + 4 * 4); rtt.append(1e3 * (time.perf_counter() - t0))
    a = np.frombuffer(rep[:448], np.float32).reshape(16, 7); t3 = np.frombuffer(rep[448:460], np.float32); ex = np.frombuffer(rep[460:], np.float32)
    if j >= NW: A.append(a); T7.append(t3); EXT.append(ex); ref_idx.append(oi)
A = np.array(A); T7 = np.array(T7); EXT = np.array(EXT); rtt = np.array(rtt[NW:])
# known answer: torch head on the HEF features of the same pictures with the server's noise (np.random.default_rng([SEED, j]).standard_normal(112)), 4 Euler steps, env units
from train_sp import SpPolicy
Cc = torch.load(f'{S}/ckpt/' + ('t2_l10_dagger3bcall.pt' if 'p4' not in HEAD else 't2_l10_p4_plain.pt'), weights_only=False, map_location='cpu'); p = SpPolicy(H=Cc['H'], w=Cc['w'], blocks=Cc['blocks'], tsa=Cc['tsa'], state=8).eval(); yy, xx = torch.meshgrid(torch.linspace(-1, 1, 7), torch.linspace(-1, 1, 7), indexing='ij'); p.xy = torch.stack([xx.flatten(), yy.flatten()], -1); p.load_state_dict(Cc['sd'])
NREF = min(16, len(A)); dif = []
for q in range(NREF):
    j = NW + q; oi = order[j]; tid, _, st, _, Fh = M[oi]; img = torch.tensor(Fh[None]).float() / Is; stn = torch.tensor(((st - smean) / sstd)[None].astype(np.float32)); a = torch.tensor(np.random.default_rng([SEED, j]).standard_normal(112).astype(np.float32).reshape(1, 16, 7)); tx = TXT[tid:tid + 1]
    with torch.no_grad():
        for i in range(4): a = a + 0.25 * p.vel(img, stn, tx, a, torch.full((1,), i * 0.25))
    ref = ((a.numpy()[0] + 1) / 2 * (amax - amin) + amin); dif.append(np.abs(ref - A[q]).max())
np.savez(OUT, actions=A, t_server=T7, t_ext=EXT, rtt=rtt, order=np.array(ref_idx), known_answer_max_abs=np.array(dif))
f = lambda x: dict(median=float(np.median(x)), p95=float(np.percentile(x, 95)), mean=float(np.mean(x)))
st = dict(head=HEAD, n=int(len(A)), encode_now_ms=f(T7[:, 0]), encode_prev_ms=f(T7[:, 1]), head_ms=f(T7[:, 2]), board_decision_ms_encode_now_plus_head=f(T7[:, 0] + T7[:, 2]), server_total_ms=f(EXT[:, 2]), client_round_trip_ms=f(rtt), known_answer_max_abs_vs_torch=float(np.max(dif)), known_answer_n=NREF)
json.dump(st, open(OUT.replace('.npz', '.json'), 'w'), indent=1); print(json.dumps(st, indent=1))
