# p2 steps 4-5: paired first-command change vs the predicted d. Reads p2_pred.json (sha256 checked) written before any command was read.
import sys, json, hashlib, numpy as np; from common import *
TR, PRED, OUT, SHA = sys.argv[1:5]; raw = open(PRED).read(); assert hashlib.sha256(raw.encode()).hexdigest() == SHA, 'prediction file changed'
P = json.loads(raw)['pred']; rng = np.random.default_rng(20261218); KEYS = ('act', 'hand', 'plan_t', 'opos', 'fpos', 'dec')
cache = {}
def tr(c, i, a):
    if (c, i, a) not in cache: cache[c, i, a] = load(TR, c, i, a, KEYS)
    return cache[c, i, a]
rows = []
for p in P:
    if 'skipped' in p: rows.append(dict(cell=p['cell'], init=p['init'], pair=p['pair'], excluded='no decision with different views')); continue
    zM, zC = tr(p['cell'], p['init'], p['moved_arm']), tr(p['cell'], p['init'], p['clean_arm']); t = p['t_d'] + D_ACT; r = dict(cell=p['cell'], init=p['init'], task=p['task'], pair=p['pair'], t_d=p['t_d'], near=p['near_moved'])
    same = np.array_equal(zM['act'][:t], zC['act'][:t]) and np.array_equal(zM['hand'][:t + 1], zC['hand'][:t + 1]); used = bool(zM['plan_t'][t] == p['t_d'] and zC['plan_t'][t] == p['t_d'])
    vis = bool(p.get('vis_checked') and p['visible_nominal'] and p['visible_moved'] and p['in_frame_nominal'] and p['in_frame_moved'])
    ex = [m for m, bad in (('state differs before decision', not same), ('plan not used', not used), ('target not visible / not checked', not vis)) if bad]
    d = np.array(p['d_xy']); da = zM['act'][t, :2] - zC['act'][t, :2]; K = [k for k in range(6) if t + k < len(zM['plan_t']) and zM['plan_t'][t + k] == p['t_d'] and zC['plan_t'][t + k] == p['t_d']]
    da6 = (zM['act'][t:t + len(K), :2] - zC['act'][t:t + len(K), :2]).mean(0) if K else da
    nd, na = np.linalg.norm(d), np.linalg.norm(da); r.update(d=d.tolist(), d_norm=float(nd), da=da.tolist(), da_norm=float(na), cos=float(da @ d / (na * nd)) if na * nd > 0 else None, slope=float(da @ d / nd), da6=da6.tolist(), cos6=float(da6 @ d / (np.linalg.norm(da6) * nd)), slope6=float(da6 @ d / nd), n6=len(K),
                  am=zM['act'][t, :2].tolist(), ac=zC['act'][t, :2].tolist(), excluded='; '.join(ex) if ex else None)
    # step 5 (descriptive): first closing command (act[6] > 0) in both arms
    for nm, z, arm in (('M', zM, p['moved_arm']), ('C', zC, p['clean_arm'])):
        k = np.nonzero(z['act'][:, 6] > 0)[0]; tgt = p['target']; ix = int(tgt[1]); X = (z['opos'][:, ix] if tgt[0] == 'a' else z['fpos'][:, ix])
        if len(k): kk = int(k[0]); off = (z['hand'][kk, :2] - X[kk, :2]); r['close_' + nm] = dict(t=kk, off=off.tolist(), along_d=float(off @ d / nd), off_norm=float(np.linalg.norm(off)))
    rows.append(r)
json.dump(rows, open(OUT + '/p2_rows.json', 'w'), indent=1)
out = {}
def stats(pair):
    R = [r for r in rows if r['pair'] == pair and r.get('cos') is not None]; E = [r for r in R if not r['excluded']]; res = dict(n_states=len(R), n_eligible=len(E), excluded=[(r['cell'], r['init'], r['excluded']) for r in R if r['excluded']])
    if not E: return res
    cells = sorted({r['cell'] for r in E}); cm = {c: dict(cos=np.mean([r['cos'] for r in E if r['cell'] == c]), slope=np.mean([r['slope'] for r in E if r['cell'] == c]), cos6=np.mean([r['cos6'] for r in E if r['cell'] == c]), slope6=np.mean([r['slope6'] for r in E if r['cell'] == c]), dn=np.mean([r['d_norm'] for r in E if r['cell'] == c]), an=np.mean([r['da_norm'] for r in E if r['cell'] == c]), task=TASK[c], n=sum(r['cell'] == c for r in E)) for c in cells}
    tasks = sorted({v['task'] for v in cm.values()}); tv = lambda key, ts: np.mean([np.mean([v[key] for v in cm.values() if v['task'] == t]) for t in ts])
    res['cells'] = {c: {k: (round(float(x), 4) if isinstance(x, (float, np.floating)) else x) for k, x in v.items()} for c, v in cm.items()}
    for key in ('cos', 'slope', 'cos6', 'slope6'):
        bs = [tv(key, list(rng.choice(tasks, len(tasks)))) for _ in range(20000)]; res[key] = dict(mean_task=float(tv(key, tasks)), mean_cell=float(np.mean([v[key] for v in cm.values()])), boot_ci95=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], boot_frac_le0=float(np.mean(np.array(bs) <= 0)),
                                                                   loto={t: float(tv(key, [u for u in tasks if u != t])) for t in tasks}, per_task={t: float(tv(key, [t])) for t in tasks}, n_cells_pos=int(sum(v[key] > 0 for v in cm.values())), n_cells=len(cm))
    dn = np.array([r['d_norm'] for r in E]); an = np.array([r['da_norm'] for r in E]); sl = np.array([r['slope'] for r in E]); rk = lambda x: np.argsort(np.argsort(x))
    res['mag'] = dict(pearson_abs_da_vs_abs_d=float(np.corrcoef(dn, an)[0, 1]), spearman_abs_da_vs_abs_d=float(np.corrcoef(rk(dn), rk(an))[0, 1]), slope_abs_da_per_abs_d=float(np.polyfit(dn, an, 1)[0]), pearson_signed_slope_vs_abs_d=float(np.corrcoef(dn, sl)[0, 1]), spearman_signed_slope_vs_abs_d=float(np.corrcoef(rk(dn), rk(sl))[0, 1]), mean_abs_da=float(an.mean()), mean_abs_d=float(dn.mean()),
                      slope_signed_per_abs_d_through_origin=float((sl * dn).sum() / (dn * dn).sum()))
    # shuffled-d control: the d of another cell (same init index, same pair) replaces the cell's own d
    byc = {(r['cell'], r['init']): r for r in E}; obs = res['cos']['mean_cell']; null = []
    for _ in range(20000):
        pm = rng.permutation(cells)
        if np.any(pm == np.array(cells)): continue
        sub = []
        for c, c2 in zip(cells, pm):
            cs = [np.array(byc[c, i]['da']) @ np.array(byc[c2, i]['d']) / (np.linalg.norm(byc[c, i]['da']) * np.linalg.norm(byc[c2, i]['d'])) for i in (0, 1) if (c, i) in byc and (c2, i) in byc]
            if cs: sub.append(np.mean(cs))
        null.append(np.mean(sub))
    res['shuffled_d'] = dict(null_mean=float(np.mean(null)), null_sd=float(np.std(null)), observed_mean_cell_cos=float(obs), p_null_ge_observed=float(np.mean(np.array(null) >= obs)), n=len(null))
    # step 5, descriptive: first-close offset along d: moved arm minus clean arm; outcomes from the locked run
    cl = [r for r in E if 'close_M' in r and 'close_C' in r]
    res['first_close'] = dict(n=len(cl), mean_delta_along_d=float(np.mean([r['close_M']['along_d'] - r['close_C']['along_d'] for r in cl])) if cl else None, n_delta_pos=int(sum(r['close_M']['along_d'] > r['close_C']['along_d'] for r in cl)), mean_off_norm_M=float(np.mean([r['close_M']['off_norm'] for r in cl])) if cl else None, mean_off_norm_C=float(np.mean([r['close_C']['off_norm'] for r in cl])) if cl else None)
    return res
for pair in PAIRS: out[pair] = stats(pair)
json.dump(out, open(OUT + '/p2_stats.json', 'w'), indent=1, default=str); print('ok')
