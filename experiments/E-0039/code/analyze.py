# E-0039 analysis. analyze.py RESULT_DIR OUT_DIR [--boot 20000] [--partial]   (files COND_ARM_tTASK_iINIT0.json from rt_eval_e39.py)
# G = first-grasp success (first_grasp.py). Per policy P (OURS, TV), units paired over the four cells of P:
#   A = [G(fast) - G(pause)] moving - [G(fast) - G(pause)] speed 0;   D = G(fast) - G(pause) moving. Mean over tasks of per-task unit means.
# Interval: two-sided 95%, percentile bootstrap of units within task (20k, seed 20261201), tasks equal and fixed. t over tasks: reported only.
# Per policy (prereg revision after review_1): TIMING if A lower > 0, D lower > 0 and the A estimate stays >= +5 pp after dropping the task that
#   lowers it most; NOT-TIMING if not TIMING and A upper < +17 pp and D upper < +17 pp; else OPEN.
# Experiment, in this order: WIN both TIMING; KILL if TV NOT-TIMING and OURS not TIMING; else INCONCLUSIVE.
# Gates: launch or stuck episodes <= 10% in each of the 8 decision cells; and the verdict without affected units (a unit with such an event in any
#   of the four decision cells of P is removed from P's four cells) must be the same; else INCONCLUSIVE.
# OURS-async (fast arm of E-0038) is a reference: in the tables, never in the rule or the gates.
# Units must be the same in all 10 cells and equal the panel (results/m2_ranges.json, init 20-49, span >= 5 cm); else it stops. --partial: smoke,
#   only "same units in all cells" is checked. Every sync episode must show hold = d and d + E steps between observations; else it stops.
import sys, os, re, json, glob, argparse, collections, numpy as np
C = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, C); from first_grasp import first_grasp
p = argparse.ArgumentParser(); p.add_argument('src'); p.add_argument('out'); p.add_argument('--boot', type=int, default=20000); p.add_argument('--partial', action='store_true'); a = p.parse_args()
POL = ('OURS', 'TV'); TIM = ('fast', 'pause'); CON = ('mov', 's0'); DT = 0.05; CAP = 1200; X = {}
SY = lambda p, d, E: dict(policy=p, mode='sync', d=d, E=E, dauto=0); FLAG = {'OURSfast': SY('sp', 1, 8), 'OURSpause': SY('sp', 24, 8), 'TVfast': SY('remote', 1, 12), 'TVpause': SY('remote', 24, 12), 'OURSasync': dict(policy='sp', mode='async', d=2, E=8, dauto=1)}
for f in sorted(glob.glob(a.src + '/*.json')):
    m = re.match(r'(mov|s0)_(OURS|TV)(fast|pause|async)_t(\d+)_i(\d+)\.json$', os.path.basename(f))
    if not m: continue
    c, P, T, t, i0 = m[1], m[2], m[3], int(m[4]), int(m[5]); d = json.load(open(f)); ar = d['args']
    bad = {k: ar.get(k) for k, v in FLAG[P + T].items() if ar.get(k) != v}
    if bad or ar['v'] != (10 if c == 'mov' else 0): sys.exit(f'{f}: timing flags differ from the arm: {bad} v {ar["v"]}')
    for r in d['rows']:
        e = r['m']['ev']; L = first_grasp(r); A = r['m']['arr']; n = r['t']; h = [y - x for x, y in A]; k = (P, T, c, t, i0 + r['ep'])
        if k in X: sys.exit(f'duplicate unit {k}')
        q = dict(G=int(L['ok']), ok=int(bool(r['ok'])), s=(r['t_ok'] if r['ok'] else n) * DT, flag=int(e['n_launch'] > 0 or e['stuck']['n'] > 0), launch=int(e['n_launch'] > 0), stuck=int(e['stuck']['n'] > 0), pre=int(bool(e['launch_pre'])), holds=r['holds'], n_dec=len(A), delay=sorted(set(h)), seed=ar['seed'] + r['ep'], lab=L)
        if T != 'async':  # only the hold may differ between the arms of a policy
            o = [x for x, _ in A]; w = FLAG[P + T]
            if set(h) - {w['d']} or set(np.diff(o)) - {w['d'] + w['E']}: sys.exit(f'{f} init {k[4]}: hold {set(h)}, steps between observations {set(np.diff(o))}, expected {w["d"]} and {w["d"] + w["E"]}')
        q['acts_per_dec'] = float(np.median(np.diff([y for _, y in A])) - (h[0] if T != 'async' else 0)) if len(A) > 1 else None
        tc = L['t_close']; mt = r['mtr']
        if tc is not None and L.get('obs'):
            o = [x for x in A if x[1] <= tc][-1]; y = [w[2] for w in mt[o[0]:o[1] + 1]]; q['pause_net'] = y[-1] - y[0]; q['pause_path'] = float(np.abs(np.diff(y)).sum()); q['dir'] = int(np.sign(round(L['now'][1] - L['start'][1], 3))) if c == 'mov' else 0
        X[k] = q
dcells = [(P, T, c) for P in POL for T in TIM for c in CON]; cells = dcells + [('OURS', 'async', c) for c in CON]; U = {z: {k[3:] for k in X if k[:3] == z} for z in cells}; units = sorted(set.union(*U.values()))
miss = {'/'.join(z): sorted(set(units) - U[z]) for z in cells if set(units) - U[z]}
if miss: sys.exit(f'cells do not hold the same units, missing: {miss}')
if not a.partial:
    want = sorted((int(t), q['init']) for t, v in json.load(open(C + '/../results/m2_ranges.json'))['tasks'].items() for q in v['per_init'] if 20 <= q['init'] < 50 and q['hi'] - q['lo'] >= .05)
    if units != want: sys.exit(f'units differ from the panel: missing {sorted(set(want) - set(units))}, extra {sorted(set(units) - set(want))}')
for u in units:
    if len({X[z + u]['seed'] for z in cells}) > 1: sys.exit(f'seed differs between cells at {u}')
from scipy.stats import t as tdist
def est(val, us):  # val(u) -> number; mean over tasks of task means, bootstrap of units within task, t over tasks
    by = collections.defaultdict(list); [by[u[0]].append(val(u)) for u in us]
    if not by: return None
    rng = np.random.default_rng(20261201); M = {t: np.array(v, float) for t, v in sorted(by.items())}; tm = np.array([v.mean() for v in M.values()])
    B = np.mean([v[rng.integers(0, len(v), (a.boot, len(v)))].mean(1) for v in M.values()], 0); k = len(tm); s = tm.std(ddof=1) / k ** .5 if k > 1 else np.nan; q = tdist.ppf(.975, k - 1) if k > 1 else np.nan
    return dict(est=float(tm.mean()), lo=float(np.percentile(B, 2.5)), hi=float(np.percentile(B, 97.5)), se=float(B.std()), t_lo=float(tm.mean() - q * s), t_hi=float(tm.mean() + q * s), per_task={t: float(v.mean()) for t, v in M.items()}, n=len(us))
dif = lambda P, c, key: (lambda u: X[(P, 'fast', c) + u][key] - X[(P, 'pause', c) + u][key])
def policy(P, us, key='G'):
    m, s = dif(P, 'mov', key), dif(P, 's0', key); return dict(A=est(lambda u: m(u) - s(u), us), D=est(m, us), S=est(s, us))
def status(R):  # (status, note)
    A, D = R['A'], R['D']; e = 1e-9
    if A is None: return 'OPEN', 'no units left'
    tm = list(A['per_task'].values()); R['A_min_without_one_task'] = lo1 = min(np.mean(tm[:i] + tm[i+1:]) for i in range(len(tm))) if len(tm) > 1 else float('nan'); ci = A['lo'] > e and D['lo'] > e
    if ci and lo1 >= .05 - e: return 'TIMING', ''
    if A['hi'] < .17 - e and D['hi'] < .17 - e: return 'NOT-TIMING', ''
    return 'OPEN', 'carried by one task' if ci else 'pause costs grasps regardless of motion' if A['hi'] < .17 - e and D['lo'] > e else ''
verdict = lambda S: 'WIN' if S['OURS'][0] == S['TV'][0] == 'TIMING' else 'KILL' if S['TV'][0] == 'NOT-TIMING' and S['OURS'][0] != 'TIMING' else 'INCONCLUSIVE'
aff = {P: [u for u in units if any(X[(P, T, c) + u]['flag'] for T in TIM for c in CON)] for P in POL}
R1 = {P: policy(P, units) for P in POL}; R2 = {P: policy(P, [u for u in units if u not in aff[P]]) for P in POL}; S1, S2 = ({P: status(R[P]) for P in POL} for R in (R1, R2)); V1, V2 = verdict(S1), verdict(S2)
rate = {'|'.join((P + '-' + T, c)): float(np.mean([X[(P, T, c) + u]['flag'] for u in units])) for P, T, c in cells}; gate = all(v <= .10 + 1e-9 for k, v in rate.items() if 'async' not in k)
V = V1 if gate and V1 == V2 else 'INCONCLUSIVE'; why0 = ['smoke (--partial): no verdict; the rule alone would read ' + V] if a.partial else []; V = 'NONE' if a.partial else V; why = why0 + ([] if gate else ['a cell has > 10% launch or stuck episodes']) + ([] if V1 == V2 else [f'without affected units the verdict is {V2}, primary {V1}'])
[q.__setitem__('G1', int(q['G'] or q['lab']['kind'] == 'lifted without two fingers')) for q in X.values()]; RL = {P: policy(P, units, 'G1') for P in POL}
R60 = {P: policy(P, units, 'ok') for P in POL}
# hand-to-bowl error at the first close: offset hand - bowl minus the policy's own usual offset (median per policy and task over speed-0 episodes with a good first grasp)
nom = {}
for P in POL:
    for t in {u[0] for u in units}:
        o = [np.subtract(q['lab']['hand'], q['lab']['now']) for T in TIM for u in units if u[0] == t for q in [X[(P, T, 's0') + u]] if q['G'] and q['lab']['t_close'] is not None]; nom[P, t] = np.median(o, 0) if o else None
def err(z, u, ref):
    L = X[z + u]['lab']; n0 = nom[z[0], u[0]]; return None if L['t_close'] is None or n0 is None or L.get(ref) is None else 100 * float(np.linalg.norm(np.subtract(L['hand'], L[ref]) - n0))
med = lambda v: (lambda w: round(float(np.median(w)), 2) if w else None)([x for x in v if x is not None])
tab = {}
for z in cells:
    Q = {u: X[z + u] for u in units}; v = list(Q.values()); cm = lambda k: med([100 * abs(q[k]) if k in q else None for q in v])
    tab[' '.join((z[0] + '-' + z[1], z[2]))] = dict(n=len(v), first_grasp=sum(q['G'] for q in v), one_finger_lifts=sum(q['G1'] - q['G'] for q in v), success=sum(q['ok'] for q in v), robot_s=round(sum(q['s'] for q in v), 1), per_min=round(60 * (sum(q['ok'] for q in v) + .5) / sum(q['s'] for q in v), 2),
        launch=sum(q['launch'] for q in v), launch_before_contact=sum(q['pre'] for q in v), stuck=sum(q['stuck'] for q in v), kind=dict(collections.Counter(q['lab']['kind'] for q in v)), delays=sorted({d for q in v for d in q['delay']}), acts_per_decision=med([q['acts_per_dec'] for q in v]),
        err_now=med([err(z, u, 'now') for u in units]), err_obs=med([err(z, u, 'obs') for u in units]), err_start=med([err(z, u, 'start') for u in units]), obs_age_ticks=med([q['lab'].get('obs_age') for q in v]), t_close_s=med([q['lab']['t_close'] * DT if q['lab']['t_close'] is not None else None for q in v]),
        pause_net_cm=cm('pause_net'), pause_path_cm=cm('pause_path'), first_grasp_by_dir={str(d): [sum(q['G'] for q in v if q.get('dir') == d), sum(q.get('dir') == d for q in v)] for d in (-1, 0, 1)}, first_grasp_by_task={str(t): [sum(Q[u]['G'] for u in units if u[0] == t), sum(u[0] == t for u in units)] for t in sorted({u[0] for u in units})})
os.makedirs(a.out, exist_ok=True)
with open(a.out + '/per_unit.jsonl', 'w') as fo:
    for k, q in sorted(X.items()):
        by = dict(task=str(k[3]), policy=k[0], timing=k[1], cond=k[2], belt_dir=str(q.get('dir')))
        for mt, v in (('first_grasp', q['G']), ('success_60s', q['ok']), ('episode_s', q['s'])): fo.write(json.dumps(dict(ran_on='sim', metric=mt, group=f'{k[0]}-{k[1]}|{k[2]}', unit=f't{k[3]}_i{k[4]}', value=v, by=by)) + '\n')
    for mt, x in (('rule_win', V == 'WIN'), ('rule_kill', V == 'KILL')):
        for g, v in (('OURS', int(x)), ('TV', 0)): fo.write(json.dumps(dict(ran_on='sim', metric=mt, group=g, unit='rule', value=v)) + '\n')
with open(a.out + '/outputs.jsonl', 'w') as fo:
    for k, q in sorted(X.items()): fo.write(json.dumps(dict(policy=k[0], timing=k[1], cond=k[2], task=k[3], init=k[4], **q)) + '\n')
json.dump(dict(verdict=V, why=why, primary=dict(verdict=V1, status=S1, res=R1), sensitivity=dict(verdict=V2, status=S2, res=R2, removed=aff), gate_ok=gate, event_rate=rate, success60=R60, one_finger_counted=RL, cells=tab), open(a.out + '/stage.json', 'w'), indent=1)
f = lambda r: '-' if r is None else f"{100*r['est']:+.1f} [{100*r['lo']:+.1f}, {100*r['hi']:+.1f}]"; ft = lambda r: '-' if r is None else f"[{100*r['t_lo']:+.1f}, {100*r['t_hi']:+.1f}]"
L = [f'Verdict: **{V}**' + (' (' + '; '.join(why) + ')' if why else ''), '', f'{len(units)} units per cell. Values in pp, 95% intervals.', '']
for nm, R, S in (('Primary', R1, S1), ('Without affected units', R2, S2)):
    L += [nm + ':', '| policy | units | A (moving minus speed 0) | t over tasks | fast - pause, moving | fast - pause, speed 0 | A per task (0, 1, 2, 6, 8) | A without the top task | status |', '|---|---|---|---|---|---|---|---|---|']
    L += [f"| {P} | {R[P]['A']['n'] if R[P]['A'] else 0} | {f(R[P]['A'])} | {ft(R[P]['A'])} | {f(R[P]['D'])} | {f(R[P]['S'])} | {' '.join(f'{100*v:+.0f}' for v in R[P]['A']['per_task'].values()) if R[P]['A'] else '-'} | {100*R[P].get('A_min_without_one_task', float('nan')):+.1f} | {S[P][0]}{' (' + S[P][1] + ')' if S[P][1] else ''} |" for P in POL] + ['']
L += ['Success at 60 s (no decision): ' + '; '.join(f"{P} A {f(R60[P]['A'])}, moving {f(R60[P]['D'])}" for P in POL), 'If lifts held by one finger only counted as grasps (no decision): ' + '; '.join(f"{P} A {f(RL[P]['A'])}, moving {f(RL[P]['D'])}" for P in POL), '']
K = ['n', 'first_grasp', 'one_finger_lifts', 'success', 'per_min', 'launch', 'launch_before_contact', 'stuck', 'delays', 'acts_per_decision', 'err_now', 'err_obs', 'err_start', 'obs_age_ticks', 't_close_s', 'pause_net_cm', 'pause_path_cm', 'first_grasp_by_dir', 'first_grasp_by_task', 'kind']
L += ['| cell | ' + ' | '.join(K) + ' |', '|' + '---|' * (len(K) + 1)] + [f'| {c} | ' + ' | '.join(str(v[k]) for k in K) + ' |' for c, v in tab.items()]
open(a.out + '/stage.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
