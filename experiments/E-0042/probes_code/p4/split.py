# p4 step 2: freeze the split. usage: python split.py DATA_DIR INVENTORY.json CAMNAMES.json PANEL.json OUT.json
# training / held-out episodes (static, v = 0, base tasks 0-9, nominal view), training rows and their camera poses, gate rows and gate poses, development cells.
import sys, os, json, hashlib, random, re, numpy as np
DATA, INV, CN, PANEL, OUT = sys.argv[1:6]; SEED = 20261218; rs = np.random.RandomState(SEED); rnd = random.Random(SEED)
inv = [x for x in json.load(open(INV)) if x['v'] == 0]; cam = json.load(open(CN)); panel = json.load(open(PANEL))
used15 = [685, 736, 744, 800, 817, 827, 877, 920, 934, 950, 971, 982, 1012, 1047, 1090]
EP = []
for x in sorted(inv, key=lambda x: (x['task'], x['set'], x['file'], x['ep'])):
    z = np.load(f"{DATA}/{x['set']}/{x['file']}.npz", allow_pickle=True); ix = np.where(z['ep'] == x['ep'])[0]; assert len(ix) == x['t'] or abs(len(ix) - x['t']) <= 3, (x, len(ix))
    act = z['act'][ix]; cl = np.where(act[:, 6] > 0)[0]; EP.append(dict(set=x['set'], file=x['file'], task=x['task'], ep=x['ep'], init0=x['init0'], seed=x['seed'], ok=x['ok'], n=int(len(ix)), row0=int(ix[0]), t_close=int(cl[0]) if len(cl) else -1, desc=x['desc']))
# held-out episodes for the command gate: 4 per task; the rest train
for t in range(10):
    es = [e for e in EP if e['task'] == t]; h = set(rs.choice(len(es), 4, replace=False).tolist())
    for k, e in enumerate(es): e['role'] = 'heldout' if k in h else 'train'
def pose(r): return [round(r.uniform(-70, 70), 3), round(r.uniform(4, 11), 3), round(r.uniform(100, 170), 3)]  # (a azimuth deg, b elevation deg, c distance %) of the Plus parametrisation
PR = random.Random(SEED + 1)
for e in EP:
    if e['role'] == 'train':
        rows = [i for i in range(0, e['n'], 4)]; e['rows'] = rows; e['poses'] = [[pose(PR), pose(PR)] for _ in rows]
# development cells: the 15 seen + 15 new Camera cells (libero_10 Camera family 600 < id < 1100) not used in E-0042; one or two per base task, seeded
bases = sorted({c['base'] for c in cam}); new = []; pool = [c for c in cam if c['id'] not in used15 and c['view'] != [0, 0, 100, 0, 0]]; r3 = random.Random(SEED + 2)  # identity views (no camera change) are not moved-view cells
for b in bases: new.append(r3.choice([c for c in pool if c['base'] == b]))
rest = [c for c in pool if c['id'] not in {n['id'] for n in new}]; new += r3.sample(rest, 5)
dev = [dict(id=c['id'], base=c['base'], view=c['view'], seen=c['id'] in used15) for c in cam if c['id'] in used15] + [dict(id=c['id'], base=c['base'], view=c['view'], seen=False) for c in sorted(new, key=lambda c: c['id'])]
gate_tuples = [d['view'][:3] for d in dev if d['view'][:3] != [0, 0, 100]]; GR = random.Random(SEED + 3)
for e in EP:
    if e['role'] == 'heldout' and e['t_close'] >= 0:
        rows = [i for i in range(max(0, e['t_close'] - 8), min(e['n'], e['t_close'] + 5))]; e['rows'] = rows; e['poses'] = [[GR.choice(gate_tuples) for _ in range(3)] for _ in rows]
    elif e['role'] == 'heldout': e['rows'] = []; e['poses'] = []
# the Plus Camera-family tuples (all 499 cells) and the closest approach of each pose family
T = np.array([c['view'][:3] for c in cam], float); P = np.array([p for e in EP if e['role'] == 'train' for pp in e['poses'] for p in pp], float)
nb = lambda x: np.abs(P[:, 1:2] - T[None, :, 1]).min(); 
S = dict(seed=SEED, note='training poses (a, b, c) ~ U(-70,70) deg, U(4,11) deg, U(100,170) %; gate poses: (a, b, c) of the 30 development cells; d, e (in-place rotations) of the Plus parametrisation are not generated',
         n_ep=len(EP), n_train_ep=sum(e['role'] == 'train' for e in EP), n_heldout_ep=sum(e['role'] == 'heldout' for e in EP), n_train_rows=sum(len(e.get('rows', [])) for e in EP if e['role'] == 'train'), n_gate_rows=sum(len(e.get('rows', [])) for e in EP if e['role'] == 'heldout'),
         train_pose_min_elevation_gap_to_any_plus_camera_cell_deg=float(np.abs(P[:, 1:2] - np.unique(T[:, 1])[None, :]).min()), plus_camera_cell_elevations=sorted(set(T[:, 1].tolist())), n_train_poses=len(P),
         train_inits_note='rollout inits are init0 + ep + drift >= 20; dev cells run inits 0 and 1', dev_cells=dev, episodes=EP)
js = json.dumps(S, indent=0); open(OUT, 'w').write(js); print('sha256', hashlib.sha256(js.encode()).hexdigest()); print({k: v for k, v in S.items() if k not in ('episodes', 'dev_cells')})
