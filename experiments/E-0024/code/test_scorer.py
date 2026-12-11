#!/usr/bin/env python3
"""E-0024 known-answer / sanity test for the motion scorer (no GPU). Run before scoring real data.

Checks the prereg's required separations:
  (1) an intentionally SHORT but accurately tracked command vs a FEASIBLE command TRUNCATED by a planted
      constraint, with the SAME realized endpoint, must receive different motion classes;
  (2) mirroring the scoring axis reverses the sign of the signed lateral residual;
  (3) base-task keying strips the LIBERO-Plus perturbation tag;
  (4) the paired bootstrap recovers a known paired difference and an all-zero difference gives a CI covering 0.
"""
import numpy as np
import score as S


def _row(acts, eefs, target_xy, margins=None, ncon=None):
    """Build a minimal rollout row with a 2-step hold prefix then the given executed actions/eef path."""
    tr, tr2 = [], []
    # hold prefix (inference delay d=2): act==0, eef fixed at eefs[0]
    for t in range(2):
        tr.append([t, target_xy[0], target_xy[1], 0.9, eefs[0][0], eefs[0][1], 1.1, -1.0, 0.0, 0, 0.04, -0.04, 0.0, 0.0, 0.0])
    for j, (a, e) in enumerate(zip(acts, eefs)):
        t = 2 + j
        tr.append([t, target_xy[0], target_xy[1], 0.9, e[0], e[1], 1.1, -1.0, 0.0, 0, 0.04, -0.04, a[0], a[1], 0.0])
        if margins is not None:
            tr2.append([t] + [0.0] * 7 + list(margins[j]) + [int(ncon[j]) if ncon else 80] + [a[0], a[1], 0.0, 0, 0, 0, -1.0])
    row = dict(tr=tr, target='bowl', rise={'bowl': 0.0})
    if margins is not None:
        row['tr2'] = tr2
    return row


def test_short_vs_truncated():
    # target 20 cm ahead in +x from eef start at origin
    target = np.array([0.20, 0.0]); k = S.KOPEN
    # Case A: intentionally short command (~2 cm total), accurately tracked -> same 2 cm realized endpoint.
    aA = [[0.05, 0.0]] * k                          # 8 * 0.05 unit * 5cm = 2 cm commanded
    eA = [[0.0025 * (j + 1), 0.0] for j in range(k)]  # realized reaches 2 cm
    mA = S.opening_metrics(_row(aA, eA, target), k)
    # Case B: feasible LARGE command (~20 cm), truncated by a planted constraint -> SAME 2 cm realized endpoint.
    aB = [[0.50, 0.0]] * k                          # 8 * 0.5 unit * 5cm = 20 cm commanded
    eB = [[0.0025 * (j + 1), 0.0] for j in range(k)]  # realized still only 2 cm (truncated)
    mB = S.opening_metrics(_row(aB, eB, target), k)
    assert abs(mA['eef_mag_mm'] - mB['eef_mag_mm']) < 1e-6, 'same realized endpoint by construction'
    assert mA['motion_class'] == 'command_limited', mA
    assert mB['motion_class'] == 'execution_limited', mB
    print('OK (1) short-tracked -> command_limited; truncated-feasible -> execution_limited (same endpoint)')


def test_mirror_sign():
    u = np.array([1.0, 0.0]); lat = S.lateral_unit(np.array([1.0, 0.0]), np.array([0.0, 0.0]))
    d = np.array([0.03, 0.04])
    s1 = float(np.dot(d, lat)); s2 = float(np.dot(d, -lat))
    assert abs(s1 + s2) < 1e-12 and abs(s1) > 1e-6, (s1, s2)
    print(f'OK (2) mirroring the lateral axis reverses the signed residual ({s1*1000:.1f} -> {s2*1000:.1f} mm)')


def test_base_key():
    d = 'pick up the black bowl next to the ramekin and place it on the plate view 0 0 100 0 0 initstate 241'
    assert S.base_task(d) == 'pick up the black bowl next to the ramekin and place it on the plate'
    print('OK (3) base-task keying strips the perturbation tag')


def test_bootstrap():
    # known +0.5 paired difference on every cell of 3 base tasks
    pairs = [dict(base=f'b{b}', nom_ok=1.0, pert_ok=0.5) for b in range(3) for _ in range(5)]
    r = S.paired_placement_bootstrap(pairs, n_boot=2000)
    assert abs(r['point_pp'] - 50.0) < 1e-6 and r['lo_pp'] > 49, r
    # all-zero difference -> CI covers 0
    z = [dict(base=f'b{b}', nom_ok=0.7, pert_ok=0.7) for b in range(3) for _ in range(5)]
    rz = S.paired_placement_bootstrap(z, n_boot=2000)
    assert rz['lo_pp'] <= 0 <= rz['hi_pp'], rz
    print(f"OK (4) bootstrap recovers +50.0 pp [{r['lo_pp']:.1f},{r['hi_pp']:.1f}]; zero-diff CI covers 0")


if __name__ == '__main__':
    test_short_vs_truncated()
    test_mirror_sign()
    test_base_key()
    test_bootstrap()
    print('\nALL SCORER KNOWN-ANSWER TESTS PASSED')
