# E-0038 analysis (prereg revisions after review_2 and its re-check). Usage: python analyze.py RESULT_DIR OUT_DIR [--gated M1,M2] [--fams M1,M2]
#   [--tasks1 .. --eps1 .. --tasks2 .. --eps2 .. --init0 ..]   (defaults = the registered panel: M1 90 units, M2 100 minus the dropped ones)
# RESULT_DIR: per-job jsons FAM_COND_ARM_tTASK_iINIT0.json (FAM M1/M2, COND mov/s0, ARM OURS/N/TV/PI0), rows[] from rt_eval_e38.py.
# --fams = families that were run; --gated = families that passed every gate and decide (default: all of --fams).
# Episode: success = custom check passed (t_ok = last step of the 1.0 s window) within 1200 env steps (60 s); duration = t_ok or the steps run, x 0.05 s.
# A missing unit = a failure of 60 s (listed). Units: M2 without the units with a belt range < 5 cm (results/m2_ranges.json).
# DECISION, per gated family:
#   D = mean over eligible tasks of [(OURS - TV) success@60 s moving - (OURS - TV) success@60 s static]; eligible = both arms >= 50% at speed 0.
#   R_move = throughput ratio OURS / TV moving, all panel tasks, throughput = (successes + 0.5) / total time; margin = OURS - TV moving success, mean
#   over all panel tasks. Intervals: t over per-task values (D, margin); task-jackknife pseudo-values with the same t for log R_move.
#   UNDECIDED: < 4 eligible tasks, or both arms <= 10% moving success (mean over tasks).
#   GO: a decided family with D lower > 0, R_move lower > 1.25, margin lower > -10 pp (97.5% two-sided with two gated families, 95% with one);
#   RIVAL: no GO, no gated family UNDECIDED, D upper (95%) < +10 pp on every gated family; else INCONCLUSIVE. Strict inequalities.
#   Sensitivity: the same without every unit (removed from all four cells) with a launch or stuck event in OURS or TV; a different decision
#   makes the verdict INCONCLUSIVE.
# per_unit.jsonl: rule_go / rule_rival (0/1 for group OURS, 0 for TV, unit "rule"), the form scripts/score.py reads. I, R_static and the rest: reported only.
import sys, os, json, glob, re, argparse, numpy as np
from scipy.stats import t as tdist
ap = argparse.ArgumentParser(); ap.add_argument('res'); ap.add_argument('out'); ap.add_argument('--boot', type=int, default=20000); ap.add_argument('--seed', type=int, default=20261201)
ap.add_argument('--tasks1', default='0,1,2,3,4,5,6,7,9'); ap.add_argument('--eps1', type=int, default=10); ap.add_argument('--tasks2', default='0,1,2,6,8'); ap.add_argument('--eps2', type=int, default=20); ap.add_argument('--init0', type=int, default=0); ap.add_argument('--fams', default='M1,M2'); ap.add_argument('--gated', default=None); ap.add_argument('--ranges2', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results', 'm2_ranges.json'))
A = ap.parse_args(); os.makedirs(A.out, exist_ok=True)
CAP = 1200; DT = 0.05; ARMS = ('OURS', 'N', 'TV', 'PI0'); FAMS = tuple(A.fams.split(',')); GATED = FAMS if A.gated is None else tuple(x for x in A.gated.split(',') if x); assert set(GATED) <= set(FAMS); CONDS = {'mov': ARMS, 's0': ('OURS', 'TV')}
TK = {'M1': [int(x) for x in A.tasks1.split(',')], 'M2': [int(x) for x in A.tasks2.split(',')]}; NE = {'M1': A.eps1, 'M2': A.eps2}; EP = {f: range(A.init0, A.init0 + NE[f]) for f in NE}
DROP2 = {(int(t), p['init']) for t, v in json.load(open(A.ranges2))['tasks'].items() for p in v['per_init'] if p['hi'] - p['lo'] < 0.05}
UN = {f: {t: [e for e in EP[f] if f == 'M1' or (t, e) not in DROP2] for t in TK[f]} for f in NE}  # units per family and task
NU = {f: sum(len(v) for v in UN[f].values()) for f in FAMS}
TASKS = sorted({t for f in FAMS for t in TK[f]})
if glob.glob(os.path.join(A.res, 'GPU_LOST*')) and not os.environ.get('E38_ALLOW_LOST'): sys.exit('GPU_LOST marker in ' + A.res + ': unfinished run, resume it first (launch.sh)')
extra = []
def first(x): return x[0] if x else None
rows = {}
for f in sorted(glob.glob(os.path.join(A.res, '*.json'))):
    m = re.match(r'(M[12])_(mov|s0)_(OURS|N|TV|PI0)_t(\d+)_i(\d+)\.json$', os.path.basename(f))
    if not m: continue
    fam, cond, arm, task = m.group(1), m.group(2), m.group(3), int(m.group(4)); d = json.load(open(f)); assert d['args']['init0'] == int(m.group(5)), f
    for r in d['rows']:
        r['ep'] += d['args']['init0']  # ep = init state index
        if fam not in FAMS or task not in TK[fam] or r['ep'] not in UN[fam][task]: extra.append([fam, cond, arm, task, r['ep']]); continue
        M = r.get('m') or {}; ev = M.get('ev', {}); su = M.get('suc', {}); ok = bool(r['ok']) and r['t_ok'] is not None and r['t_ok'] <= CAP
        dur = (r['t_ok'] if ok else min(r['t'], CAP)) * DT
        ph = None
        if not ok:
            ph = 'approach' if (r['t_lift'] is None and r['dmin'] > 0.03) else 'grasp' if r['t_lift'] is None else 'transport' if (ev.get('c_bp') is None or (r.get('e33') or {}).get('drmin', 9) > 0.06) else 'place'
        mtr = r.get('mtr') or []; g2 = [int(x[31] and x[32]) for x in mtr] if mtr else []
        regr = sum(1 for i in range(1, len(g2)) if g2[i] and not g2[i - 1])
        sp = None
        if ok and len(mtr) >= 2:
            j = 8 if fam == 'M1' else 1; a_, b_ = mtr[-2], mtr[-1]; sp = round(float(np.hypot(b_[j] - a_[j], b_[j + 1] - a_[j + 1])) / DT, 4)
        closed_at_win = None
        if ok and mtr:
            ws = r['t_ok'] - 20; ws_row = [x for x in mtr if x[0] == ws]; closed_at_win = bool(ws_row and ws_row[0][27] > 0)
        oth = ev.get('oth_disp') or {}
        rows[(fam, cond, arm, task, r['ep'])] = dict(fam=fam, cond=cond, arm=arm, task=task, ep=r['ep'], ok=ok, t_ok=r['t_ok'] if ok else None, dur=dur, phase=ph,
            s20=ok and r['t_ok'] <= 400, s30=ok and r['t_ok'] <= 600, t_lift=r['t_lift'], holds=r['holds'], ninf=r['ninf'], n_rel=len(ev.get('rel', [])), off_rel1=first(ev.get('rel_off', [])),
            regrasp=regr, speed_at_ok=sp, n_goal_held=su.get('n_goal_held'), t_goal=su.get('t_goal'), lifted=su.get('lifted'), closed_at_window=closed_at_win, n_fast=ev.get('n_fast'), n_susp_g2=ev.get('n_susp_g2'),
            n_drive=ev.get('n_drive'), oth_moved_1cm=sum(1 for v in oth.values() if v > 0.01), n_po=ev.get('n_po'), n_launch=ev.get('n_launch'), t_launch=ev.get('t_launch'), launch_pre=bool(ev.get('launch_pre')), n_stuck=(ev.get('stuck') or {}).get('n', 0), stuck_steps=(ev.get('stuck') or {}).get('steps', 0), vmax_pre=ev.get('vmax_pre'), missing=False)
# expected units; missing -> failure of 60 s
missing = []
for fam in FAMS:
    for cond, arms in CONDS.items():
        for arm in arms:
            for t in TK[fam]:
                for e in UN[fam][t]:
                    k = (fam, cond, arm, t, e)
                    if k not in rows:
                        missing.append(k); rows[k] = dict(fam=fam, cond=cond, arm=arm, task=t, ep=e, ok=False, t_ok=None, dur=CAP * DT, phase='missing', s20=False, s30=False, missing=True)
with open(os.path.join(A.out, 'outputs.jsonl'), 'w') as fo:
    for k in sorted(rows): fo.write(json.dumps(rows[k]) + '\n')
with open(os.path.join(A.out, 'per_unit.jsonl'), 'w') as fo:
    for k in sorted(rows):
        r = rows[k]; u = f"{r['fam']}_t{r['task']}_e{r['ep']}"; g = f"{r['fam']}_{r['cond']}|{r['arm']}"; by = dict(family=r['fam'], cond=r['cond'], arm=r['arm'], task=str(r['task']))
        fo.write(json.dumps(dict(ran_on='sim', metric='success_60s', group=g, unit=u, value=float(r['ok']), by=by)) + '\n')
        fo.write(json.dumps(dict(ran_on='sim', metric='episode_s', group=g, unit=u, value=r['dur'], by=by)) + '\n')
rng = np.random.RandomState(A.seed)
def flagged(r): return bool((r.get('n_launch') or 0) > 0 or (r.get('n_stuck') or 0) > 0)
def tint(v, conf):
    """two-sided t interval over per-task values"""
    v = np.asarray(v, float); k = len(v)
    if k < 2: return None
    h = float(tdist.ppf(0.5 + conf / 2, k - 1) * v.std(ddof=1) / np.sqrt(k)); return [float(v.mean()) - h, float(v.mean()) + h]
def family(fam, U):
    """estimates of one family on the units U {task: [inits]}; tasks without units are left out"""
    ts = [t for t in TK[fam] if U[t]]; cells = [(c, a) for c, arms in CONDS.items() for a in arms]
    if not ts: return None
    g = lambda c, a, f: np.array([sum(f(rows[(fam, c, a, t, e)]) for e in U[t]) for t in ts], float)
    n = np.array([len(U[t]) for t in ts], float); S = {k: g(*k, lambda r: r['ok']) for k in cells}; T = {k: g(*k, lambda r: r['dur']) for k in cells}; p = {k: S[k] / n for k in cells}
    def lratio(x, y, add=0.5, keep=slice(None)):
        with np.errstate(divide='ignore', invalid='ignore'): return float(np.log((S[x][keep].sum() + add) / T[x][keep].sum()) - np.log((S[y][keep].sum() + add) / T[y][keep].sum()))
    def jack(f):
        """task jackknife of f(keep): estimate and pseudo-values"""
        k = len(ts); th = f(np.arange(k)); return th, [k * th - (k - 1) * f(np.delete(np.arange(k), j)) for j in range(k)] if k > 1 else [th]
    def lev(v, log=False):
        o = {}
        for nm, c in (('ci95', 0.95), ('ci975', 0.975)):
            q = tint(v, c); o[nm] = None if q is None else [float(np.exp(x)) for x in q] if log else q
        return o
    def rat(x, y):
        th, ps = jack(lambda keep: lratio(x, y, 0.5, keep)); return dict(est=float(np.exp(th)), **lev(ps, True))
    def dif(x, y): return dict(est=float((p[x] - p[y]).mean()), **lev(p[x] - p[y]))
    O, V, O0, V0 = ('mov', 'OURS'), ('mov', 'TV'), ('s0', 'OURS'), ('s0', 'TV')
    el = (p[O0] >= 0.5) & (p[V0] >= 0.5); d = (p[O] - p[V]) - (p[O0] - p[V0]); D = dict(est=float(d[el].mean()) if el.any() else None, **lev(d[el])) if el.any() else dict(est=None, ci95=None, ci975=None)
    why = [w for w, x in ((f'{int(el.sum())} eligible tasks (< 4)', el.sum() < 4), ('both arms <= 10% moving', p[O].mean() <= 0.10 and p[V].mean() <= 0.10)) if x]
    raw = lambda x, y: (lambda v: float(np.exp(v)) if np.isfinite(v) else None)(lratio(x, y, 0))
    # reported only: I with the task bootstrap used before review_2
    ix = rng.randint(0, len(ts), size=(A.boot, len(ts))); th = lambda k: (S[k][ix].sum(1) + 0.5) / T[k][ix].sum(1); bI = (th(O) / th(V)) / (th(O0) / th(V0)); bR = th(O) / th(V)
    Iraw = None if raw(O, V) is None or not raw(O0, V0) else raw(O, V) / raw(O0, V0)
    ret = lambda a: float(((60 - T[('mov', a)] / n).mean()) / max((60 - T[('s0', a)] / n).mean(), 1e-9))
    return dict(tasks=ts, units_per_task={str(t): len(U[t]) for t in ts}, n_units=int(n.sum()), eligible=[t for t, x in zip(ts, el) if x], undecided=why, D=D, D_per_task={str(t): float(x) for t, x in zip(ts, d)},
        D_all_tasks=dict(est=float(d.mean()), **lev(d)), R_move=rat(O, V), margin=dif(O, V), R_static=rat(O0, V0), I=dict(est=float(np.exp(lratio(O, V) - lratio(O0, V0))), boot95=[float(x) for x in np.percentile(bI, [2.5, 97.5])]), R_move_boot95=[float(x) for x in np.percentile(bR, [2.5, 97.5])],
        unsmoothed=dict(R_move=raw(O, V), R_static=raw(O0, V0), I=Iraw), count={f'{c}|{a}': [int(S[(c, a)].sum()), int(n.sum()), float(T[(c, a)].sum())] for c, a in cells}, time_retention={a: ret(a) for a in ('OURS', 'TV')},
        succ={f'{c}|{a}': float(S[(c, a)].sum() / n.sum()) for c, a in cells}, mean_s={f'{c}|{a}': float(T[(c, a)].sum() / n.sum()) for c, a in cells}, thr={f'{c}|{a}': float(60 * (S[(c, a)].sum() + 0.5) / T[(c, a)].sum()) for c, a in cells},
        sec=dict(N_minus_OURS=dif(('mov', 'N'), O), N_over_OURS=rat(('mov', 'N'), O), N_minus_TV=dif(('mov', 'N'), V), N_over_TV=rat(('mov', 'N'), V), PI0_minus_OURS=dif(('mov', 'PI0'), O), PI0_over_OURS=rat(('mov', 'PI0'), O)))
def decide(res):
    """(decision, per-family status) over the gated families"""
    if not GATED: return 'NO VERDICT (no family passed its gates)', {}
    ci = 'ci975' if len(GATED) == 2 else 'ci95'; st = {}
    for f in GATED:
        R = res[f]
        if R is None: st[f] = dict(status='UNDECIDED', why=['no units']); continue
        und = bool(R['undecided']); L = lambda d: d[ci][0] if d[ci] else -np.inf
        go = not und and L(R['D']) > 0 and L(R['R_move']) > 1.25 and L(R['margin']) > -0.10
        riv = not und and R['D']['ci95'][1] < 0.10
        st[f] = dict(status='UNDECIDED' if und else 'GO' if go else 'RIVAL' if riv else 'INCONCLUSIVE', why=R['undecided'], level=ci)
    v = [x['status'] for x in st.values()]
    return 'GO' if 'GO' in v else 'RIVAL' if all(x == 'RIVAL' for x in v) else 'INCONCLUSIVE', st
res = {f: family(f, UN[f]) for f in FAMS}; dec1, st1 = decide(res)
flag = {f: sorted({(t, e) for t in TK[f] for e in UN[f][t] for c in CONDS for a in ('OURS', 'TV') if flagged(rows[(f, c, a, t, e)])}) for f in FAMS}
pre = {f: sorted({(t, e) for t in TK[f] for e in UN[f][t] for c in CONDS for a in ('OURS', 'TV') if rows[(f, c, a, t, e)].get('launch_pre')}) for f in FAMS}
sens = {f: family(f, {t: [e for e in UN[f][t] if (t, e) not in flag[f]] for t in TK[f]}) for f in FAMS}; dec2, st2 = decide(sens)
dec = dec1 if dec1 == dec2 else 'INCONCLUSIVE'; names = '+'.join(GATED) or 'none'
gof = [f for f in GATED if st1[f]['status'] == 'GO'] if dec == 'GO' else []
text = f"{dec} (families that passed their gates: {names}" + (f"; GO on {'+'.join(gof)} only" if gof and len(gof) < len(GATED) else '') + ')' + (f'; primary {dec1}, without launch / stuck units {dec2}: they differ' if dec1 != dec2 else '')
with open(os.path.join(A.out, 'per_unit.jsonl'), 'a') as fo:
    if GATED:
        for m, x in (('rule_go', dec == 'GO'), ('rule_rival', dec == 'RIVAL')):
            for g, v in (('OURS', int(x)), ('TV', 0)): fo.write(json.dumps(dict(ran_on='sim', metric=m, group=g, unit='rule', value=v)) + '\n')
json.dump(dict(decision=dec, verdict=text, gated=list(GATED), primary=dict(decision=dec1, status=st1), sensitivity=dict(decision=dec2, status=st2, units_removed=flag, families=sens), prelaunch_units=pre, families=res, missing=[list(k) for k in missing], unexpected=extra), open(os.path.join(A.out, 'stage.json'), 'w'), indent=1)
json.dump(dict(decision=dec, rule_go=int(dec == 'GO'), rule_rival=int(dec == 'RIVAL'), n_missing=len(missing), **{f'{k}_{f}': res[f][k]['est'] for f in FAMS for k in ('D', 'R_move', 'margin', 'I')}), open(os.path.join(A.out, 'metrics.json'), 'w'))
# ---- report tables ----
q = lambda v, s, u: '-' if v is None else f"[{s*v[0]:{u}}, {s*v[1]:{u}}]"
F = lambda d: f"{d['est']:.2f} {q(d['ci95'], 1, '.2f')} / {q(d['ci975'], 1, '.2f')}"
Fp = lambda d: '-' if d['est'] is None else f"{100*d['est']:+.1f} {q(d['ci95'], 100, '+.1f')} / {q(d['ci975'], 100, '+.1f')}"
fams = list(FAMS)
L = [f'Verdict: **{text}**', '', f"Units per arm and condition: {', '.join(f'{f} {NU[f]}' for f in fams)}; units outside the panel ignored: {len(extra)}; missing units scored as 60 s failures: {len(missing)}. Intervals: 95% / 97.5% (t over tasks; R_move jackknife)."]
for nm, X, ST in (('Primary', res, st1), ('Without units with a launch or stuck event in OURS or TV', sens, st2)):
    L += ['', f'{nm}:', '| family | units | eligible tasks | D (pp) | R_move OURS/TV | OURS-TV success moving (pp) | status |', '|---|---|---|---|---|---|---|']
    for f in fams:
        R = X[f]; z = ST.get(f, dict(status='not gated in', why=[]))
        L.append(f"| {f} | {R['n_units']} | {R['eligible']} | {Fp(R['D'])} | {F(R['R_move'])} | {Fp(R['margin'])} | {z['status']} {'; '.join(z['why'])} |" if R else f'| {f} | 0 | | | | | no units |')
L += ['', 'Units removed in the sensitivity run: ' + '; '.join(f'{f} {len(flag[f])} {flag[f]}' for f in fams)]
L += ['', 'Reported only (no decision):', '| family | D all tasks (pp) | R_static | I [task bootstrap 95%] | unsmoothed R_move / R_static / I | time retention OURS / TV |', '|---|---|---|---|---|---|']
z = lambda x: 'undefined' if x is None else f'{x:.2f}'
for f in fams: R = res[f]; L.append(f"| {f} | {Fp(R['D_all_tasks'])} | {F(R['R_static'])} | {R['I']['est']:.2f} [{R['I']['boot95'][0]:.2f}, {R['I']['boot95'][1]:.2f}] | {z(R['unsmoothed']['R_move'])} / {z(R['unsmoothed']['R_static'])} / {z(R['unsmoothed']['I'])} | {R['time_retention']['OURS']:.2f} / {R['time_retention']['TV']:.2f} |")
L += ['', '| family | cond | arm | successes / units | robot s | success@60 s | mean episode s | (successes + 0.5) / min | episodes with a launch before / after gripper contact | with a stuck event |', '|---|---|---|---|---|---|---|---|---|---|']
for f in fams:
    for c, arms in CONDS.items():
        for a in arms:
            V = [x for k, x in rows.items() if k[:3] == (f, c, a)]; k = f'{c}|{a}'; n_ = res[f]['count'][k]
            L.append(f"| {f} | {c} | {a} | {n_[0]} / {n_[1]} | {n_[2]:.0f} | {100*res[f]['succ'][k]:.1f} | {res[f]['mean_s'][k]:.1f} | {res[f]['thr'][k]:.2f} | {sum(bool(x.get('launch_pre')) for x in V)} / {sum((x.get('n_launch') or 0) > 0 and not x.get('launch_pre') for x in V)} | {sum((x.get('n_stuck') or 0) > 0 for x in V)} |")
L += ['', 'Secondary, moving (no decision; success difference pp, throughput ratio):', '| family | N - OURS | N / OURS | N - TV | N / TV | PI0 - OURS | PI0 / OURS |', '|---|---|---|---|---|---|---|']
for f in fams: s = res[f]['sec']; L.append(f"| {f} | {Fp(s['N_minus_OURS'])} | {F(s['N_over_OURS'])} | {Fp(s['N_minus_TV'])} | {F(s['N_over_TV'])} | {Fp(s['PI0_minus_OURS'])} | {F(s['PI0_over_OURS'])} |")
L += ['', 'Breakdown per family x cond x arm (all tasks): success 20/30/60 s, t_ok median s, failure phase approach/grasp/transport/place/missing, releases per ep, first-release offset cm (median), re-grasps per ep, speed at success cm/s (median), successes with gripper closed at window start, episodes with goal-while-held, bowl launches per ep, grasp-suspended steps per ep, episodes with another object moved > 1 cm',
      '| fam | cond | arm | s20 | s30 | s60 | t_ok med | fail a/g/t/p/m | rel/ep | off_rel1 | regr/ep | v@ok | closed@win | goal-held eps | launches/ep | g2-susp/ep | oth>1cm eps |', '|' + '---|' * 17]
def md(x): x = [v for v in x if v is not None]; return f'{np.median(x):.1f}' if x else '-'
def mn(x): x = [v for v in x if v is not None]; return f'{np.mean(x):.1f}' if x else '-'
for f in fams:
    for c, arms in CONDS.items():
        for a in arms:
            V = [r for k, r in rows.items() if k[0] == f and k[1] == c and k[2] == a]; n = len(V)
            if not n: continue
            fl = [r for r in V if not r['ok']]
            L.append(f"| {f} | {c} | {a} | {100*np.mean([r['s20'] for r in V]):.0f} | {100*np.mean([r['s30'] for r in V]):.0f} | {100*np.mean([r['ok'] for r in V]):.0f} | {md([r['t_ok']*DT for r in V if r['ok']])} | "
                     + '/'.join(str(sum(r['phase'] == p for r in fl)) for p in ('approach', 'grasp', 'transport', 'place', 'missing'))
                     + f" | {mn([r.get('n_rel') for r in V])} | {md([100*r['off_rel1'] for r in V if r.get('off_rel1') is not None])} | {mn([r.get('regrasp') for r in V])} | {md([100*r['speed_at_ok'] for r in V if r.get('speed_at_ok') is not None])} | {sum(1 for r in V if r.get('closed_at_window'))} | {sum(1 for r in V if (r.get('n_goal_held') or 0) > 0)} | {mn([r.get('n_fast') for r in V])} | {mn([r.get('n_susp_g2') for r in V])} | {sum(1 for r in V if (r.get('oth_moved_1cm') or 0) > 0)} |")
L += ['', 'Per task success@60 s (%) / median t_ok (s):', '| fam | cond | arm | ' + ' | '.join(f't{t}' for t in TASKS) + ' |', '|---|---|---|' + '---|' * len(TASKS)]
for f in fams:
    for c, arms in CONDS.items():
        for a in arms:
            cs = []
            for t in TASKS:
                V = [r for k, r in rows.items() if k[:4] == (f, c, a, t)]
                cs.append(f"{100*np.mean([r['ok'] for r in V]):.0f}/{md([r['t_ok']*DT for r in V if r['ok']])}" if V else 'drop')
            L.append(f'| {f} | {c} | {a} | ' + ' | '.join(cs) + ' |')
if missing: L += ['', 'Missing units (scored as 60 s failures): ' + ', '.join('/'.join(map(str, k)) for k in missing[:50]) + (' ...' if len(missing) > 50 else '')]
open(os.path.join(A.out, 'stage.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
