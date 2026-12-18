# Known-answer tests of analyze.py on synthetic episodes (traces built so that first_grasp.py gives the wanted label). test_analyze.py TMP_DIR
import sys, os, json, shutil, subprocess, itertools
C = os.path.dirname(os.path.abspath(__file__)); T = sys.argv[1]; TK = (0, 1, 2, 6, 8)
FL = {'OURSfast': ('sp', 'sync', 1, 8), 'OURSpause': ('sp', 'sync', 24, 8), 'TVfast': ('remote', 'sync', 1, 12), 'TVpause': ('remote', 'sync', 24, 12), 'OURSasync': ('sp', 'async', 2, 8)}
def row(ep, ok, d, E, flag, asy):
    m = []
    for t in range(40):
        w = [0.0] * 43; w[0] = t; w[1:4] = [0, 0.001 * t, 0.9 + (0.05 if ok and t >= 34 else 0)]; w[15:18] = [0.06, 0, 0.95]; w[27] = 1.0 if t >= 27 else -1.0; w[31] = w[32] = float(ok and t >= 30); w[39] = .08; m.append(w)
    s = 8 if asy else d + E; arr = [[o, o + d if not asy else o + 1] for o in range(0, 40 - d, s)]
    return dict(ep=ep, ok=ok, t_ok=39 if ok else None, t=40, holds=0, z0=0.9, mtr=m, m=dict(arr=arr, obslog=[[o, 0, 0.001 * o, .9, 0, 0, 1] for o, _ in arr], ev=dict(n_launch=int(flag), launch_pre=False, stuck=dict(n=0))))
def make(nm, k, flag=lambda *x: False, drop=None, d_bad=None):
    """k(arm, cond, task) -> first grasps out of 30 (the first k inits succeed)."""
    D = f'{T}/{nm}'; shutil.rmtree(D, ignore_errors=True); os.makedirs(D)
    for arm, c, t, j in itertools.product(FL, ('mov', 's0'), TK, range(3)):
        if drop == (arm, c, t, j): continue
        p, md, d, E = FL[arm]; d_ = d_bad if (d_bad and arm == 'TVfast') else d
        rows = [row(e, j * 10 + e < k(arm, c, t), d_, E, flag(arm, c, t, j * 10 + e), md == 'async') for e in range(10)]
        json.dump(dict(args=dict(policy=p, mode=md, d=d, E=E, dauto=int(md == 'async'), v=10.0 if c == 'mov' else 0.0, seed=19000 + 100 * t + 20 + 10 * j, init0=20 + 10 * j), rows=rows), open(f'{D}/{c}_{arm}_t{t}_i{20+10*j}.json', 'w'))
    q = subprocess.run([sys.executable, C + '/analyze.py', D, D + '_out', '--boot', '4000'], capture_output=True, text=True); return q, json.load(open(D + '_out/stage.json')) if q.returncode == 0 else None
def K(o, t): return lambda a, c, k: (o if a[:4] == 'OURS' else t)(a[4:] if a[:4] == 'OURS' else a[2:], c, k)
eff = lambda dm, ds=0, base=27: (lambda T_, c, k: base - ((dm(k) if callable(dm) else dm) if c == 'mov' else ds) * (T_ == 'pause'))  # pause costs dm / ds of 30 units
P0, P12, one = eff(0), eff(12), eff(lambda k: 27 if k == 8 else 0)
def case(nm, k, v, st, A, **kw):  # A: expected estimates of A (OURS, TV) in pp
    q, r = make(nm, k, **kw); assert r, q.stderr; S = r['primary']['status']; got = (r['verdict'], S['OURS'][0], S['TV'][0]); est = [round(100 * r['primary']['res'][p]['A']['est'], 6) for p in ('OURS', 'TV')]
    assert got == (v,) + st and all(abs(x - y) < 1e-6 for x, y in zip(est, A)), (nm, got, est); print('ok', nm, got, est, S['OURS'][1], S['TV'][1], r['why']); return r
case('win', K(P12, P12), 'WIN', ('TIMING', 'TIMING'), (40, 40))
case('kill', K(P0, P0), 'KILL', ('NOT-TIMING', 'NOT-TIMING'), (0, 0))
case('policy_specific', K(P12, P0), 'INCONCLUSIVE', ('TIMING', 'NOT-TIMING'), (40, 0))          # KILL needs OURS not TIMING
case('kill_ours_open', K(eff(12, 12), P0), 'KILL', ('OPEN', 'NOT-TIMING'), (0, 0))
case('tv_only', K(P0, P12), 'INCONCLUSIVE', ('NOT-TIMING', 'TIMING'), (0, 40))
r = case('one_task', K(P12, one), 'INCONCLUSIVE', ('TIMING', 'OPEN'), (40, 18)); assert r['primary']['status']['TV'][1] == 'carried by one task' and abs(r['primary']['res']['TV']['A_min_without_one_task']) < 1e-9
r = case('cost_both', K(P12, eff(12, 12)), 'INCONCLUSIVE', ('TIMING', 'OPEN'), (40, 0)); assert r['primary']['status']['TV'][1] == 'pause costs grasps regardless of motion'
case('gate', K(P12, P12), 'INCONCLUSIVE', ('TIMING', 'TIMING'), (40, 40), flag=lambda a, c, t, i: a == 'TVpause' and c == 'mov' and i >= 26)  # 4/30 = 13% > 10%
case('gate_ref_ignored', K(P12, P12), 'WIN', ('TIMING', 'TIMING'), (40, 40), flag=lambda a, c, t, i: a == 'OURSasync' and i < 9)
# flip: TV's effect sits on 3 units per task (2 cells at <= 10%), removing them leaves A = 0 -> KILL-side status, verdict changes
fl = K(P12, eff(6)); r = case('flip', fl, 'INCONCLUSIVE', ('TIMING', 'TIMING'), (40, 20), flag=lambda a, c, t, i: (a == 'TVpause' and c == 'mov' and 21 <= i < 24) or (a == 'TVfast' and c == 'mov' and 24 <= i < 27)); assert r['primary']['verdict'] == 'WIN' and r['sensitivity']['verdict'] != 'WIN' and r['gate_ok'] and len(r['sensitivity']['removed']['TV']) == 30
q, r = make('missing', K(P0, P0), drop=('TVfast', 's0', 6, 1)); assert r is None and 'same units' in q.stderr; print('ok missing cell refused')
q, r = make('badhold', K(P0, P0), d_bad=2); assert r is None and 'hold' in q.stderr; print('ok wrong hold refused')
sys.path.insert(0, C + '/../../../scripts'); import score; from pathlib import Path
for nm, want in (('win', ('met', 'not met')), ('kill', ('not met', 'met')), ('flip', ('not met', 'not met'))):
    e = Path(T) / ('score_' + nm); (e / 'results').mkdir(parents=True, exist_ok=True); shutil.copy(C + '/../prereg.md', e / 'prereg.md'); shutil.copy(f'{T}/{nm}_out/per_unit.jsonl', e / 'results/per_unit.jsonl')
    q = score.score(e, boot=20); assert tuple(x['status'] for x in q['checks']) == want, q; print('ok score.py', nm, [x['status'] for x in q['checks']], q['problems'])
print('ALL PASS')
