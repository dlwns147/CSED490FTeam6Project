#!/usr/bin/env python3
"""Known-answer contrast + decision cases for finalize.py on synthetic rollouts (no GPU).
Case K: 3 cells x 3 draws, nominal always ok, perturbed ok in 1 of 2 cells' draws -> known paired difference.
Case M: one perturbed draw missing -> finalize must exit 1 and write no finalize.done.
"""
import json, os, subprocess, sys, tempfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from test_scorer import _row
import numpy as np

def mk(d, arm, t, n, ok, short):
    k = 8
    a = [[0.05, 0.0]] * k if short else [[0.5, 0.0]] * k
    e = [[0.0025 * (j + 1), 0.0] for j in range(k)]
    r = _row(a, e, np.array([0.2, 0.0]), margins=[[0.5] * 7] * k)
    r.update(ok=ok, t=80, t_ok=80 if ok else None, t_lift=50, ninf=10, dmin=0.05)
    json.dump(dict(desc='pick up X view 0 0 100 0 0 initstate 1' if arm == 'pert' else 'pick up X', rows=[r]),
              open(f'{d}/{arm}_t{t}_n{n}.json', 'w'))

def run(roll, out, tasks, extra=()):
    return subprocess.run([sys.executable, f'{HERE}/finalize.py', '--rollouts', roll, '--out', out,
                           '--tasks', tasks, *extra], capture_output=True, text=True)

if __name__ == '__main__':
    tmp = tempfile.mkdtemp(prefix='e24_fin_', dir=os.environ.get('SCRATCH', None))
    try:
        roll = f'{tmp}/r'; os.makedirs(roll)
        for t in (1, 2, 3):
            for n in range(3):
                mk(roll, 'nom', t, n, True, False)
                mk(roll, 'pert', t, n, (t == 1), True)   # pert ok only in cell 1 -> diffs 0, 1, 1
        r = run(roll, f'{tmp}/o', '1,2,3')
        assert r.returncode == 0, r.stderr + r.stdout
        m = json.load(open(f'{tmp}/o/metrics.json'))
        assert abs(m['placement_pair']['point_pp'] - 100 * 2 / 3) < 1e-6, m['placement_pair']
        assert os.path.exists(f'{tmp}/o/finalize.done')
        print(f"KNOWN-ANSWER: expected nominal-minus-perturbed +66.67 pp, actual {m['placement_pair']['point_pp']:.2f} pp; "
              f"rescue cells {m['qualified_cells']} (expected [2, 3])")
        assert m['qualified_cells'] == [2, 3]
        os.remove(f'{roll}/pert_t2_n1.json')                # decision case M: partial arm
        r = run(roll, f'{tmp}/o2', '1,2,3')
        assert r.returncode == 1 and not os.path.exists(f'{tmp}/o2/finalize.done'), (r.returncode, r.stdout)
        m2 = json.load(open(f'{tmp}/o2/metrics.json'))
        assert m2['cells_missing'] == [2] and m2['n_cells'] == 2
        print('DECISION CASE M: missing perturbed draw -> exit 1, no finalize.done, cell 2 dropped from pairs (expected = actual)')
        r = run(roll, f'{tmp}/o3', '1,2,3', ['--partial-ok'])
        assert r.returncode == 0 and not os.path.exists(f'{tmp}/o3/finalize.done')
        print('DECISION CASE P: --partial-ok -> exit 0, still no finalize.done (expected = actual)')
        print('ALL FINALIZE TESTS PASSED')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
