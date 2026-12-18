# p4 step 5 analysis (closed loop). usage: python cl_analyze.py CLDIR SPLIT INVENTORY OUT_PREFIX   (env_plus python; numpy only)
# Unit = (cell, init, arm). First close = the first run of >= 5 steps with the fingers below OPEN (phases.OPEN, 4 cm); it HOLDS if a goal object is held at any step of that run (analyze.py's missed-grasp rule: a run with no hold is a miss).
# Contrasts (per view): agree - plain, plain - incumbent, agree - incumbent. Task bootstrap of the mean of per-task means: 20,000 resamples of the tasks, seed 20261218; every leave-one-task-out value.
import sys, os, json, glob, re, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cc')); sys.path.insert(0, '/SSD/dl_imp_vla/work/E-0042/p4work/cc'); from phases import OPEN, R as NEAR_R
CL, SPLIT, INV, OUT = sys.argv[1:5]; S = json.load(open(SPLIT)); DEV = {d['id']: d for d in S['dev_cells']}; inv = json.load(open(INV)); DESC = {x['task']: x['desc'].lower().strip() for x in inv}
base2task = {}
for d in DEV.values():
    b = d['base']; txt = re.sub(r'^[A-Z]+(_[A-Z]+)?_SCENE\d+_', '', b).replace('_', ' ').lower()
    for t, ds in DESC.items():
        if ds == txt or ds.rstrip('.') == txt: base2task[b] = t
assert len(base2task) == len({d['base'] for d in DEV.values()}), base2task
TRAINED = {0, 1, 2, 4, 5, 6, 7}; HEADS = ['incumbent', 'plain', 'agree']
def runs(b):
    e = np.flatnonzero(np.diff(np.r_[0, np.asarray(b, int), 0])); return list(zip(e[::2], e[1::2]))
def unit(f):
    """Grasp attempts: runs of >= 5 steps with the fingers below OPEN that start after step 0 (the gripper may start closed) and either hold a goal object at some step, or are a miss by analyze.py's rule (hand within R of an undelivered goal object, no fixture nearer)."""
    J = json.load(open(f)); Z = np.load(f[:-5] + '.npz', allow_pickle=True); op = Z['fing'][:, 0] - Z['fing'][:, 1]; held = Z['held'].any(1); K = Z['opos'].shape[1]; at = []
    for s_, e_ in runs(op < OPEN):
        if e_ - s_ < 5 or s_ == 0: continue
        if held[s_:e_].any(): at.append((int(s_), int(e_), True)); continue
        h = Z['hand'][s_, :2]; d = [np.hypot(*(Z['opos'][s_, k, :2] - h)) for k in range(K) if not Z['pred'][s_, k]]; fx = [np.hypot(*(Z['fpos'][s_, k, :2] - h)) for k in range(Z['fpos'].shape[1] if Z['fpos'].ndim == 3 else 0)]
        if d and min(d) <= NEAR_R and not (fx and min(fx) < min(d)): at.append((int(s_), int(e_), False))
    return dict(ok=bool(J['ok']), t=int(J['t']), n_close=len(at), no_close=len(at) == 0, first_close_t=at[0][0] if at else None, first_close_holds=bool(at[0][2]) if at else False, n_miss=sum(1 for x in at if not x[2]), held_steps=int(held.sum()), capped=int(J['t']) >= 500)
U = []
for h in HEADS:
    for f in sorted(glob.glob(f'{CL}/{h}/c*_i*_*.json')):
        m = re.match(r'.*/c(\d+)_i(\d+)_(PP|CC)\.json', f); c, i, a = int(m[1]), int(m[2]), m[3]; d = DEV[c]
        U.append(dict(head=h, cell=c, init=i, arm=a, task=base2task.get(d['base']), seen=d['seen'], view=d['view'], **unit(f)))
json.dump(U, open(OUT + '_units.json', 'w')); rng = np.random.RandomState(20261218)
key = lambda u: (u['cell'], u['init'], u['arm'])
by = {h: {key(u): u for u in U if u['head'] == h} for h in HEADS}; print('units per head', {h: len(v) for h, v in by.items()})
def contrast(x, y, arm, metric, sel=lambda u: True):
    ks = [k for k in by[x] if k in by[y] and k[2] == arm and sel(by[x][k])]; t = np.array([by[x][k]['task'] for k in ks]); d = np.array([float(by[x][k][metric]) - float(by[y][k][metric]) for k in ks])
    if not len(ks): return None
    tasks = sorted(set(t.tolist())); pt = np.array([d[t == u].mean() for u in tasks]); bs = np.array([pt[rng.randint(0, len(pt), len(pt))].mean() for _ in range(20000)])
    return dict(n_units=len(ks), n_tasks=len(tasks), diff=float(pt.mean()), pooled=float(d.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], loto={int(u): float(np.delete(pt, i).mean()) for i, u in enumerate(tasks)}, per_task={int(u): float(v) for u, v in zip(tasks, pt)})
R = {}
for arm, vn in (('PP', 'moved'), ('CC', 'nominal')):
    for metric in ('first_close_holds', 'ok'):
        for (x, y) in (('agree', 'plain'), ('plain', 'incumbent'), ('agree', 'incumbent')):
            for sname, sel in (('all', lambda u: True), ('seen', lambda u: u['seen']), ('new', lambda u: not u['seen']), ('trained_tasks', lambda u: u['task'] in TRAINED), ('untrained_tasks', lambda u: u['task'] not in TRAINED), ('hold_visible_tasks', lambda u: u['task'] not in (0, 7))):  # hold_visible_tasks: post hoc, after the nominal view showed no hold detected on tasks 0 and 7 (soup cans) although the incumbent succeeds there
                R[f'{vn}|{metric}|{x} - {y}|{sname}'] = contrast(x, y, arm, metric, sel)
level = {}
for h in HEADS:
    for arm in ('PP', 'CC'):
        us = [u for u in U if u['head'] == h and u['arm'] == arm]
        for sname, sel in (('all', lambda u: True), ('seen', lambda u: u['seen']), ('new', lambda u: not u['seen']), ('trained_tasks', lambda u: u['task'] in TRAINED), ('untrained_tasks', lambda u: u['task'] not in TRAINED), ('hold_visible_tasks', lambda u: u['task'] not in (0, 7))):
            v = [u for u in us if sel(u)]; level[f'{h}|{arm}|{sname}'] = dict(n=len(v), first_close_holds=float(np.mean([u['first_close_holds'] for u in v])) if v else None, ok=float(np.mean([u['ok'] for u in v])) if v else None, no_close=float(np.mean([u['no_close'] for u in v])) if v else None, mean_closes=float(np.mean([u['n_close'] for u in v])) if v else None, mean_misses=float(np.mean([u['n_miss'] for u in v])) if v else None, capped=float(np.mean([u['capped'] for u in v])) if v else None)
json.dump(dict(contrasts=R, levels=level), open(OUT + '_stats.json', 'w'), indent=1)
f = lambda v: 'n/a' if v is None else '%.3f' % v
print('LEVELS (first-close-holds / success / no-close / mean closes / capped)')
for k, v in level.items():
    if k.endswith(('|all', '|seen', '|new', '|hold_visible_tasks', '|trained_tasks', '|untrained_tasks')): print('LVL', k, v['n'], f(v['first_close_holds']), f(v['ok']), f(v['no_close']), f(v['mean_closes']), f(v['capped']))
for k, v in R.items():
    if v and k.split('|')[3] in ('all', 'seen', 'new', 'hold_visible_tasks', 'trained_tasks', 'untrained_tasks') and k.split('|')[1] == 'first_close_holds': print('CON', k, 'n', v['n_units'], 'tasks', v['n_tasks'], '%+.3f [%+.3f, %+.3f]' % (v['diff'], *v['ci']), 'pooled %+.3f' % v['pooled'])
for k, v in R.items():
    if v and k.split('|')[3] in ('all', 'hold_visible_tasks') and k.split('|')[1] == 'ok': print('CON', k, 'n', v['n_units'], '%+.3f [%+.3f, %+.3f]' % (v['diff'], *v['ci']))
