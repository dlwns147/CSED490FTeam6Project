# E-0057 p2 steps 3-4: development tables and the registered-bootstrap precision projection. argv: ROWS.jsonl OUTDIR [REPEAT_ROWS.jsonl]
# Estimand weights (prereg): stratum mean at its count -> equal tasks within family -> equal families (primary); nominal = equal-task mean. Bootstrap: 20000 draws, seed 20261201, task clusters joint across family and nominal,
# units within each stratum at the verdict count (3, or 2 for task 7 Background and Light; ten per nominal task). Development data: 2 paired units per perturbed stratum, 4 per nominal task.
import json, sys, numpy as np, collections
rows = [json.loads(l) for l in open(sys.argv[1])]; OUT = sys.argv[2]; B = 20000; SEED = 20261201
FAM = ['Background Textures', 'Camera Viewpoints', 'Light Conditions', 'Sensor Noise', 'Language Instructions', 'Robot Initial States', 'Objects Layout']; OM = [3, 8, 9]; CAM = 1
byu = collections.defaultdict(dict)
for r in rows: byu[r['unit']][r['head']] = r
P = []  # paired units
for u, h in byu.items():
    if 'incumbent' in h and 'plain' in h: a, b = h['incumbent'], h['plain']; P.append(dict(unit=u, family=a['family'], task=a['task'], setting=a['setting'], inc=a['ok'], pl=b['ok'], d=b['ok'] - a['ok'], exposed=a['prior_exposed'], name=a['name'], init=a['init'], subtype=a['subtype']))
res = {'n_pairs': len(P), 'n_rows': len(rows)}
def tab(keys, sel):
    g = collections.defaultdict(list)
    for p in P:
        if sel(p): g[keys(p)].append(p)
    out = {}
    for k, v in sorted(g.items(), key=lambda kv: str(kv[0])):
        d = np.array([p['d'] for p in v]); out[str(k)] = dict(n=len(v), inc=int(sum(p['inc'] for p in v)), plain=int(sum(p['pl'] for p in v)), gains=int((d > 0).sum()), losses=int((d < 0).sum()), ties=int((d == 0).sum()), both_succeed=int(sum(p['inc'] and p['pl'] for p in v)), both_fail=int(sum((not p['inc']) and (not p['pl']) for p in v)), diff_pp=round(100 * d.mean(), 1), sd=round(float(d.std(ddof=1)), 3) if len(d) > 1 else None)
    return out
pert = lambda p: p['setting'] == 'perturbed'
res['by_family'] = tab(lambda p: p['family'], lambda p: True); res['by_task_perturbed'] = tab(lambda p: p['task'], pert); res['by_task_nominal'] = tab(lambda p: p['task'], lambda p: not pert(p)); res['by_task_family'] = tab(lambda p: (p['task'], p['family']), pert)
res['by_exposure'] = tab(lambda p: ('exposed' if p['exposed'] else 'fresh'), pert); res['overall_perturbed'] = tab(lambda p: 'all', pert)['all']; res['overall_nominal'] = tab(lambda p: 'all', lambda p: not pert(p))['all']
# data arrays
Xp = np.zeros((7, 10, 2)); Xn = np.zeros((10, 4)); cnt = collections.Counter(); cn = collections.Counter()
for p in P:
    if pert(p): f = FAM.index(p['family']); Xp[f, p['task'], cnt[f, p['task']]] = p['d']; cnt[f, p['task']] += 1
    else: Xn[p['task'], cn[p['task']]] = p['d']; cn[p['task']] += 1
res['complete'] = bool(all(cnt[f, t] == 2 for f in range(7) for t in range(10)) and all(cn[t] == 4 for t in range(10)))
NV = np.full((7, 10), 3); NV[0, 7] = 2; NV[2, 7] = 2  # verdict counts; family 0 Background, 2 Light, task 7
def sample(rng, T, tasks_w):  # T (B, m): the m picked tasks per draw (clusters); returns stratum means S (B,7,m) and nominal task means N (B,m) from the development pools
    b, m = T.shape; S = np.zeros((b, 7, m)); N = np.zeros((b, m))
    for f in range(7):
        idx = rng.integers(0, 2, (b, m, 3)); v = Xp[f][T[:, :, None], idx]; w = np.ones((b, m, 3)); w[:, :, 2] = (NV[f][T] == 3); S[:, f] = (v * w).sum(2) / w.sum(2)
    N = Xn[T[:, :, None], rng.integers(0, 4, (b, m, 10))].mean(2); return S, N
def est(S, N, T, tasks):  # all registered estimators on a draw: tasks = the dev tasks the draw is over
    om = np.isin(T, OM); out = dict(primary=S.mean((1, 2)), nominal=N.mean(1), camera=S[:, CAM].mean(1), other6=np.delete(S, CAM, 1).mean((1, 2)))
    for f in range(7): out['fam_' + str(f)] = S[:, f].mean(1)
    return out
def dev_est(tasks):
    S0 = Xp[:, tasks].mean(2); return dict(primary=S0.mean(), nominal=Xn[tasks].mean(), camera=S0[CAM].mean(), other6=np.delete(S0, CAM, 0).mean())
def separation(tasks, mode):
    rng = np.random.default_rng(SEED); tasks = np.array(tasks); T = tasks[rng.integers(0, len(tasks), (B, len(tasks)))] if mode == 'reg' else np.tile(tasks, (B, 1))
    S, N = sample(rng, T, tasks); e = est(S, N, T, tasks); d0 = dev_est(tasks); r = {}
    for k in ('primary', 'nominal', 'camera', 'other6'):
        x = (e[k] - d0[k]) * 100; q = lambda p: float(np.quantile(x, p)); r[k] = dict(dev_mean_pp=round(100 * d0[k], 2), se_pp=round(float(x.std()), 2), ci95_pp=[round(d0[k] * 100 + q(.025), 2), round(d0[k] * 100 + q(.975), 2)], q025=round(q(.025), 2), q975=round(q(.975), 2), q05=round(q(.05), 2), q20=round(q(.2), 2), q80=round(q(.8), 2),
                                                                      sep_pos=round(-(q(.2) + q(.025)), 2), sep_neg=round(q(.8) + q(.975), 2), sep_noninf=round(-(q(.2) + q(.05)), 2))
    r['primary']['separation_pp'] = max(r['primary']['sep_pos'], r['primary']['sep_neg']); r['nominal']['separation_pp'] = r['nominal']['sep_noninf']; return r, e, d0
main = {}; E_reg = None
for mode in ('reg', 'fixed'):
    r, e, d0 = separation(list(range(10)), mode); main[mode] = r
    if mode == 'reg': E_reg = r
res['projection'] = main; res['projection_note'] = 'reg: the registered bootstrap (task clusters joint, units within stratum at verdict counts) on the development units; fixed: tasks fixed, units only (the sampling variation of a verdict panel on the same ten tasks).'
res['leave_one_task_out'] = {str(t0): {k: v for k, v in separation([t for t in range(10) if t != t0], 'reg')[0].items() if k in ('primary', 'nominal')} for t0 in range(10)}
res['leave_one_task_out'] = {t: dict(primary_sep=v['primary']['separation_pp'], primary_se=v['primary']['se_pp'], primary_dev=v['primary']['dev_mean_pp'], nominal_sep=v['nominal']['separation_pp'], nominal_se=v['nominal']['se_pp'], nominal_dev=v['nominal']['dev_mean_pp']) for t, v in res['leave_one_task_out'].items()}
# decision-table passing rates (point estimates from a simulated verdict sample at the verdict counts; intervals = point + the registered-bootstrap error quantiles of the development projection)
q = main['reg']; rng = np.random.default_rng(SEED + 1)
fam_res = [np.concatenate([Xp[f].ravel()]) for f in range(7)]
def verdict_sim(kind, b=20000):
    S = np.zeros((b, 7, 10)); Nn = np.zeros((b, 10)); st = np.zeros((b, 10, 4)); ob = dict()  # st: not used
    for f in range(7):
        for t in range(10):
            n = NV[f, t]
            if kind == 'dev': v = Xp[f, t][rng.integers(0, 2, (b, n))]
            else:
                pool = (Xp[f] - Xp[f].mean(1, keepdims=True)).ravel(); v = pool[rng.integers(0, len(pool), (b, n))] + (0.27 if (kind == 'camera27' and f == CAM) else 0.0)
            S[:, f, t] = v.mean(1)
    for t in range(10):
        if kind == 'dev': v = Xn[t][rng.integers(0, 4, (b, 10))]
        else: pool = (Xn - Xn.mean(1, keepdims=True)).ravel(); v = pool[rng.integers(0, len(pool), (b, 10))]
        Nn[:, t] = v.mean(1)
    return S, Nn
def decide(S, Nn):
    prim = S.mean((1, 2)) * 100; nom = Nn.mean(1) * 100; fam = S.mean(2) * 100; cam = fam[:, CAM]; o6 = np.delete(fam, CAM, 1).mean(1); taskp = S.mean(1) * 100; taskn = Nn * 100
    om_p = taskp[:, OM].mean(1); om_n = taskn[:, OM].mean(1); lb = prim + q['primary']['q025']; ub = prim + q['primary']['q975']; nlb = nom + q['nominal']['q05']; nub = nom + q['nominal']['q975']
    r2 = (om_p <= -10) | (om_n <= -10) | (taskp[:, OM] <= -20).any(1) | (taskn[:, OM] <= -20).any(1); r3 = (ub < -5) | (nub < -10); r4 = (cam > 0) & (o6 < 0); r5 = (prim >= 8) & (lb > 0) & (nom >= 0) & (nlb > -10) & (fam > -10).all(1)
    out = np.where(r2, 'RETRAIN ALL TEN', np.where(r3, 'KILL', np.where(r4, 'CAMERA ONLY', np.where(r5, 'GO', 'HOLD')))); c = collections.Counter(out); extra = dict(nominal_gate_pass=float(((nom >= 0) & (nlb > -10)).mean()), omitted_rule_fires_any=float(r2.mean()), omitted_mean_perturbed_le_minus10=float((om_p <= -10).mean()), omitted_mean_nominal_le_minus10=float((om_n <= -10).mean()), any_task_le_minus20_perturbed=float((taskp[:, OM] <= -20).any(1).mean()), any_task_le_minus20_nominal=float((taskn[:, OM] <= -20).any(1).mean()), camera_pos_other6_neg=float(r4.mean()),
                                                                      family_le_minus10_any=float((fam <= -10).any(1).mean()), primary_lb_gt0=float((lb > 0).mean()), primary_point_ge8=float((prim >= 8).mean()), primary_mean_pp=float(prim.mean()))
    return {k: round(c[k] / len(out), 4) for k in ('RETRAIN ALL TEN', 'KILL', 'CAMERA ONLY', 'GO', 'HOLD')} | {k: round(v, 4) for k, v in extra.items()}
res['decision_rates'] = {k: decide(*verdict_sim(k)) for k in ('dev', 'equal', 'camera27')}
res['decision_rates_note'] = 'dev: verdict panels drawn from the development units themselves (true effects = development estimates); equal: both heads equal (development residuals re-centered at 0 in each stratum, pooled by family); camera27: as equal but +27 pp in the Camera family. Intervals = point + quantiles of the development projection of the registered bootstrap.'
json.dump(res, open(OUT + '/dev_analysis.json', 'w'), indent=1)
pr = main['reg']; print('pairs', len(P), 'complete', res['complete']); print('primary', pr['primary']); print('nominal', pr['nominal']); print('fixed primary sep', main['fixed']['primary']['separation_pp'], 'nominal', main['fixed']['nominal']['separation_pp']); print(json.dumps(res['decision_rates'], indent=0)[:1500])
