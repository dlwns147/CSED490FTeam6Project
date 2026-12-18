# Known answers for analyze.py on synthetic outputs (no simulator): registered panel, outcomes set by hand; expected values computed here from the
# per-task rates (own t and jackknife arithmetic). Usage: test_analyze.py TMP_DIR
import sys, os, json, subprocess, shutil, math, statistics as st
from scipy.stats import t as tq
C = os.path.dirname(os.path.abspath(__file__)); T = sys.argv[1]; R2 = json.load(open(C + '/../results/m2_ranges.json'))
drop = {(int(t), p['init']) for t, v in R2['tasks'].items() for p in v['per_init'] if p['hi'] - p['lo'] < 0.05}
P = {'M1': ((0, 1, 2, 3, 4, 5, 6, 7, 9), 10), 'M2': ((0, 1, 2, 6, 8), 20)}; U = {f: {t: [i for i in range(P[f][1]) if f == 'M1' or (t, i) not in drop] for t in P[f][0]} for f in P}
ARMS = {'mov': ('OURS', 'N', 'TV', 'PI0'), 's0': ('OURS', 'TV')}; SPD = {'OURS': 6.8, 'N': 6.8, 'TV': 20.2, 'PI0': 8.0}
def run(name, win, flag=lambda *k: '', fams=('M1', 'M2'), gated=None, skip=()):
    """win(fam, cond, arm, task, init) -> success; flag(...) -> 'launch' | 'stuck' | ''"""
    D = f'{T}/{name}'; shutil.rmtree(D, ignore_errors=True); shutil.rmtree(D + '_out', ignore_errors=True); os.makedirs(D); cell = {}
    for f in fams:
        for c in ARMS:
            for a in ARMS[c]:
                for t in P[f][0]:
                    for i0 in range(0, P[f][1], 10):
                        rows = []
                        for e in range(10):
                            i = i0 + e
                            if i not in U[f][t]: continue
                            miss = (f, c, a, t, i) in skip; ok = bool(win(f, c, a, t, i)) and not miss; sec = SPD[a] if ok else 60.0; x = cell.setdefault((f, c, a, t), [0, 0.0, 0]); x[0] += ok; x[1] += sec; x[2] += 1
                            if miss: continue
                            g = flag(f, c, a, t, i); rows.append(dict(ep=e, ok=ok, t_ok=round(sec * 20) if ok else None, t=round(sec * 20), t_lift=1, dmin=0, holds=0, ninf=1, m=dict(ev=dict(launch_pre=False, n_launch=int(g == 'launch'), stuck=dict(n=int(g == 'stuck'), steps=0)), suc={})))
                        json.dump(dict(args=dict(init0=i0), rows=rows), open(f'{D}/{f}_{c}_{a}_t{t}_i{i0}.json', 'w'))
    cmd = [sys.executable, C + '/analyze.py', D, D + '_out', '--fams', ','.join(fams)] + (['--gated', gated] if gated is not None else []); r = subprocess.run(cmd, capture_output=True, text=True); assert r.returncode == 0, r.stderr[-1500:]
    S = json.load(open(D + '_out/stage.json')); pu = [json.loads(l) for l in open(D + '_out/per_unit.jsonl')]; rule = {(x['metric'], x['group']): x['value'] for x in pu if x['unit'] == 'rule'}
    near = lambda a, b: abs(a - b) < 1e-9 * max(1, abs(b))
    for f in fams:
        F = S['families'][f]; ts = P[f][0]; p = lambda c, a, t: cell[(f, c, a, t)][0] / cell[(f, c, a, t)][2]
        el = [t for t in ts if p('s0', 'OURS', t) >= .5 and p('s0', 'TV', t) >= .5]; d = [p('mov', 'OURS', t) - p('mov', 'TV', t) - p('s0', 'OURS', t) + p('s0', 'TV', t) for t in el]; mg = [p('mov', 'OURS', t) - p('mov', 'TV', t) for t in ts]
        assert F['eligible'] == el
        def ci(v, lev): h = tq.ppf(.5 + lev / 2, len(v) - 1) * st.stdev(v) / math.sqrt(len(v)); return st.mean(v) - h, st.mean(v) + h
        def th(keep): q = lambda a: (sum(cell[(f, 'mov', a, t)][0] for t in keep) + .5) / sum(cell[(f, 'mov', a, t)][1] for t in keep); return math.log(q('OURS') / q('TV'))
        k = len(ts); ps = [k * th(ts) - (k - 1) * th([x for x in ts if x != t]) for t in ts]; assert near(F['R_move']['est'], math.exp(th(ts)))
        for key, lev in (('ci95', .95), ('ci975', .975)):
            for got, v in ((F['margin'][key], ci(mg, lev)), ([math.log(x) for x in F['R_move'][key]], ci(ps, lev))) + (((F['D'][key], ci(d, lev)),) if len(d) > 1 else ()): assert all(abs(x - y) < 1e-8 for x, y in zip(got, v)), (name, f, key, got, v)
        if d: assert near(F['D']['est'], st.mean(d))
    z = S['families']; print(f"{name:22s} {S['decision']:13s} " + ' | '.join(f"{f} D {'-' if z[f]['D']['est'] is None else format(100*z[f]['D']['est'], '+.0f')} R_move {z[f]['R_move']['est']:.2f} I {z[f]['I']['est']:.2f} {S['primary']['status'].get(f, {}).get('status', 'not gated')}" for f in fams) + f" | {S['verdict']}"); return S, rule
half = lambda i, n=2: i % n == 0
def expect(x, dec, go, riv): S, r = x; assert S['decision'] == dec, S['verdict']; assert r == {('rule_go', 'OURS'): go, ('rule_go', 'TV'): 0, ('rule_rival', 'OURS'): riv, ('rule_rival', 'TV'): 0}; return S
tvhalf = lambda f, c, a, t, i: not (c == 'mov' and a == 'TV' and half(i))
expect(run('GO', tvhalf), 'GO', 1, 0)
s = expect(run('GO_M2_only', lambda f, c, a, t, i: tvhalf(f, c, a, t, i) if f == 'M2' else True), 'GO', 1, 0); assert 'GO on M2 only' in s['verdict']
s = expect(run('equal_fall_100_to_50', lambda f, c, a, t, i: c == 's0' or half(i)), 'RIVAL', 0, 1); assert abs(s['families']['M1']['D']['est']) < 1e-12 and s['families']['M1']['I']['est'] < 0.5  # D = 0 although I = 0.40: "no extra loss for TV"
expect(run('RIVAL_ours_hurt', lambda f, c, a, t, i: not (c == 'mov' and a == 'OURS' and half(i))), 'RIVAL', 0, 1)
expect(run('INCONCLUSIVE_wide', lambda f, c, a, t, i: not (c == 'mov' and a == 'TV' and t in (0, 1) )), 'INCONCLUSIVE', 0, 0)
s = expect(run('UNDECIDED_floor', lambda f, c, a, t, i: c == 's0'), 'INCONCLUSIVE', 0, 0); assert all(x['status'] == 'UNDECIDED' for x in s['primary']['status'].values())
s = expect(run('UNDECIDED_M2_eligible', lambda f, c, a, t, i: (c == 's0' or half(i)) and not (f == 'M2' and a == 'TV' and t in (0, 1))), 'INCONCLUSIVE', 0, 0); assert s['primary']['status']['M2']['status'] == 'UNDECIDED' and s['primary']['status']['M1']['status'] == 'RIVAL'
s = expect(run('one_family_run', tvhalf, fams=('M1',)), 'GO', 1, 0); assert s['primary']['status']['M1']['level'] == 'ci95' and s['gated'] == ['M1']
s = expect(run('M2_run_not_gated', lambda f, c, a, t, i: (c == 's0' or half(i)) if f == 'M1' else tvhalf(f, c, a, t, i), gated='M1'), 'RIVAL', 0, 1); assert 'passed their gates: M1)' in s['verdict']
s, r = run('no_family_gated', tvhalf, gated=''); assert s['decision'].startswith('NO VERDICT') and not r
sl = lambda f, c, a, t, i: 'stuck' if c == 'mov' and a == 'TV' and half(i) else ''  # every TV failure is a stuck episode: GO only through artefacts
s = expect(run('sensitivity_flip', tvhalf, flag=sl), 'INCONCLUSIVE', 0, 0); assert s['primary']['decision'] == 'GO' and s['sensitivity']['decision'] == 'RIVAL' and s['sensitivity']['families']['M1']['n_units'] == 45
s = expect(run('sensitivity_same', tvhalf, flag=lambda f, c, a, t, i: 'launch' if c == 's0' and a == 'OURS' and i == 3 else ''), 'GO', 1, 0); assert s['sensitivity']['families']['M1']['n_units'] == 81  # flagged in a static cell: leaves all four
s = expect(run('TV_zero_moving', lambda f, c, a, t, i: not (c == 'mov' and a == 'TV')), 'GO', 1, 0); assert s['families']['M1']['unsmoothed']['R_move'] is None
s, _ = run('missing_unit', lambda *k: True, skip={('M1', 'mov', 'OURS', 3, 7)}); assert s['missing'] == [['M1', 'mov', 'OURS', 3, 7]] and s['families']['M1']['count']['mov|OURS'][:2] == [89, 90]
# scripts/score.py on the GO and RIVAL outputs, with the registered predictions block
sys.path.insert(0, C + '/../../../scripts'); import score; from pathlib import Path
for nm, want in (('GO', ('met', 'not met')), ('RIVAL_ours_hurt', ('not met', 'met')), ('sensitivity_flip', ('not met', 'not met'))):
    e = Path(T) / ('score_' + nm); (e / 'results').mkdir(parents=True, exist_ok=True); shutil.copy(C + '/../prereg.md', e / 'prereg.md'); shutil.copy(f'{T}/{nm}_out/per_unit.jsonl', e / 'results/per_unit.jsonl')
    q = score.score(e, boot=20); assert tuple(x['status'] for x in q['checks']) == want, q; print('score.py on', nm, [x['status'] for x in q['checks']], 'problems:', q['problems'])
print('ALL PASS')
