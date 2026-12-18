# E-0038 analysis (throughput estimand, prereg rev after review_1). Usage: python analyze.py RESULT_DIR OUT_DIR [--tasks1 .. --eps1 .. --tasks2 .. --eps2 .. --init0 ..]  (defaults = the registered panel: M1 90 units, M2 100)
# RESULT_DIR: per-job jsons FAM_COND_ARM_tTASK_iINIT0.json (FAM M1/M2, COND mov/s0, ARM OURS/N/TV/PI0), rows[] from rt_eval_e38.py.
# Episode: success = custom check passed (rows[].ok; t_ok = last step of the 1.0 s window) within 1200 env steps (60 s, holds counted);
# duration = t_ok if success else steps run (cap 1200), x 0.05 s. Throughput = sum successes / sum durations (per minute).
# R = thr(OURS) / thr(TV) per condition; I = R_mov / R_s0. Task-cluster bootstrap (20k, seed 20261201): the same resampled tasks for every
# arm and condition of a family; two-sided 95% percentile bounds. A missing (fam, cond, arm, task, ep) is scored as a failure of 60 s (listed).
# Rule (per family): GO if on at least one family I_lo > 1.0 and R_mov_lo > 1.25 and (OURS - TV success@60 s, moving)_lo > -0.10;
# RIVAL if I_hi < 1.0 on both families; else INCONCLUSIVE. Strict inequalities (a bound exactly at a threshold fails).
import sys, os, json, glob, re, argparse, numpy as np
ap = argparse.ArgumentParser(); ap.add_argument('res'); ap.add_argument('out'); ap.add_argument('--boot', type=int, default=20000); ap.add_argument('--seed', type=int, default=20261201)
ap.add_argument('--tasks1', default='0,1,2,3,4,5,6,7,9'); ap.add_argument('--eps1', type=int, default=10); ap.add_argument('--tasks2', default='0,1,2,6,8'); ap.add_argument('--eps2', type=int, default=20); ap.add_argument('--init0', type=int, default=0)
A = ap.parse_args(); os.makedirs(A.out, exist_ok=True)
CAP = 1200; DT = 0.05; ARMS = ('OURS', 'N', 'TV', 'PI0'); FAMS = ('M1', 'M2'); CONDS = {'mov': ARMS, 's0': ('OURS', 'TV')}
TK = {'M1': [int(x) for x in A.tasks1.split(',')], 'M2': [int(x) for x in A.tasks2.split(',')]}; NE = {'M1': A.eps1, 'M2': A.eps2}; EP = {f: range(A.init0, A.init0 + NE[f]) for f in FAMS}
NU = {f: len(TK[f]) * NE[f] for f in FAMS}
TASKS = sorted(set(TK['M1']) | set(TK['M2']))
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
        if task not in TK[fam] or r['ep'] not in EP[fam]: extra.append([fam, cond, arm, task, r['ep']]); continue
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
            n_drive=ev.get('n_drive'), oth_moved_1cm=sum(1 for v in oth.values() if v > 0.01), n_po=ev.get('n_po'), missing=False)
# expected units; missing -> failure of 60 s
missing = []
for fam in FAMS:
    for cond, arms in CONDS.items():
        for arm in arms:
            for t in TK[fam]:
                for e in EP[fam]:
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
def cell(fam, cond, arm):
    """per task: (successes, seconds, n)"""
    ts = TK[fam]
    S = np.array([sum(rows[(fam, cond, arm, t, e)]['ok'] for e in EP[fam]) for t in ts], float)
    T = np.array([sum(rows[(fam, cond, arm, t, e)]['dur'] for e in EP[fam]) for t in ts], float)
    return ts, S, T
def thr(S, T): return 60.0 * S.sum(-1) / T.sum(-1)
res = {}
for fam in FAMS:
    ts = TK[fam]; nt = len(ts); ne = NE[fam]
    if nt == 0: continue
    idx = rng.randint(0, nt, size=(A.boot, nt))
    C = {(c, a): cell(fam, c, a) for c, arms in CONDS.items() for a in arms}
    def est(c, a, ix=None):
        _, S, T = C[(c, a)]
        return thr(S, T) if ix is None else 60.0 * S[ix].sum(1) / T[ix].sum(1)
    def ratio(c1, a1, c2, a2, ix=None):
        return est(c1, a1, ix) / est(c2, a2, ix)
    def sdiff(c, a1, a2, ix=None):
        _, S1, _ = C[(c, a1)]; _, S2, _ = C[(c, a2)]
        return (S1.sum() - S2.sum()) / (ne * nt) if ix is None else (S1[ix].sum(1) - S2[ix].sum(1)) / (ne * nt)
    def ci(fn):
        with np.errstate(divide='ignore', invalid='ignore'):
            pt = float(fn(None)); b = fn(idx); b = b[np.isfinite(b)]
        return dict(est=pt, lo=float(np.percentile(b, 2.5)) if len(b) else None, hi=float(np.percentile(b, 97.5)) if len(b) else None, nboot_finite=int(len(b)))
    R = dict(tasks=ts, n_units=ne * nt,
             thr={f'{c}|{a}': float(est(c, a)) for (c, a) in C}, succ={f'{c}|{a}': float(C[(c, a)][1].sum() / (ne * nt)) for (c, a) in C},
             mean_s={f'{c}|{a}': float(C[(c, a)][2].sum() / (ne * nt)) for (c, a) in C},
             R_mov=ci(lambda ix: ratio('mov', 'OURS', 'mov', 'TV', ix)), R_s0=ci(lambda ix: ratio('s0', 'OURS', 's0', 'TV', ix)),
             I=ci(lambda ix: ratio('mov', 'OURS', 'mov', 'TV', ix) / ratio('s0', 'OURS', 's0', 'TV', ix)),
             dsucc_mov=ci(lambda ix: sdiff('mov', 'OURS', 'TV', ix)),
             sec=dict(N_minus_OURS_succ=ci(lambda ix: sdiff('mov', 'N', 'OURS', ix)), N_over_OURS_thr=ci(lambda ix: ratio('mov', 'N', 'mov', 'OURS', ix)),
                      N_over_TV_thr=ci(lambda ix: ratio('mov', 'N', 'mov', 'TV', ix)), N_minus_TV_succ=ci(lambda ix: sdiff('mov', 'N', 'TV', ix)),
                      PI0_over_OURS_thr=ci(lambda ix: ratio('mov', 'PI0', 'mov', 'OURS', ix)), PI0_minus_OURS_succ=ci(lambda ix: sdiff('mov', 'PI0', 'OURS', ix)),
                      OURS_mov_over_s0_thr=ci(lambda ix: ratio('mov', 'OURS', 's0', 'OURS', ix)), TV_mov_over_s0_thr=ci(lambda ix: ratio('mov', 'TV', 's0', 'TV', ix))))
    gl = lambda d, k: d[k] is not None
    R['go'] = bool(gl(R['I'], 'lo') and R['I']['lo'] > 1.0 and R['R_mov']['lo'] is not None and R['R_mov']['lo'] > 1.25 and R['dsucc_mov']['lo'] is not None and R['dsucc_mov']['lo'] > -0.10)
    R['rival'] = bool(gl(R['I'], 'hi') and R['I']['hi'] < 1.0)
    res[fam] = R
fams = [f for f in FAMS if f in res]
dec = 'GO' if any(res[f]['go'] for f in fams) else 'RIVAL' if (len(fams) == 2 and all(res[f]['rival'] for f in fams)) else 'INCONCLUSIVE'
if len(fams) < 2 and dec != 'GO': dec = 'INCOMPLETE (' + dec + ' on ' + ','.join(fams) + ')'
json.dump(dict(decision=dec, go_families=[f for f in fams if res[f]['go']], families=res, missing=[list(k) for k in missing], unexpected=extra), open(os.path.join(A.out, 'stage.json'), 'w'), indent=1)
json.dump(dict(decision=dec, **{f'motion_interaction_I_{f}': res[f]['I']['est'] for f in fams}, **{f'R_mov_{f}': res[f]['R_mov']['est'] for f in fams}, n_missing=len(missing)), open(os.path.join(A.out, 'metrics.json'), 'w'))
# ---- report tables ----
F = lambda d: '-' if d is None or d.get('est') is None else (f"{d['est']:.2f} [{d['lo']:.2f}, {d['hi']:.2f}]" if d['lo'] is not None else f"{d['est']:.2f}")
Fp = lambda d: '-' if d is None or d.get('est') is None else (f"{100*d['est']:+.1f} [{100*d['lo']:+.1f}, {100*d['hi']:+.1f}]" if d['lo'] is not None else f"{100*d['est']:+.1f}")
L = [f'Decision: **{dec}**   (GO families: {[f for f in fams if res[f]["go"]]}; units M1 {NU["M1"]}, M2 {NU["M2"]} per arm and condition; units outside the panel ignored: {len(extra)}; missing units scored as 60 s failures: {len(missing)})', '',
     '| family | I = R_mov / R_s0 | R_mov OURS/TV | R_s0 OURS/TV | OURS-TV success@60 s mov (pp) | GO | RIVAL |', '|---|---|---|---|---|---|---|']
for f in fams: R = res[f]; L.append(f"| {f} | {F(R['I'])} | {F(R['R_mov'])} | {F(R['R_s0'])} | {Fp(R['dsucc_mov'])} | {R['go']} | {R['rival']} |")
L += ['', '| family | cond | arm | success@60 s | mean episode s | successes / min |', '|---|---|---|---|---|---|']
for f in fams:
    for c, arms in CONDS.items():
        for a in arms: k = f'{c}|{a}'; L.append(f"| {f} | {c} | {a} | {100*res[f]['succ'][k]:.1f} | {res[f]['mean_s'][k]:.1f} | {res[f]['thr'][k]:.2f} |")
L += ['', 'Secondary (no decision):', '| family | N-OURS succ pp | N/OURS thr | N/TV thr | N-TV succ pp | PI0/OURS thr | PI0-OURS succ pp | OURS mov/s0 thr | TV mov/s0 thr |', '|---|---|---|---|---|---|---|---|---|']
for f in fams:
    s = res[f]['sec']; L.append(f"| {f} | {Fp(s['N_minus_OURS_succ'])} | {F(s['N_over_OURS_thr'])} | {F(s['N_over_TV_thr'])} | {Fp(s['N_minus_TV_succ'])} | {F(s['PI0_over_OURS_thr'])} | {Fp(s['PI0_minus_OURS_succ'])} | {F(s['OURS_mov_over_s0_thr'])} | {F(s['TV_mov_over_s0_thr'])} |")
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
