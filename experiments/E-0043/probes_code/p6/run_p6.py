"""E-0043 p6: steps 2-4 over all moving episodes (and speed-0 controls). Run from experiments/E-0043 as a CPU job."""
import sys, json, collections
sys.path.insert(0, 'probes_code/p6')
import numpy as np
import p6_lib as L

OUT = 'results/probes/p6_out'; import os; os.makedirs(OUT, exist_ok=True)
ARMS = ['OURS', 'PI0', 'TV', 'TV0', 'TV7']
SEED = 20261218; NB = 20000
rng = np.random.default_rng(SEED)
S = {}   # summary
ATT = []; EPI = []
for arm in ARMS:
    for kind in ('mov', 's0'):
        for u in L.load_arm(arm, kind):
            att = L.episode_attempts(u)
            for a in att:
                a2 = {k: v for k, v in a.items() if k not in ('src', 'src_f', 'hand_info')}
                if a.get('src_f'): a2.update({'sf_s': a['src_f']['s'], 'sf_i': a['src_f']['i'], 'sf_age': a['src_f']['age_obs'], 'sf_dd': a['src_f']['dd']})
                if a.get('src'): a2.update({'s_s': a['src']['s'], 's_i': a['src']['i']})
                if a.get('hand_info'): a2['hand_info'] = a['hand_info']
                ATT.append(a2)
            EPI.append(dict(arm=arm, kind=kind, task=u['task'], init=u['init'], ep=u['ep'], ok=bool(u['row']['ok']), att=att))
with open(f'{OUT}/attempts.jsonl', 'w') as f:
    for a in ATT: f.write(json.dumps(a) + '\n')
print('attempts', len(ATT), 'episodes', len(EPI), flush=True)

def sel(arm, kind='mov'): return [e for e in EPI if e['arm'] == arm and e['kind'] == kind]
def place(att): return [a for a in att if a.get('stay_end') not in (None, 'none') and a.get('j_free') is not None]

# ---------- source identification coverage ----------
cov = {}
for arm in ARMS:
    A = [a for e in sel(arm) for a in e['att'] if a.get('j_free') is not None]
    P = [a for a in A if a.get('stay_end') not in (None, 'none')]
    cov[arm] = dict(releases=len(A), placements=len(P), src_f_found=sum('sf_s' in a for a in P), src_found=sum('s_s' in a for a in P),
                    dd_unknown=sum(a.get('sf_i') is None and 'sf_s' in a for a in P))
S['coverage'] = cov

# ---------- step 2: attempts table summary per arm ----------
def q(x, p): return float(np.percentile(x, p)) if len(x) else None
T2 = {}
for arm in ARMS:
    E_ = sel(arm); fails = [e for e in E_ if not e['ok']]
    T2[arm] = dict(n=len(E_), fails=len(fails), by_task_fail=dict(collections.Counter(e['task'] for e in fails)))
    # per failed episode: end cause of last / longest interval, any hand
    lab = collections.Counter(); lab_long = collections.Counter(); anyhand = 0; hm = collections.Counter(); bridge = 0; bridge_light = 0; nh = 0
    first_end = collections.Counter()
    for e in fails:
        pa = place(e['att'])
        if not pa: lab['no_release' if not e['att'] else 'no_stay'] += 1; lab_long['no_release' if not e['att'] else 'no_stay'] += 1; first_end['none'] += 1; continue
        lab[pa[-1]['stay_end']] += 1; lab_long[max(pa, key=lambda a: a['stay_s'])['stay_end']] += 1; first_end[pa[0]['stay_end']] += 1
        h = [a for a in pa if a['stay_end'] == 'hand']
        if h: anyhand += 1
        for a in h:
            nh += 1; hm[a['hand_mode']] += 1; bridge += int(a['bridge_pass']); bridge_light += int(a['bridge_pass'] and a['push_dx'] < 0.005 and a['vrel_c5'] < 0.02)
    T2[arm].update(last_end=dict(lab), longest_end=dict(lab_long), first_end=dict(first_end), eps_with_hand_end=anyhand, hand_ended_intervals=nh, hand_modes=dict(hm), bridge_pass=bridge, bridge_light=bridge_light)
    # attempts: phase and offsets for placements; success vs failure episodes
    for ok in (True, False):
        P = [a for e in E_ if e['ok'] == ok for a in place(e['att'])]
        ex = np.array([a['e_ax'] for a in P]); ec = np.array([a['e_ac'] for a in P])
        T2[arm]['place_ok%d' % ok] = dict(n=len(P), e_ax_abs_med=q(np.abs(ex), 50), e_ax_abs_p90=q(np.abs(ex), 90), e_ac_abs_med=q(np.abs(ec), 50), e_ac_abs_p90=q(np.abs(ec), 90),
                                          vrel5_med=q([a['vrel5'] for a in P], 50), vrel5_p90=q([a['vrel5'] for a in P], 90), tilt_med=q([a['tilt'] for a in P], 50), tilt_p90=q([a['tilt'] for a in P], 90),
                                          h_med=q([a['h'] for a in P], 50), stay_med=q([a['stay_s'] for a in P], 50), phase=dict(collections.Counter(a['phase_free'] for a in P)),
                                          dir=dict(collections.Counter(a['dir'] for a in P)))
S['T2'] = T2

# ---------- step 3: regression of signed offset on -D ----------
def fit(x, y):
    X = np.c_[np.ones_like(x), x]; b = np.linalg.lstsq(X, y, rcond=None)[0]; return b
def loto(x, y, task, xs=None):
    """leave-one-task-out: returns SSE of M1 (c + k x), SSE of M0 (c), pooled over held-out tasks."""
    s1 = s0 = 0.0
    for t in np.unique(task):
        tr = task != t; te = ~tr
        if tr.sum() < 3 or te.sum() < 1: continue
        b = fit(x[tr], y[tr]); c0 = y[tr].mean()
        s1 += ((y[te] - (b[0] + b[1] * x[te])) ** 2).sum(); s0 += ((y[te] - c0) ** 2).sum()
    return s1, s0
def tboot(x, y, task, nb=NB):
    ts = np.unique(task); st = {t: (np.sum(task == t), x[task == t].sum(), y[task == t].sum(), (x[task == t] ** 2).sum(), (x[task == t] * y[task == t]).sum()) for t in ts}
    M = np.array([st[t] for t in ts], float); ks = []
    for _ in range(nb):
        idx = rng.integers(0, len(ts), len(ts)); n, sx, sy, sxx, sxy = M[idx].sum(0)
        den = n * sxx - sx ** 2
        if den > 1e-12: ks.append((n * sxy - sx * sy) / den)
    return np.percentile(ks, [2.5, 97.5]).tolist()
def analyse(rows, name, Dkey='D', nperm=2000):
    rows = [a for a in rows if Dkey in a and 'naive' in a]
    if len(rows) < 10: return dict(name=name, n=len(rows))
    x = -np.array([a[Dkey] for a in rows]); y = np.array([a['e_ax'] for a in rows]); task = np.array([a['task'] for a in rows])
    b = fit(x, y); s1, s0 = loto(x, y, task); r2 = 1 - s1 / s0
    res = dict(name=name, n=len(rows), n_tasks=int(len(np.unique(task))), slope=float(b[1]), icpt=float(b[0]), slope_ci=tboot(x, y, task), loto_r2=float(r2),
               sd_x=float(x.std()), sd_y=float(y.std()), corr=float(np.corrcoef(x, y)[0, 1]))
    # placebo: permute x within task / flip sign at random
    pr = []; pf = []; ps = []; pfs = []
    for _ in range(nperm):
        xp = x.copy()
        for t in np.unique(task):
            m = np.where(task == t)[0]; xp[m] = x[rng.permutation(m)]
        a1, a0 = loto(xp, y, task); pr.append(1 - a1 / a0); ps.append(fit(xp, y)[1])
        xf = x * rng.choice([-1, 1], len(x)); a1, a0 = loto(xf, y, task); pf.append(1 - a1 / a0); pfs.append(fit(xf, y)[1])
    res['placebo_perm_r2_p95'] = float(np.percentile(pr, 95)); res['placebo_perm_p'] = float(np.mean(np.array(pr) >= r2)); res['placebo_perm_slope_sd'] = float(np.std(ps))
    res['placebo_flip_r2_p95'] = float(np.percentile(pf, 95)); res['placebo_flip_p'] = float(np.mean(np.array(pf) >= r2)); res['placebo_flip_slope_sd'] = float(np.std(pfs))
    # direction flip
    d = np.array([a['dir'] for a in rows]); c0 = y[d == 0].mean() if (d == 0).any() else 0.0
    for sgn in (1, -1):
        m = d == sgn; res['e_mean_dir%+d' % sgn] = float(y[m].mean()) if m.any() else None; res['n_dir%+d' % sgn] = int(m.sum())
    res['e_times_dir_mean'] = float((y * d)[d != 0].mean()) if (d != 0).any() else None
    # turn test: actual D vs naive constant-velocity displacement
    tb = np.array([a.get('turn_between', False) for a in rows]); nv = -np.array([a['naive'] for a in rows])
    for lab, m in (('turn', tb), ('noturn', ~tb)):
        if m.sum() >= 8:
            res[lab] = dict(n=int(m.sum()), slope_D=float(fit(x[m], y[m])[1]), slope_naive=float(fit(nv[m], y[m])[1]), absD_mean=float(np.abs(x[m]).mean()), abs_naive_mean=float(np.abs(nv[m]).mean()),
                            r2_D=float(1 - loto(x[m], y[m], task[m])[0] / loto(x[m], y[m], task[m])[1]), r2_naive=float(1 - loto(nv[m], y[m], task[m])[0] / loto(nv[m], y[m], task[m])[1]))
    return res

def rows_of(arms, kind='mov', first_only=False, final_only=False, excl5=False, ok=None):
    out = []
    for e in EPI:
        if e['arm'] not in arms or e['kind'] != kind: continue
        if excl5 and e['task'] == 5: continue
        if ok is not None and e['ok'] != ok: continue
        P = place(e['att'])
        if first_only: P = P[:1]
        if final_only: P = P[-1:]
        out += P
    return out
R3 = {}
for arm in ARMS:
    R3[arm] = dict(all=analyse(rows_of([arm]), arm + ' all'), no5=analyse(rows_of([arm], excl5=True), arm + ' no5'),
                   first=analyse(rows_of([arm], first_only=True), arm + ' first'), final=analyse(rows_of([arm], final_only=True), arm + ' final'),
                   cmd=analyse(rows_of([arm]), arm + ' cmd-source', Dkey='D_cmd'), succ_only=analyse(rows_of([arm], ok=True), arm + ' succ'), fail_only=analyse(rows_of([arm], ok=False), arm + ' fail'))
R3['pooled'] = dict(all=analyse(rows_of(ARMS), 'pooled all'), no5=analyse(rows_of(ARMS, excl5=True), 'pooled no5'))
# control: speed 0
ctl = {}
for arm in ARMS:
    P0 = rows_of([arm], kind='s0'); Pm = rows_of([arm])
    e0 = np.array([a['e_ax'] for a in P0]); em = np.array([a['e_ax'] for a in Pm])
    ctl[arm] = dict(n0=len(P0), nm=len(Pm), e0_mean=float(e0.mean()) if len(e0) else None, e0_sd=float(e0.std()) if len(e0) else None, e0_abs_med=q(np.abs(e0), 50), e0_abs_p90=q(np.abs(e0), 90),
                    em_mean=float(em.mean()), em_sd=float(em.std()), em_abs_med=q(np.abs(em), 50), em_abs_p90=q(np.abs(em), 90),
                    D_sd=float(np.std([a['D'] for a in Pm if 'D' in a])), D_absmean=float(np.mean([abs(a['D']) for a in Pm if 'D' in a])),
                    ac0_abs_med=q(np.abs([a['e_ac'] for a in P0]), 50), acm_abs_med=q(np.abs([a['e_ac'] for a in Pm]), 50),
                    stay_end0=dict(collections.Counter(a['stay_end'] for a in P0)), stay_endm=dict(collections.Counter(a['stay_end'] for a in Pm)))
# s0 episodes: same table of fails
for arm in ARMS:
    E0 = sel(arm, 's0'); ctl[arm]['s0_fail'] = sum(not e['ok'] for e in E0); ctl[arm]['s0_n'] = len(E0)
S['R3'] = R3; S['ctl'] = ctl

# ---------- step 4: attribution of failures outside task 5 ----------
succP = [a for e in sel('OURS') if e['ok'] and e['task'] != 5 for a in place(e['att']) if a['stay_end'] == 'ok']
E_thr = float(np.percentile([abs(a['e_ax']) for a in succP], 90)); thr_v = float(np.percentile([a['vrel5'] for a in succP], 90)); thr_t = float(np.percentile([a['tilt'] for a in succP], 90))
e0 = [a['e_ax'] for e in sel('OURS', 's0') for a in place(e['att'])]; c0 = float(np.mean(e0)) if e0 else 0.0
S['thr'] = dict(E_thr=E_thr, vrel_thr=thr_v, tilt_thr=thr_t, c0=c0, n_succ_attempts=len(succP))
A4 = {}
for arm in ARMS:
    rows = []
    for e in sel(arm):
        if e['ok'] or e['task'] == 5: continue
        c = L.classify_failure(e['att'], E_thr, c0=c0, k=1.0, thr_vrel=thr_v, thr_tilt=thr_t); c['task'] = e['task']; c['init'] = e['init']; c['ep'] = e['ep']; rows.append(c)
    n = len(rows); cnt = lambda k_: sum(bool(r[k_]) for r in rows)
    ex = collections.Counter(('S' if r['stale'] else '') + ('H' if r['recontact'] else '') + ('V' if r['state'] else '') or '-' for r in rows)
    A4[arm] = dict(n_fail_no5=n, stale=cnt('stale'), recontact=cnt('recontact'), recontact_bridge=cnt('recontact_bridge'), state=cnt('state'), combos=dict(ex),
                   last_end=dict(collections.Counter(r['last_end'] for r in rows)), longest_end=dict(collections.Counter(r['longest_end'] for r in rows)))
    A4[arm]['rows'] = rows
S['A4'] = A4
json.dump(S, open(f'{OUT}/summary.json', 'w'), indent=1, default=str)
print('done')
