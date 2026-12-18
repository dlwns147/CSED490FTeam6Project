# E-0042 analysis. analyze.py RESULT_DIR OUT_DIR [--boot 20000] [--partial]     (c<cell>_i<init>_<arm>.json / .npz from run_cell.py)
# y = success at the end. Per cell: mean over its 2 initial states. I = mean of PC-PP and CC-CP (near picture); S = mean of CP-PP and CC-PC (arrival state).
# Interval: two-sided 95% percentile bootstrap over cells, resampled within family, 20k, seed 20261218.
# Rule, in this order: BOTH if I and S have lower bounds > 0; IMAGE if only I has and the interval of I - S lies above 0; STATE if only S has and the
#   interval of S - I lies above 0; else OPEN. Applied to the 45 cells (V45) and to the 30 Background + Sensor cells (V30). The action follows V30; if
#   V30 and V45 differ no common action is taken. Camera alone: descriptive.
# rule_resolved = V30 is IMAGE, STATE or BOTH; rule_nogap = upper bound of CC - PP on the 30 cells < 10 points.
# Refuses: any missing or extra unit or arm, settings that differ from the registered ones, phases recomputed from the logs (phases.py on the logged
#   numbers) that differ from those used, a view that does not follow the arm, arms that do not start from the same state.
# --partial (smoke): the same checks on whatever complete units exist, timing and phase tables; no success figure of any kind is computed or printed.
import sys, os, re, json, glob, argparse, collections, numpy as np
C = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, C); from phases import Phase, dist_dest, Hold, R, OPEN
p = argparse.ArgumentParser(); p.add_argument('src'); p.add_argument('out'); p.add_argument('--boot', type=int, default=20000); p.add_argument('--partial', action='store_true'); a = p.parse_args()
N = json.load(open(C + '/panel.json')); FAM = {int(k): v for k, v in N['family'].items()}; ARMS = N['arms']; X = {}; BACK = 10
def recompute(Z, t, ph):
    ob = [dict(pos=Z['opos'][t, k], held=bool(Z['held'][t, k]), deliv=bool(Z['pred'][t, k]) and not bool(Z['held'][t, k]), c=Z['dpos'][t, k, :2], ax=Z['dax'][t, k], half=Z['dhalf'][t, k]) for k in range(Z['opos'].shape[1])]
    fx = [dict(xy=Z['fpos'][t, k, :2], done=bool(Z['fdone'][t, k])) for k in range(Z['fpos'].shape[1] if Z['fpos'].ndim == 3 else 0)]; return ph(Z['hand'][t, :2], float(Z['fing'][t, 0] - Z['fing'][t, 1]), ob, fx)
def runs(b):  # [start, end) of True runs
    e = np.flatnonzero(np.diff(np.r_[0, np.asarray(b, int), 0])); return list(zip(e[::2], e[1::2]))
def events(Z, J):
    """Grasp misses, releases and the first release's offset, from the log. A carry: a goal object held >= 5 steps and raised >= 3 cm. Its release: the hold ends; judged 10 steps later (or at the end).
    A missed grasp: fingers go below 4 cm and stay so >= 5 steps, no goal object held in that time, hand within 8 cm of an undelivered goal object and not nearer to a handle."""
    op = Z['fing'][:, 0] - Z['fing'][:, 1]; T = len(op); K = Z['opos'].shape[1]; ev = []; rel = []
    for s, e in runs(op < OPEN):
        if e - s < 5 or Z['held'][s:e].any(): continue
        h = Z['hand'][s, :2]; d = [np.hypot(*(Z['opos'][s, k, :2] - h)) for k in range(K) if not Z['pred'][s, k]]; f = [np.hypot(*(Z['fpos'][s, k, :2] - h)) for k in range(Z['fpos'].shape[1] if Z['fpos'].ndim == 3 else 0)]
        if d and min(d) <= R and not (f and min(f) < min(d)): ev.append((int(s), 'grasp'))
    for k in range(K):
        for s, e in runs(Z['held'][:, k]):
            if e - s < 5 or Z['opos'][s:e, k, 2].max() - Z['opos'][0, k, 2] < .03 or e >= T: continue
            q = min(e + BACK, T) - 1; o = Z['opos'][q, k]; c = Z['dpos'][q, k]; r = dict(t=int(e), obj=k, pred=bool(Z['pred'][q, k] or (e + BACK >= T and J['ok'])), hand_region=dist_dest(Z['hand'][e, :2], Z['dpos'][e, k, :2], Z['dax'][e, k], Z['dhalf'][e, k]), hand_centre=float(np.hypot(*(Z['hand'][e, :2] - Z['dpos'][e, k, :2]))), near=bool(Z['near'][max(e - 1, 0)]))
            r['offset_cm'] = 100 * float(abs(o[0] - c[0]) if 'cabinet' in J['dests'][k] else np.hypot(*(o[:2] - c[:2]))) if ('mug' in J['objs'][k] and 'plate' in J['dests'][k]) or 'cabinet' in J['dests'][k] else None
            rel.append(r)
            if not r['pred']: ev.append((int(e), 'placement'))
    rel.sort(key=lambda r: r['t']); return sorted(ev), rel
for f in sorted(glob.glob(a.src + '/c*_i*_*.json')):
    m = re.match(r'c(\d+)_i(\d+)_(PP|PC|CP|CC)\.json$', os.path.basename(f)); k = (int(m[1]), int(m[2]), m[3]); J = json.load(open(f)); Z = dict(np.load(f[:-5] + '.npz')); n = len(Z['near'])
    if (J['cell'], J['init'], J['arm']) != k: sys.exit(f'{f}: content does not match its name')
    if J['force'] != 1 or J['noise'] != 'own' or J['mode'] != 'region' or (not a.partial and J['seed'] != N['seed'] + J['init']): sys.exit(f'{f}: settings differ from the registered ones')
    op = Z['fing'][:, 0] - Z['fing'][:, 1]; HH = [Hold() for _ in range(Z['opos'].shape[1])]
    if any(h(Z['touch'][t, j], op[t], Z['opos'][t, j], Z['hand'][t]) != bool(Z['held'][t, j]) for t in range(n) for j, h in enumerate(HH)): sys.exit(f'{f}: held recomputed from the log differs from the one used')
    ph = Phase(J['mode']); bad = [t for t in range(n) if recompute(Z, t, ph) != (bool(Z['near'][t]), str(Z['cause'][t]))]
    if bad: sys.exit(f'{f}: phase recomputed from the log differs from the one used at {len(bad)} steps, first {bad[0]}')
    want = np.array(['PC'.index(k[2][int(x)]) for x in Z['near']]); chg = np.r_[False, np.diff(Z['near'].astype(int)) != 0]
    if not np.array_equal(want, Z['view']) or not np.array_equal(chg, Z['forced'].astype(bool)): sys.exit(f'{f}: view or forced decisions do not follow the phases')
    dt = Z['dec'][:, 0]
    if not set(np.flatnonzero(chg)) <= set(dt.tolist()) or not np.array_equal(want[dt], Z['dec'][:, 2]): sys.exit(f'{f}: a phase change without a decision, or a decision in the wrong view')
    ev, rel = events(Z, J); X[k] = dict(J=J, ok=int(J['ok']), ev=ev, rel=rel, start=np.concatenate([Z['hand'][0], Z['opos'][0].ravel()]), near=Z['near'].astype(bool), hand=Z['hand'], cause=Z['cause'], held=Z['held'].astype(bool), op=Z['fing'][:, 0] - Z['fing'][:, 1])
U = sorted({k[:2] for k in X}); want = sorted((c, i) for c in N['cells'] for i in N['inits'])
miss = [u + (m,) for u in (U if a.partial else want) for m in ARMS if u + (m,) not in X]; extra = [] if a.partial else [u for u in U if u not in set(want)]
if miss and not a.partial or extra: sys.exit(f'units differ from the registered panel: {len(miss)} episodes missing {miss[:6]}, extra units {extra[:6]}')
U = [u for u in U if all(u + (m,) in X for m in ARMS)]
pre = []
for u in U:
    if any(not np.allclose(X[u + (m,)]['start'], X[u + ('PP',)]['start'], atol=1e-9) for m in ARMS): sys.exit(f'{u}: the arms do not start from the same state')
    for x, y, ph in (('PP', 'PC', True), ('CP', 'CC', True), ('PP', 'CP', False), ('PC', 'CC', False)):  # identical until the first step of the phase in which the views differ
        A_, B_ = X[u + (x,)], X[u + (y,)]; w = np.flatnonzero(A_['near'] == ph); e = int(w[0]) + 1 if len(w) else min(len(A_['near']), len(B_['near'])); pre.append(len(A_['hand']) >= e and len(B_['hand']) >= e and np.abs(A_['hand'][:e] - B_['hand'][:e]).max() < 1e-9)
os.makedirs(a.out, exist_ok=True); L = []
def table(h, rows): return ['| ' + ' | '.join(h) + ' |', '|' + '---|' * len(h)] + ['| ' + ' | '.join(str(x) for x in r) + ' |' for r in rows] + ['']
md = lambda v: round(float(np.median(v)), 1) if len(v) else '-'
checks = dict(episodes=len(X), complete_units=len(U), phases_recomputed_equal=True, pairs_identical_until_views_differ=f'{sum(pre)} of {len(pre)}')
def forced():  # timing and phases only: no outcome
    return {m: dict(forced=md([X[u + (m,)]['J']['n_forced'] for u in U]), forced_max=max([X[u + (m,)]['J']['n_forced'] for u in U], default=0), dropped=md([X[u + (m,)]['J']['n_dropped'] for u in U]), decisions=md([X[u + (m,)]['J']['n_dec'] for u in U]), near_share=round(float(np.mean([X[u + (m,)]['near'].mean() for u in U])), 2) if U else None) for m in ARMS}
F = forced(); ftab = table(['arm', 'forced decisions, median', 'max', 'dropped, median', 'decisions, median', 'share of steps NEAR'], [[m] + list(F[m].values()) for m in ARMS])
if a.partial:
    sec = [X[k]['J']['s'] for k in X]; per = collections.defaultdict(list)
    for k in X: per[X[k]['J']['base']].append(k)
    rows = []
    for b, ks in sorted(per.items()):
        rl = [r for k in ks for r in X[k]['rel']]; cl = []; ms = []
        for k in ks:  # first closure: the fingers pass 4 cm, or a hold starts; NEAR at every step from the start of the closing (opening < 7 cm) to that step
            x = X[k]; q = np.flatnonzero((x['op'] < OPEN) | x['held'].any(1)); q = q[q > 0]; ms += [bool(x['near'][s:s + 5].all()) for s, w in x['ev'] if w == 'grasp']
            if len(q): s = e = int(q[0]); s = next((t + 1 for t in range(e - 1, -1, -1) if x['op'][t] >= .07), 0); cl.append(bool(x['near'][min(s, e):e + 1].all()))
        rows.append([b[:60], len(ks), len(cl), sum(cl), len(ms), sum(ms), len(rl), sum(r['near'] for r in rl), md([x for k in ks for x in [X[k]['J']['n_forced']]])])
    J_ = [x['J'] for x in X.values()]; F = dict(forced_median=md([j['n_forced'] for j in J_]), forced_max=max(j['n_forced'] for j in J_), dropped_median=md([j['n_dropped'] for j in J_]), decisions_median=md([j['n_dec'] for j in J_]), near_share=round(float(np.mean([x['near'].mean() for x in X.values()])), 2))  # arms pooled: lengths by arm would show success
    L = ['Smoke (--partial): no success figure is computed.', '', json.dumps(checks), '', 'All arms pooled: ' + json.dumps(F), ''] + table(['task', 'episodes', 'first closures', 'of them in NEAR', 'missed grasps', 'of them in NEAR (first 5 steps)', 'releases after a carry', 'of them in NEAR', 'phase changes per episode, median'], rows) + [f'Seconds per episode: median {md(sec)}, mean {np.mean(sec):.1f}, max {max(sec):.1f}.']
    json.dump(dict(checks=checks, forced=F), open(a.out + '/stage.json', 'w'), indent=1); open(a.out + '/stage.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L)); sys.exit(0)
Y = {(c, m): float(np.mean([X[(c, i, m)]['ok'] for i in N['inits']])) for c in N['cells'] for m in ARMS}
def effects(v):  # v: dict arm -> array over cells
    I = ((v['PC'] - v['PP']) + (v['CC'] - v['CP'])) / 2; S = ((v['CP'] - v['PP']) + (v['CC'] - v['PC'])) / 2; return dict(I=I, S=S, I_minus_S=I - S, gap=v['CC'] - v['PP'], interaction=v['CC'] - v['CP'] - v['PC'] + v['PP'])
def est(cells, Yv=Y):
    cells = sorted(cells); e = effects({m: np.array([Yv[c, m] for c in cells]) for m in ARMS}); rng = np.random.default_rng(20261218); fam = np.array([FAM[c] for c in cells]); ix = np.concatenate([np.flatnonzero(fam == f)[rng.integers(0, (fam == f).sum(), (a.boot, (fam == f).sum()))] for f in sorted(set(fam))], 1)
    return {k: dict(est=float(x.mean()), lo=float(np.percentile(x[ix].mean(1), 2.5)), hi=float(np.percentile(x[ix].mean(1), 97.5))) for k, x in e.items()} | dict(n=len(cells))
def rule(r):
    e = 1e-9; i, s = r['I']['lo'] > e, r['S']['lo'] > e
    return 'BOTH' if i and s else 'IMAGE' if i and r['I_minus_S']['lo'] > e else 'STATE' if s and r['I_minus_S']['hi'] < -e else 'OPEN'
c45 = N['cells']; c30 = [c for c in c45 if FAM[c] != 'Camera']; R45, R30 = est(c45), est(c30); V45, V30 = rule(R45), rule(R30); nogap = R30['gap']['hi'] < .10 - 1e-9
EST = {'V30 (Background + Sensor)': R30, 'V45 (all)': R45} | {f: est([c for c in c45 if FAM[c] == f]) for f in ('Background', 'Sensor', 'Camera')}
act = 'no common action: the two verdicts differ' if V30 != V45 else {'IMAGE': 'IMAGE: run the image probe before acting', 'STATE': 'STATE: run the coverage probe before acting', 'BOTH': 'BOTH: the larger effect first, quote I - S; the coverage probe before acting on the state part', 'OPEN': 'OPEN: no training on this account'}[V30]
# first failure in arm PP (descriptive: the group is chosen on an outcome, which pushes both effects up)
kind = {u: ('solved' if X[u + ('PP',)]['ok'] else (X[u + ('PP',)]['ev'] or [(0, 'other')])[0][1]) for u in U}; G = {}
for g in ('grasp', 'placement', 'other', 'solved'):
    us = [u for u in U if kind[u] == g]; cs = sorted({u[0] for u in us}); G[g] = dict(units=len(us), cells=len(cs))
    if us: Yg = {(c, m): float(np.mean([X[u + (m,)]['ok'] for u in us if u[0] == c])) for c in cs for m in ARMS}; G[g].update(est(cs, Yg))
off = {m: [r[0]['offset_cm'] for u in U for r in [X[u + (m,)]['rel']] if r and r[0]['offset_cm'] is not None] for m in ARMS}
with open(a.out + '/per_unit.jsonl', 'w') as fo:
    W = lambda **k: fo.write(json.dumps(dict(ran_on='sim', **k)) + '\n')
    for u in U:
        for m in ARMS:
            J = X[u + (m,)]['J']; by = dict(family=FAM[u[0]], task=J['base'][:48], first_failure_PP=kind[u]); W(metric='success', group=m, unit=f'c{u[0]}_i{u[1]}', value=X[u + (m,)]['ok'], by=by); W(metric='forced_decisions', group=m, unit=f'c{u[0]}_i{u[1]}', value=J['n_forced'], by=by)
    for mt, x in (('rule_resolved', V30 != 'OPEN'), ('rule_nogap', nogap)): W(metric=mt, group='V30', unit='rule', value=int(x)); W(metric=mt, group='OPEN', unit='rule', value=0)
with open(a.out + '/outputs.jsonl', 'w') as fo:
    for k, x in sorted(X.items()): fo.write(json.dumps(dict(cell=k[0], init=k[1], arm=k[2], family=FAM[k[0]], ok=x['ok'], t=x['J']['t'], events=x['ev'], releases=x['rel'], n_forced=x['J']['n_forced'], n_dec=x['J']['n_dec'], near_steps=x['J']['near_steps'])) + '\n')
json.dump(dict(V30=V30, V45=V45, action=act, nogap=bool(nogap), effects=EST, first_failure=G, checks=checks, forced=F, offset_first_release_cm={m: dict(n=len(v), median=md(v), share_3cm=float(np.mean(np.array(v) >= 3)) if v else None) for m, v in off.items()}), open(a.out + '/stage.json', 'w'), indent=1)
f = lambda r: f"{100*r['est']:+.1f} [{100*r['lo']:+.1f}, {100*r['hi']:+.1f}]"; K = ('I', 'S', 'I_minus_S', 'gap', 'interaction'); rate = lambda cs: [f'{100*np.mean([Y[c, m] for c in cs]):.1f}' for m in ARMS]
L = [f'Verdict on 30 cells: **{V30}**; on 45 cells: **{V45}**. {act}. No gap (upper bound of CC - PP < 10): {bool(nogap)}.', '', json.dumps(checks), '', 'Points, 95% cell bootstrap.', ''] + table(['cells', 'n', 'I near picture', 'S arrival state', 'I - S', 'CC - PP', 'interaction'], [[k, r['n']] + [f(r[x]) for x in K] for k, r in EST.items()])
L += ['Success %:', ''] + table(['cells', 'n'] + ARMS, [['30', 30] + rate(c30), ['45', 45] + rate(c45)] + [[x, 15] + rate([c for c in c45 if FAM[c] == x]) for x in ('Background', 'Sensor', 'Camera')] + [[b[:60], len(cs)] + rate(cs) for b in sorted({X[u + ('PP',)]['J']['base'] for u in U}) for cs in [sorted({u[0] for u in U if X[u + ('PP',)]['J']['base'] == b})]])
L += ['By first failure in PP (descriptive; groups chosen on an outcome):', ''] + table(['first failure', 'units', 'cells', 'I', 'S'], [[g, x['units'], x['cells']] + ([f(x['I']), f(x['S'])] if 'I' in x else ['-', '-']) for g, x in G.items()]) + ftab
L += ['Offset at the first release, cm (mug to plate centre; bowl sideways in the drawer):', ''] + table(['arm', 'releases', 'median', 'share >= 3 cm'], [[m, len(v), md(v), f'{np.mean(np.array(v) >= 3):.2f}' if v else '-'] for m, v in off.items()])
open(a.out + '/stage.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
