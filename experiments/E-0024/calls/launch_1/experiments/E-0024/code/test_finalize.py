#!/usr/bin/env python3
"""Known-answer contrast + decision cases for finalize.py on synthetic rollouts (no GPU), fix-round-2 schema (tr3, scene0, ctrl, args).
K : cells with unequal counts per base task, nominal always ok, perturbed ok only in some -> cell-weighted paired difference.
M : one perturbed draw missing -> exit 1, no finalize.done.   P: --partial-ok -> exit 0, no finalize.done.
R : resume validation: mislabeled file (wrong arm / wrong noise seed / empty trace) is not valid and not finalized.
D : discordance in both directions by base task.   E: pair with a different non-robot scene is ineligible and excluded.
"""
import json, os, subprocess, sys, tempfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from test_scorer import _row
import run_panel as RP
import numpy as np

def mk(d, arm, t, n, ok, short, base='X', scene='s0', args_over=None, empty=False, nsteps=10, mutate=None, obs0=None):
    """Synthetic rollout, fix-round-2 trace schema: nsteps control steps, t = 0..nsteps-1, 2 hold steps then executed actions."""
    k = 8
    a = [[0.05, 0.0]] * k if short else [[0.5, 0.0]] * k
    e = [[0.0025 * (j + 1), 0.0] for j in range(k)]
    r = _row(a, e, np.array([0.2, 0.0]), margins=[[0.5] * 7] * k)
    r.update(ok=ok, t=80, t_ok=80 if ok else None, t_lift=50, ninf=10, dmin=0.05)
    act = lambda t: a[t - 2][0] if 2 <= t < 2 + k else 0.0
    r['tr'] = [row[:] for row in r['tr'][:2]] + r['tr'][2:]
    r['tr'] = r['tr'][:nsteps]
    r['t'] = len(r['tr'])   # recorded episode length = saved steps (trace_status checks it)
    r['tr2'] = [[t] + [0.0] * 7 + [0.5] * 7 + [80] + [act(t), 0, 0, 0, 0, 0, -1.0] for t in range(len(r['tr']))]
    r['tr3'] = [] if empty else [dict(t=t, t_plan=(None if t < 2 else 0), i=(None if t < 2 else t), acts=max(0, min(t - 1, k)), holds=min(t, 2),
                raw=[act(t), 0, 0, 0, 0, 0, -1], clip=[act(t), 0, 0, 0, 0, 0, -1],
                ee_pre=[0.0025 * (t - 2), 0, 1.0], ee_post=[0.0025 * (t - 1), 0, 1.0], goal_pos=[0.0025 * (t - 2) + 0.05 * act(t), 0, 1.0], ee_ctrl=[0, 0, 1.0],
                robot_contacts=[], ncon=87, obs_sha='h%d' % t, nonrobot_sha='n') for t in range(len(r['tr']))]
    r['scene0'] = dict(bodies={'obj': [0.0] * 7}, nonrobot_bodies_sha=scene, nonrobot_qpos_sha='q', obs0_sha=obs0 or arm,
                       arm_qpos=[0.0] * 7 if arm == 'nom' else [0.1] * 7)
    r['ctrl'] = dict(output_max=[0.05] * 6)
    if mutate: mutate(r)
    args = dict(RP.EXPECT, task=t, armnom=1 if arm == 'nom' else 0, noise_seed=n); args.update(args_over or {})
    json.dump(dict(args=args, desc=f'pick up {base} view 0 0 100 0 0 initstate 1' if arm == 'pert' else f'pick up {base}', rows=[r]),
              open(f'{d}/{arm}_t{t}_n{n}.json', 'w'))

def run(roll, out, tasks, extra=()):
    return subprocess.run([sys.executable, f'{HERE}/finalize.py', '--rollouts', roll, '--out', out,
                           '--tasks', tasks, *extra], capture_output=True, text=True)

if __name__ == '__main__':
    tmp = tempfile.mkdtemp(prefix='e24_fin_', dir=os.environ.get('SCRATCH', None))
    try:
        roll = f'{tmp}/r'; os.makedirs(roll)
        # base A: cells 1,2,3 ; base B: cell 4.  nominal always ok; pert ok only in cell 1 and 4 -> diffs 0,1,1,0
        base = {1: 'A', 2: 'A', 3: 'A', 4: 'B'}
        for t in (1, 2, 3, 4):
            for n in range(3):
                mk(roll, 'nom', t, n, True, False, base[t])
                mk(roll, 'pert', t, n, t in (1, 4), True, base[t])
        r = run(roll, f'{tmp}/o', '1,2,3,4')
        assert r.returncode == 0, r.stderr + r.stdout
        m = json.load(open(f'{tmp}/o/metrics.json'))
        # cell-weighted mean of (0,1,1,0) = 50 pp; base-weighted (A=2/3, B=0) would be 33.3 pp
        assert abs(m['placement_pair']['point_pp'] - 50.0) < 1e-6, m['placement_pair']
        assert os.path.exists(f'{tmp}/o/finalize.done')
        print(f"KNOWN-ANSWER K: unequal cells (A:3, B:1), expected cell-weighted +50.00 pp (base-weighted would be +33.33), actual {m['placement_pair']['point_pp']:.2f} pp; "
              f"rescue cells {m['qualified_cells']} (expected [2, 3])")
        assert m['qualified_cells'] == [2, 3]
        d = m['discordance_by_base_task']
        assert d['ALL'] == dict(n=12, nom_only=6, pert_only=0, both=6, neither=0) and d['pick up A']['nom_only'] == 6 and d['pick up B']['nom_only'] == 0, d
        print('DISCORDANCE D1: expected ALL n=12 nom_only=6 pert_only=0 both=6; A nom_only=6, B nom_only=0 (actual = expected)')
        os.remove(f'{roll}/pert_t2_n1.json')
        r = run(roll, f'{tmp}/o2', '1,2,3,4')
        assert r.returncode == 1 and not os.path.exists(f'{tmp}/o2/finalize.done'), (r.returncode, r.stdout)
        m2 = json.load(open(f'{tmp}/o2/metrics.json'))
        assert m2['cells_missing'] == [2] and m2['n_cells'] == 3
        print('DECISION CASE M: missing perturbed draw -> exit 1, no finalize.done, cell 2 dropped from pairs (expected = actual)')
        r = run(roll, f'{tmp}/o3', '1,2,3,4', ['--partial-ok'])
        assert r.returncode == 0 and not os.path.exists(f'{tmp}/o3/finalize.done')
        print('DECISION CASE P: --partial-ok -> exit 0, still no finalize.done (expected = actual)')
        # R: mislabeled / incomplete files
        mk(roll, 'pert', 2, 1, False, True, 'A', args_over=dict(armnom=1))          # nominal pose saved under a perturbed name
        assert not RP.out_ok(f'{roll}/pert_t2_n1.json', 2, 'pert', 1)
        mk(roll, 'pert', 2, 1, False, True, 'A', args_over=dict(noise_seed=2))      # wrong noise seed
        assert not RP.out_ok(f'{roll}/pert_t2_n1.json', 2, 'pert', 1)
        mk(roll, 'pert', 2, 1, False, True, 'A', args_over=dict(task=3))            # wrong task
        assert not RP.out_ok(f'{roll}/pert_t2_n1.json', 2, 'pert', 1)
        mk(roll, 'pert', 2, 1, False, True, 'A', args_over=dict(nfe=2))             # wrong configuration
        assert not RP.out_ok(f'{roll}/pert_t2_n1.json', 2, 'pert', 1)
        mk(roll, 'pert', 2, 1, False, True, 'A', empty=True)                        # empty aligned trace
        assert not RP.out_ok(f'{roll}/pert_t2_n1.json', 2, 'pert', 1)
        r = run(roll, f'{tmp}/o4', '1,2,3,4')
        assert r.returncode == 1 and not os.path.exists(f'{tmp}/o4/finalize.done')
        mk(roll, 'pert', 2, 1, False, True, 'A')                                    # correct again
        assert RP.out_ok(f'{roll}/pert_t2_n1.json', 2, 'pert', 1)
        print('DECISION CASE R: wrong arm / noise seed / task / config / empty trace -> not valid, not skipped on resume, finalize exit 1 (expected = actual)')
        # E: ineligible pair (non-robot scene differs between arms) in cell 3
        for n in range(3): mk(roll, 'pert', 3, n, True, True, 'A', scene='s_other')
        r = run(roll, f'{tmp}/o5', '1,2,3,4')
        m5 = json.load(open(f'{tmp}/o5/metrics.json'))
        assert m5['cells_ineligible'] == [3] and m5['n_cells'] == 3, m5['cells_ineligible']
        print('DECISION CASE E: non-robot scene differs across pose arms in cell 3 -> cell ineligible, excluded from placement (expected = actual)')
        # D2: opposing rescues (pert-only success) counted in the other direction
        for n in range(3): mk(roll, 'pert', 3, n, True, True, 'A'); mk(roll, 'nom', 3, n, False, False, 'A')
        r = run(roll, f'{tmp}/o6', '1,2,3,4'); m6 = json.load(open(f'{tmp}/o6/metrics.json'))
        assert m6['discordance_by_base_task']['pick up A']['pert_only'] == 3, m6['discordance_by_base_task']
        print('DISCORDANCE D2: cell 3 reversed -> A pert_only=3 (expected = actual)')
        # (1) planted trace failures: each must be rejected by out_ok (not skipped on resume) and stop finalize; early termination is kept
        P = f'{roll}/pert_t2_n1.json'
        def bad(name, fn, **kw):
            mk(roll, 'pert', 2, 1, False, True, 'A', mutate=fn, **kw)
            assert not RP.out_ok(P, 2, 'pert', 1), name
            rr = run(roll, f'{tmp}/ob', '1,2,3,4'); assert rr.returncode == 1 and not os.path.exists(f'{tmp}/ob/finalize.done'), name
        def ts(r): r['tr3'][4]['t'] = 5
        def nocon(r): del r['tr3'][3]['robot_contacts']
        def noclip(r): del r['tr3'][3]['clip']
        def noee(r): r['tr3'][6]['ee_post'] = [0.0]
        def jump(r): r['tr3'][5]['acts'] += 2
        def idx(r): r['tr3'][5]['i'] = 99
        def short3(r): r['tr3'] = r['tr3'][:6]
        def tr2ts(r): r['tr2'][3][0] = 7
        for nm, fn in (('timestamp', ts), ('no robot_contacts', nocon), ('no clip', noclip), ('bad ee_post', noee), ('acts jump', jump),
                       ('exec index', idx), ('tr3 shorter than episode', short3), ('tr2 timestamp', tr2ts)): bad(nm, fn)
        def t80(r): r['t'] = 80
        bad('recorded t=80 but 6 saved steps', t80, nsteps=6)                    # same traces, longer recorded episode: truncated rollout rejected
        mk(roll, 'pert', 2, 1, False, True, 'A', nsteps=6)                       # early termination: 6 valid steps, 4 executed < 8
        assert RP.out_ok(P, 2, 'pert', 1)
        rr = run(roll, f'{tmp}/oe', '1,2,3,4'); assert rr.returncode == 0, rr.stdout + rr.stderr
        oo = [json.loads(l) for l in open(f'{tmp}/oe/outputs.jsonl')]
        x = [o for o in oo if o['task'] == 2 and o['arm'] == 'pert' and o['noise'] == 1][0]
        assert x['opening'].get('inconclusive') and x['ok'] is False
        assert any(json.loads(l)['unit'] == '2' and json.loads(l)['metric'] == 'placement_success' for l in open(f'{tmp}/oe/per_unit.jsonl'))
        print('PLANTED (1): 8 corrupted traces (timestamp, missing robot_contacts / clip, bad ee_post, acts jump, exec index, short tr3, tr2 timestamp) -> out_ok False and finalize exit 1, no finalize.done; truncated rollout (6 saved steps, recorded t=80) -> out_ok False and finalize exit 1; genuine early termination (6 steps, t=6) -> valid, placement kept, opening inconclusive (expected = actual)')
        mk(roll, 'pert', 2, 1, False, True, 'A')
        # (3) a reset that changes between draws: pert arm in cell 2 draw 1 has another scene hash / other first observation
        mk(roll, 'pert', 2, 1, False, True, 'A', scene='s_drift')
        rr = run(roll, f'{tmp}/oc', '1,2,3,4'); mc = json.load(open(f'{tmp}/oc/metrics.json'))
        pcs = [json.loads(l) for l in open(f'{tmp}/oc/pair_check.jsonl')]
        assert 2 in mc['cells_ineligible'] and all(not p['eligible'] for p in pcs if p['task'] == 2), mc['cells_ineligible']
        mk(roll, 'pert', 2, 1, False, True, 'A', obs0='drift')
        rr = run(roll, f'{tmp}/oc2', '1,2,3,4'); assert 2 in json.load(open(f'{tmp}/oc2/metrics.json'))['cells_ineligible']
        mk(roll, 'nom', 3, 2, True, False, 'A', mutate=lambda r: r['scene0'].update(arm_qpos=[0.01] * 7))
        rr = run(roll, f'{tmp}/oc3', '1,2,3,4'); assert 3 in json.load(open(f'{tmp}/oc3/metrics.json'))['cells_ineligible']
        print('PLANTED (3): start changes across draws (scene hash / first observation / initial joint pose of one arm) -> cell ineligible in all three cases (expected = actual)')
        mk(roll, 'pert', 2, 1, False, True, 'A'); mk(roll, 'nom', 3, 2, True, False, 'A')
        # (4) finalize.sh: failing finalize.py must stop before the scorer
        sh = f'{HERE}/finalize.sh'; mark = f'{tmp}/scorer_ran'
        open(f'{tmp}/score_stub.sh', 'w').write(f'#!/bin/bash\necho "$@" > {mark}\n'); os.chmod(f'{tmp}/score_stub.sh', 0o755)
        env = dict(os.environ, FIN_SKIP_PULL='1', FIN_SCORE=f'{tmp}/score_stub.sh', FIN_ARGS='--tasks 1,2,3,4')
        os.remove(f'{roll}/pert_t4_n2.json')                                    # planted failing finalize: one rollout missing
        rr = subprocess.run(['bash', sh], env=dict(env, FIN_ROLL=roll, FIN_OUT=f'{tmp}/f1'), capture_output=True, text=True)
        assert rr.returncode != 0 and not os.path.exists(mark), (rr.returncode, os.path.exists(mark), rr.stdout[-300:], rr.stderr[-300:])
        mk(roll, 'pert', 4, 2, True, True, 'B')
        mk(roll, 'pert', 3, 2, True, True, 'A')
        rr = subprocess.run(['bash', sh], env=dict(env, FIN_ROLL=roll, FIN_OUT=f'{tmp}/f2'), capture_output=True, text=True)
        print('finalize.sh good run rc', rr.returncode, rr.stderr[-200:])
        assert os.path.exists(mark), rr.stderr[-300:]
        print('PLANTED (4): finalize.sh with a missing rollout -> exit non-zero, scorer NOT run; with a complete set -> scorer runs (expected = actual)')
        print('ALL FINALIZE TESTS PASSED')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
