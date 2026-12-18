# E-0042 probes on the stored NEAR-entry states (pictures and robot states are in the episode npz files: no simulator, no rollout).
#   probe.py image    RESULT_DIR OUT_DIR --dev cuda:4 [--arms PP,PC,CP,CC]
#   probe.py coverage RESULT_DIR OUT_DIR --dev cuda:4 --port 11904              (pi0.5 server: servers_pi05.sh start)
# Next 8 hand positions of a plan = hand + GAIN x running sum of its first 8 xyz actions; GAIN = 1.27 cm per unit action
# and step (rt_eval_exp.py, steady state); the fit on these episodes is reported beside it. The verdicts do not depend on GAIN, only the cm do.
# Distance of two plans = mean over the 8 positions of the Euclidean distance, cm.
# image: per entry, D(P, C) over 8 pairs of plans with different noise, minus D(two noise draws of the same picture), 8 pairs in P and 8 in C, averaged.
#   Supported if the 95% bootstrap lower bound over cells (resampled within family; entry -> cell mean) is > 0.
# coverage: entries of arms PC and CC, clean picture: D(head, pi0.5) over 8 pairs (8 head draws, 4 pi0.5 draws used twice) minus D(two head draws).
#   Supported if the cell mean in PC minus that in CC has a lower bound > 0.
import sys, os, re, json, glob, argparse, numpy as np
C = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, C); p = argparse.ArgumentParser(); p.add_argument('kind', choices=['image', 'coverage']); p.add_argument('src'); p.add_argument('out'); p.add_argument('--dev', default='cuda:4'); p.add_argument('--arms', default=''); p.add_argument('--port', type=int, default=11904); p.add_argument('--partial', type=int, default=0); a = p.parse_args()
N = json.load(open(C + '/panel.json')); FAM = {int(k): v for k, v in N['family'].items()}; arms = (a.arms or ('PP,PC,CP,CC' if a.kind == 'image' else 'PC,CC')).split(',')
F = sorted(f for f in glob.glob(a.src + '/c*_i*_*.npz') if re.search(r'_(PP|PC|CP|CC)\.npz$', f) and f[-6:-4] in arms); need = len(N['cells']) * len(N['inits']) * len(arms)
if not a.partial and len(F) != need: sys.exit(f'{len(F)} episodes, expected {need}')
def fit_gain(fs):  # least squares of the xyz hand displacement over 8 steps on the sum of the 8 xyz actions before it (one step of lag), free motion only
    x, y = [], []
    for f in fs:
        Z = np.load(f); h, u = Z['hand'], np.cumsum(np.r_[np.zeros((1, 3)), Z['act'][:, :3]], 0)
        for t in range(1, len(h) - 8, 8): x.append(u[t + 7] - u[t - 1]); y.append(h[t + 8] - h[t])
    x, y = np.concatenate(x), np.concatenate(y); g = float((x * y).sum() / (x * x).sum()); return g, float(1 - ((y - g * x) ** 2).sum() / (y ** 2).sum())
GAIN = 0.0127; FIT, R2 = fit_gain(F); hand = lambda ch: 100 * GAIN * np.cumsum(ch[..., :8, :3], -2); D = lambda A, B: float(np.linalg.norm(hand(A) - hand(B), axis=-1).mean())
import torch; from policy import Head, observation, KEYS
from scene import CAMS
P = None; rows = []; K = 8
class Pi:
    def __init__(s): import socket; s.c = socket.create_connection(('127.0.0.1', a.port))
    def io(s, m):
        import pickle, struct; b = pickle.dumps(m); s.c.sendall(struct.pack('!I', len(b)) + b); n = struct.unpack('!I', s.rd(4))[0]; return pickle.loads(s.rd(n))
    def rd(s, n):
        b = bytearray()
        while len(b) < n: d = s.c.recv(n - len(b)); assert d, 'server closed'; b += d
        return bytes(b)
    def plan(s, o, desc): return np.asarray(s.io(dict(images={k: (o[k][0].permute(1, 2, 0).numpy() * 255).round().clip(0, 255).astype(np.uint8) for k in KEYS}, state=o['observation.state'][0].numpy().astype(np.float32), task=desc))['chunk'], np.float32)
pi = Pi() if a.kind == 'coverage' else None
for f in F:
    J = json.load(open(f[:-4] + '.json')); Z = np.load(f)
    if 'ne_pix' not in Z.files: continue
    if P is None: P = Head(J['desc'], a.dev)
    with torch.no_grad(): P.txt = P.enc_txt(J['desc'])
    pix = Z['ne_pix']; r1, r0 = Z['ne_rs1'], Z['ne_rs0']; sp = lambda r: (r[:3], r[3:7], r[7:9])
    for e in range(len(pix)):
        plans = {}
        for v in ((0, 1) if a.kind == 'image' else (1,)):
            o1, o0 = (observation(dict(zip(CAMS, pix[e, v, k])), sp(r)) for k, r in ((0, r1[e]), (1, r0[e]))); plans[v] = P.sample(*P.inputs(o1, o0), n=2 * K, seed=J['seed'] * 1009 + int(Z['ne_t'][e]) + 500000 * v)
            if a.kind == 'coverage': plans['pi'] = np.stack([pi.plan(o1, J['desc'])[:16] for _ in range(4)])
        q = dict(cell=J['cell'], init=J['init'], arm=J['arm'], entry=e, t=int(Z['ne_t'][e]), cause=str(Z['ne_cause'][e])); same = np.mean([D(plans[v][:K], plans[v][K:]) for v in plans if v != 'pi'])
        q.update(between=D(plans[0][:K], plans[1][:K]) if a.kind == 'image' else D(plans[1][:K], np.concatenate([plans['pi']] * 2)), noise=float(same)); rows.append(q)
os.makedirs(a.out, exist_ok=True); rng = np.random.default_rng(20261218)
def boot(v):  # v: dict cell -> value
    cs = sorted(v); x = np.array([v[c] for c in cs]); fam = np.array([FAM[c] for c in cs]); ix = np.concatenate([np.flatnonzero(fam == f)[rng.integers(0, (fam == f).sum(), (20000, (fam == f).sum()))] for f in sorted(set(fam))], 1); b = x[ix].mean(1); return dict(est=float(x.mean()), lo=float(np.percentile(b, 2.5)), hi=float(np.percentile(b, 97.5)), cells=len(cs))
def cellmean(sel, key): d = {}; [d.setdefault(r['cell'], []).append(key(r)) for r in rows if sel(r)]; return {c: float(np.mean(x)) for c, x in d.items()}
ex = lambda r: r['between'] - r['noise']; SET = {'30 cells': ('Background', 'Sensor'), '45 cells': ('Background', 'Sensor', 'Camera'), 'Background': ('Background',), 'Sensor': ('Sensor',), 'Camera': ('Camera',)}; out = dict(kind=a.kind, gain_m_per_unit=GAIN, gain_fit=FIT, gain_fit_r2=R2, entries=len(rows), arms=arms); res = {}
for nm, fs in SET.items():
    sel = lambda r, c='': FAM.get(r['cell']) in fs and r['cause'].startswith(c)
    if not any(sel(r) for r in rows): continue
    if a.kind == 'image': res[nm] = boot(cellmean(sel, ex)) | dict(between_cm=float(np.mean([r['between'] for r in rows if sel(r)])), noise_cm=float(np.mean([r['noise'] for r in rows if sel(r)]))) | {k: boot(cellmean(lambda r: sel(r, c), ex)) for k, c in (('grasp entries', 'a'), ('release entries', 'b')) if any(sel(r, c) for r in rows)}
    else:
        x, y = (cellmean(lambda r: sel(r) and r['arm'] == m, ex) for m in ('PC', 'CC')); both = set(x) & set(y)
        if both: res[nm] = boot({c: x[c] - y[c] for c in both}) | dict(PC_cm=float(np.mean([x[c] for c in both])), CC_cm=float(np.mean([y[c] for c in both])), noise_cm=float(np.mean([r['noise'] for r in rows if sel(r)])))
out['result'] = res; out['supported_30'] = bool('30 cells' in res and res['30 cells']['lo'] > 0)
if a.partial: out['supported_30'] = None
json.dump(out, open(f'{a.out}/probe_{a.kind}.json', 'w'), indent=1); open(f'{a.out}/probe_{a.kind}.jsonl', 'w').write('\n'.join(json.dumps(r) for r in rows) + '\n'); print(json.dumps(out, indent=1) if not a.partial else f"{a.kind}: {len(rows)} entries, fitted gain {FIT:.4f} m per unit (R2 {R2:.2f}), written")
