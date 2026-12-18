# Probe p1. Same estimator and bootstrap as code/analyze.py (cells resampled within family, 20k, seed 20261218). Beside it: whole base tasks resampled
# (10 clusters), because one plain CC episode serves every cell of a task. Writes results/probes/p1.json and the text table p1_texts.md.
import json, glob, collections, numpy as np
D = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0042'; W = '/SSD/dl_imp_vla/work/E-0042'; N = json.load(open(D + '/code/panel.json')); FAM = {int(k): v for k, v in N['family'].items()}; CE = N['cells']
rd = lambda f: json.load(open(f)); O = {(c, i, m): rd(f'{W}/out/full/c{c}_i{i}_{m}.json') for c in CE for i in (0, 1) for m in ('PP', 'CC')}; T = collections.defaultdict(list); [T[O[c, 0, 'PP']['base']].append(c) for c in CE]; base = {c: b for b, v in T.items() for c in v}
n = {}
for c in CE:
    for i in (0, 1):
        n[c, i, 'PP'] = rd(f'{W}/p1/out/c{c}_i{i}_PP.json'); n[c, i, 'CC'] = rd(f'{W}/p1/out/c{T[base[c]][0]}_i{i}_CC.json')
for (c, i, m), J in n.items():
    assert J['text'] == 'plain' and J['desc'] == J['plain'] and J['seed'] == O[c, i, m]['seed'] and J['base'] == base[c] and J['arm'] == m
    assert O[c, i, m]['desc'].startswith(J['desc'] + ' ')
S = []  # the clean scene does not depend on the cell; every episode starts as the stored one
for b, v in T.items():
    A, B = (np.load(f'{W}/p1/out/c{c}_i0_CC.npz') for c in (v[0], v[-1])); S.append(A['hand'].shape == B['hand'].shape and np.array_equal(A['hand'], B['hand']) and np.array_equal(A['act'], B['act']) and np.array_equal(A['opos'], B['opos']) and np.array_equal(A['ne_pix'][:, 1], B['ne_pix'][:, 1]))
st = [all(np.array_equal(a[k][0], b[k][0]) for k in ('hand', 'opos', 'oquat')) for (c, i, m) in n for a, b in [(np.load(f'{W}/out/full/c{c}_i{i}_{m}.npz'), np.load(f'{W}/p1/out/c{c if m == "PP" else T[base[c]][0]}_i{i}_{m}.npz'))]]
val = lambda src, m: np.array([np.mean([src[c, i, m]['ok'] for i in (0, 1)]) for c in CE]); PT, CT, PN, CN = val(O, 'PP'), val(O, 'CC'), val(n, 'PP'), val(n, 'CC')
fam = np.array([FAM[c] for c in CE]); tk = np.array([base[c] for c in CE]); Q = dict(PP_tag=PT, PP_plain=PN, CC_tag=CT, CC_plain=CN, T_P=PN - PT, T_C=CN - CT, gap_tag=CT - PT, gap_plain=CN - PN, gap_change=(CN - PN) - (CT - PT)); R = {}
for nm, fs in (('45', ('Background', 'Camera', 'Sensor')), ('30', ('Background', 'Sensor')), ('Background', ('Background',)), ('Camera', ('Camera',)), ('Sensor', ('Sensor',))):
    ix = np.flatnonzero(np.isin(fam, fs)); f_, t_ = fam[ix], tk[ix]; rng = np.random.default_rng(20261218); I = np.concatenate([np.flatnonzero(f_ == f)[rng.integers(0, (f_ == f).sum(), (20000, (f_ == f).sum()))] for f in sorted(set(f_))], 1)
    U = sorted(set(t_)); M = np.array([t_ == u for u in U], float); rng = np.random.default_rng(20261218); K = np.stack([np.bincount(r, minlength=len(U)) for r in rng.integers(0, len(U), (20000, len(U)))]).astype(float); R[nm] = dict(cells=len(ix), tasks=len(U))
    for k, x in Q.items():
        v = x[ix]; b = v[I].mean(1); t = (K @ (M @ v)) / (K @ M.sum(1)); R[nm][k] = [round(100 * float(y), 1) for y in (v.mean(), *np.percentile(b, [2.5, 97.5]), *np.percentile(t, [2.5, 97.5]))]
ch = {m: [(c, i, FAM[c], base[c], 'solved' if n[c, i, m]['ok'] else 'lost') for c in CE for i in (0, 1) if n[c, i, m]['ok'] != O[c, i, m]['ok']] for m in ('PP', 'CC')}
json.dump(dict(estimates=R, changed=ch, clean_scene_same_for_two_cells=f'{sum(S)} of {len(S)}', same_start=f'{sum(st)} of {len(st)}'), open(D + '/results/probes/p1.json', 'w'), indent=1)
open(D + '/results/probes/p1_texts.md', 'w').write('| cell | family | tagged (E-0042) | plain (base task definition) |\n|---|---|---|---|\n' + ''.join(f"| {c} | {FAM[c]} | {O[c, 0, 'PP']['desc']} | {n[c, 0, 'PP']['desc']} |\n" for c in CE))
print('clean same', sum(S), len(S), 'start same', sum(st), len(st), 'distinct plain', len({J['desc'] for J in n.values()}))
for nm, r in R.items(): print(nm, r['cells'], r['tasks']); [print('   %-10s %6.1f  cells [%.1f, %.1f]  tasks [%.1f, %.1f]' % (k, *r[k])) for k in Q]
for m, v in ch.items(): print(m, 'changed', len(v), collections.Counter((x[2], x[4]) for x in v)); [print('  ', *x) for x in v]
print({b: [round(100 * float(x[[c in T[b] for c in CE]].mean())) for x in (PT, PN, CT, CN)] for b in T})

with open(D + '/results/probes/p1_episodes.csv', 'w') as fo:
    fo.write('cell,init,seed,family,arm,task,ok_tag,ok_plain,steps_tag,steps_plain,plain_episode_file\n')
    for (c, i, m), J in sorted(n.items()): o = O[c, i, m]; fo.write(f"{c},{i},{J['seed']},{FAM[c]},{m},{base[c]},{int(o['ok'])},{int(J['ok'])},{o['t']},{J['t']},c{J['cell']}_i{i}_{m}\n")
