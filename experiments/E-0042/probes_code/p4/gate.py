# p4 step 4: command gate. Command error against the clean-view teacher label on held-out grasp states, nominal and moved view, for the incumbent and the two trained heads. usage: runs.sh gate.py OUT.json HEAD1 HEAD2 ...
import sys, os, json, numpy as np, torch
import p4data
OUT, HEADS = sys.argv[1], sys.argv[2:]; DEV = os.environ.get('P4DEV', 'cuda:4'); W = '/SSD/dl_imp_vla/work/E-0042/p4work'; NFE = 4
D = p4data.load_rows(f'{W}/data/p4_split.json', f'{W}/feats/gate', f'{W}/data', 'heldout'); N = len(D['row']); print('gate rows', N, 'bad', D['bad'], flush=True)
TXm = p4data.text_emb(D['descs'], DEV); TX = torch.cat([TXm[t] for t in D['task']]); K = D['Fm'].shape[1]
def run(p, C, F, seed):
    smean, sstd, amin, amax = [np.asarray(C[k]) for k in ('smean', 'sstd', 'amin', 'amax')]; Is = float(C['Is']); st = torch.tensor(((D['st'] - smean) / sstd).astype(np.float32), device=DEV)
    torch.manual_seed(seed)
    with torch.no_grad(): a = p.act(torch.tensor(F, device=DEV).float() / Is, st, TX, steps=NFE).cpu().numpy()
    return (a + 1) / 2 * (amax - amin) + amin
lab = D['lbl'][:, 2:8]; SEED = 1000003; R = {}
def err(c): return dict(trans=np.linalg.norm(c[:, :, :3] - lab[:, :, :3], axis=(1, 2)), rot=np.linalg.norm(c[:, :, 3:6] - lab[:, :, 3:6], axis=(1, 2)), grip=np.linalg.norm(c[:, :, 6] - lab[:, :, 6], axis=1))
for h in HEADS:
    p, C = p4data.build(h, DEV); R[h] = {}; c_nom = run(p, C, D['Fn'], SEED)[:, 2:8]; R[h]['nominal'] = err(c_nom); R[h]['nominal_cmd'] = c_nom
    c2 = run(p, C, D['Fn'], SEED + 7777)[:, 2:8]; R[h]['floor'] = dict(trans=np.linalg.norm(c_nom[:, :, :3] - c2[:, :, :3], axis=(1, 2)), rot=np.linalg.norm(c_nom[:, :, 3:6] - c2[:, :, 3:6], axis=(1, 2)), grip=np.linalg.norm(c_nom[:, :, 6] - c2[:, :, 6], axis=1))
    for k in range(K): c = run(p, C, D['Fm'][:, k], SEED)[:, 2:8]; R[h][f'moved{k}'] = err(c); R[h][f'moved{k}_cmd'] = c
    R[h]['label_to_nominal_cmd_all'] = None; print('head', h, 'done', flush=True)
# tables
task = D['task']; rows = D['row']; phase = D['phase']; pose = D['pose']; tasks = sorted(set(task.tolist())); rng = np.random.RandomState(20261218)
fam = lambda a, b, c: 'elevation' if b > 0 else 'azimuth' if (a != 0) else 'distance' if c != 100 else 'other'
def moved(h, comp): return np.stack([R[h][f'moved{k}'][comp] for k in range(K)], 1)  # (N, K)
POSEFAM = np.array([[fam(*pose[i, k]) for k in range(K)] for i in range(N)])
def boot(x, t):  # task bootstrap of the mean of per-task means
    pt = np.array([x[t == u].mean() for u in tasks]); bs = [pt[rng.randint(0, len(pt), len(pt))].mean() for _ in range(20000)]; return float(pt.mean()), [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], {int(u): float(v) for u, v in zip(tasks, pt)}, {int(u): float(np.delete(pt, i).mean()) for i, u in enumerate(tasks)}
T = {}
for comp in ('trans', 'rot', 'grip'):
    for h in HEADS:
        T[f'{h}|nominal|{comp}'] = boot(R[h]['nominal'][comp], task)[:3]; T[f'{h}|moved|{comp}'] = boot(moved(h, comp).mean(1), task)[:3]
        for ph, mk in (('pre-close', phase < 0), ('close', phase >= 0)):
            T[f'{h}|moved|{comp}|{ph}'] = boot(moved(h, comp).mean(1)[mk], task[mk])[:2] if len(set(task[mk])) > 3 else None
        for f in ('azimuth', 'elevation', 'distance'):
            v = np.array([moved(h, comp)[i][POSEFAM[i] == f].mean() if (POSEFAM[i] == f).any() else np.nan for i in range(N)]); mk = ~np.isnan(v)
            T[f'{h}|moved|{comp}|{f}'] = (boot(v[mk], task[mk])[:2] + (int(mk.sum()),)) if len(set(task[mk])) > 3 else None
    for (x, y) in [(a, b) for a in HEADS for b in HEADS if a < b]:
        for view in ('nominal', 'moved'):
            d = (R[y][view][comp] - R[x][view][comp]) if view == 'nominal' else (moved(y, comp) - moved(x, comp)).mean(1); T[f'diff {y} - {x}|{view}|{comp}'] = boot(d, task)
fl = {c: boot(R[HEADS[0]]['floor'][c], task)[:2] for c in ('trans', 'rot', 'grip')}
json.dump(dict(heads=HEADS, tables={k: v for k, v in T.items()}, floor=fl, n_rows=int(N), n_tasks=len(tasks), n_poses=K, per_row=dict(task=task.tolist(), row=rows.tolist(), phase=phase.tolist(), pose=pose.tolist(), **{f'{h}|{v}|{c}': (R[h][v][c].tolist()) for h in HEADS for v in ['nominal'] + [f'moved{k}' for k in range(K)] for c in ('trans', 'rot', 'grip')})), open(OUT, 'w'))
print('GATE translation error: floor (two noise draws, incumbent, nominal) %.3f' % fl['trans'][0])
for h in HEADS: print('GATE', h, 'nominal trans %.3f rot %.3f grip %.3f | moved trans %.3f [%.3f, %.3f] rot %.3f grip %.3f' % (T[f'{h}|nominal|trans'][0], T[f'{h}|nominal|rot'][0], T[f'{h}|nominal|grip'][0], T[f'{h}|moved|trans'][0], *T[f'{h}|moved|trans'][1], T[f'{h}|moved|rot'][0], T[f'{h}|moved|grip'][0]))
for k, v in T.items():
    if k.startswith('diff') and k.endswith('trans'): print('GATE', k, '%.3f [%.3f, %.3f]' % (v[0], *v[1]))
