# p3 stage 3: statistics from rows2.json (CPU). usage: python stats.py rows2.json folds.json OUT.json
import sys, json, numpy as np
R = json.load(open(sys.argv[1])); FO = json.load(open(sys.argv[2])); TASKS = sorted(FO); COMP = dict(trans=slice(0, 3), rot=slice(3, 6), grip=slice(6, 7))
A = lambda r, k: np.array(r[k]); dist = lambda x, y, c: float(np.linalg.norm((np.asarray(x) - np.asarray(y))[:, COMP[c]]))
floor = {c: float(np.mean([dist(r['a_c'], r['a_c2'], c) for r in R])) for c in COMP}  # mean command change between two noise draws on identical clean pictures
for r in R:
    r['gap'] = {c: dist(r['a_m'], r['a_c'], c) for c in COMP}; r['floor'] = {c: dist(r['a_c'], r['a_c2'], c) for c in COMP}; r['elig'] = {c: r['gap'][c] > floor[c] for c in COMP}
    r['share'] = {k: {c: 1 - dist(v, r['a_c'], c) / r['gap'][c] for c in COMP} for k, v in r['corr'].items()}
    ra = r['r90']; r['share']['low_r90'] = r['share'][f'low_{ra}']; r['share']['shuf_r90'] = r['share'][f'shuf_{ra}']
SUB = dict(all=lambda r: True, camera_t0=lambda r: r['t'] == 0, nominal=lambda r: r['t'] > 0, far=lambda r: r['near'] == 0, near=lambda r: r['near'] == 1, nominal_far=lambda r: r['t'] > 0 and r['near'] == 0, nominal_near=lambda r: r['t'] > 0 and r['near'] == 1,
           approach=lambda r: r['cat'] == 0, grasp=lambda r: r['cat'] == 1, place=lambda r: r['cat'] == 2)
rng = np.random.default_rng(20261218)
def boot(v):
    v = np.array(v); b = rng.choice(len(v), (20000, len(v))); m = v[b].mean(1); return [float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))]
def pertask(fn, comp, sub, key):
    out = {}
    for T in TASKS:
        x = [fn(r, key, comp) for r in R if r['task'] == T and SUB[sub](r) and r['elig'][comp]]
        if x: out[T] = (float(np.mean(x)), len(x))
    return out
def prim(comp, sub, kl='low_r90', ks='shuf_r90'):
    a, b = pertask(lambda r, k, c: r['share'][k][c], comp, sub, kl), pertask(lambda r, k, c: r['share'][k][c], comp, sub, ks); T = [t for t in TASKS if t in a and t in b]
    d = [a[t][0] - b[t][0] for t in T]; res = dict(n_tasks=len(T), per_task={t: dict(low=a[t][0], shuf=b[t][0], diff=a[t][0] - b[t][0], n_states=a[t][1]) for t in T}, low_mean=float(np.mean([a[t][0] for t in T])), shuf_mean=float(np.mean([b[t][0] for t in T])), diff_mean=float(np.mean(d)), diff_ci=boot(d) if len(d) > 1 else None, tasks_with_diff_gt0=int(sum(x > 0 for x in d)))
    return res
out = dict(floor_mean=floor, n_states=len(R), primary={}, ranks={}, gaps={}, preservation={})
for comp in COMP:
    for sub in SUB: out['primary'][f'{comp}/{sub}'] = prim(comp, sub)
for comp in COMP:  # descriptive: all five ranks, pooled over all eligible states per task
    for k in (1, 4, 16, 64, 256):
        o = prim(comp, 'all', f'low_{k}', f'shuf_{k}'); out['ranks'][f'{comp}/rank{k}'] = {x: o[x] for x in ('low_mean', 'shuf_mean', 'diff_mean', 'diff_ci')}
for T in TASKS + ['ALL']:
    rs = [r for r in R if T == 'ALL' or r['task'] == T]; out['gaps'][T] = {c: dict(n=len(rs), gap_mean=float(np.mean([r['gap'][c] for r in rs])), gap_median=float(np.median([r['gap'][c] for r in rs])), floor_mean=float(np.mean([r['floor'][c] for r in rs])), floor_p90=float(np.percentile([r['floor'][c] for r in rs], 90)), n_above_floor=int(sum(r['elig'][c] for r in rs)),
                                                    share_worse_than_moved_lowr90=float(np.mean([r['share']['low_r90'][c] < 0 for r in rs if r['elig'][c]] or [np.nan]))) for c in COMP}
# preservation: nominal states, fixed noise; pairs of states of one cell whose clean-picture commands differ by more than the noise floor
fl = {c: float(np.mean([dist(r['a_c'], r['a_c_ns'], c) for r in R])) for c in COMP}  # (same-seed repeat = 0; kept for reference)
for T in TASKS:
    N = [r for r in R if r['task'] == T and r['t'] > 0]
    for key in ('low_1', 'low_4', 'low_16', 'low_64', 'low_256', 'low_r90', 'shuf_1', 'shuf_4', 'shuf_16', 'shuf_64', 'shuf_256', 'shuf_r90'):
        kk = key.replace('r90', str(N[0]['r90'])); num = den = 0.0; npair = 0; shift = []
        for x in range(len(N)):
            shift.append(dist(N[x]['pres'][kk], N[x]['a_c_ns'], 'trans'))
            for y in range(x + 1, len(N)):
                if N[x]['cell'] != N[y]['cell']: continue
                d0 = dist(N[x]['a_c_ns'], N[y]['a_c_ns'], 'trans')
                if d0 > floor['trans']: den += d0; num += dist(N[x]['pres'][kk], N[y]['pres'][kk], 'trans'); npair += 1
        out['preservation'].setdefault(key, {})[T] = dict(kept=num / den if den else None, n_pairs=npair, mean_shift=float(np.mean(shift)), mean_cmd_norm=float(np.mean([np.linalg.norm(np.asarray(r['a_c_ns'])[:, :3]) for r in N])))
for key, v in out['preservation'].items(): vals = [x['kept'] for x in v.values() if x['kept'] is not None]; out['preservation'][key]['_mean_kept'] = float(np.mean(vals)); out['preservation'][key]['_mean_shift'] = float(np.mean([x['mean_shift'] for x in v.values() if isinstance(x, dict) and 'mean_shift' in x]))
out['feature_resid_share_mean'] = {k: float(np.mean([r['resid'][k] for r in R if k in r['resid']])) for k in ('low_1', 'low_4', 'low_16', 'low_64', 'shuf_1', 'shuf_4', 'shuf_16', 'shuf_64')}
out['feature_resid_r90'] = dict(low=float(np.mean([r['resid'][f"low_{r['r90']}"] for r in R])), shuf=float(np.mean([r['resid'][f"shuf_{r['r90']}"] for r in R])))
json.dump(out, open(sys.argv[3], 'w'), indent=1)
P = out['primary']; print('floor', floor)
for c in COMP:
    for s in ('all', 'camera_t0', 'nominal', 'far', 'near', 'approach', 'grasp', 'place'): o = P[f'{c}/{s}']; print(c, s, 'tasks', o['n_tasks'], 'low %.3f shuf %.3f diff %.3f' % (o['low_mean'], o['shuf_mean'], o['diff_mean']), 'CI', None if o['diff_ci'] is None else np.round(o['diff_ci'], 3), 'tasks>0', o['tasks_with_diff_gt0'])
for k, v in out['ranks'].items(): print(k, {a: (np.round(b, 3).tolist()) for a, b in v.items()})
print('resid', out['feature_resid_share_mean'], out['feature_resid_r90'])
print('pres', {k: (round(v['_mean_kept'], 3), round(v['_mean_shift'], 3)) for k, v in out['preservation'].items()})
print('gaps ALL', out['gaps']['ALL'])
