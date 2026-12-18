# Known-answer tests of analyze.py on synthetic episodes (no simulator, no board). test_analyze.py TMP_DIR
import sys, os, json, shutil, subprocess, random
C = os.path.dirname(os.path.abspath(__file__)); T = sys.argv[1]; TK = (0, 1, 2, 6, 8); sys.path.insert(0, C); from analyze import outcome
R = json.load(open(C + '/../../E-0038/results/m2_ranges.json'))['tasks']; U = {t: [p['init'] for p in R[str(t)]['per_init'] if p['init'] < 20 and p['hi'] - p['lo'] >= .05] for t in TK}; N = sum(map(len, U.values())); assert N == 97
def row(ep, ok, fg, sec, dec):
    m = []
    for t in range(40):
        w = [0.0] * 43; w[0] = t; w[3] = 0.9 + (0.05 if fg and t >= 34 else 0); w[27] = 1.0 if t >= 27 else -1.0; w[31] = w[32] = float(fg and t >= 30); m.append(w)
    return dict(ep=ep, ok=ok, t_ok=round(sec / .05) if ok else None, t=round(sec / .05) if ok else 1200, t_lift=34 if fg else None, z0=0.9, mtr=m, dd=dec, m=dict(arr=[], ev=dict(n_launch=0, stuck=dict(n=0))))
def make(nm, lose=lambda c, a, t, j: False, nofg=lambda c, a, t, j: False, sec=lambda c, a: 6.0, edit=None):
    """lose / nofg(cond, arm, task, j) -> the unit fails / misses its first grasp (j = position among the task's usable units)."""
    D = f'{T}/{nm}'; shutil.rmtree(D, ignore_errors=True); shutil.rmtree(D + '_out', ignore_errors=True); os.makedirs(D)
    for c, arms in (('mov', ('BOARD', 'MIX', 'SIM')), ('s0', ('BOARD', 'SIM'))):
        for a in arms:
            for t in TK:
                for i0 in (0, 10):
                    us = [i for i in U[t] if i0 <= i < i0 + 10]; dd = [1, 2]; P = [dict(ep=i - i0, dec_ms=ms, npu_now=16., npu_prev=16., head=ms - 28, rtt_ms=ms + 40, enc_ms=1., gap_ms=None, srv=[.1, .1, ms + 16 - 11.8, 0.]) for i in us for ms in (49., 51.)]
                    d = dict(args=dict(init0=i0, task=t, m2_belt='step', v=10. if c == 'mov' else 0., policy='sp' if a == 'SIM' else 'pi', dd_mix=0. if a == 'BOARD' else .07, resize_ms=0. if a == 'SIM' else 11.8), e40_noise='1', prof_dec=None if a == 'SIM' else P,
                             rows=[row(i - i0, not lose(c, a, t, U[t].index(i)), not nofg(c, a, t, U[t].index(i)), sec(c, a), dd) for i in us])
                    if edit: edit(d, c, a, t, i0)
                    if d.get('drop'): continue
                    json.dump(d, open(f'{D}/M2_{c}_{a}_t{t}_i{i0}.json', 'w'))
    r = subprocess.run([sys.executable, C + '/analyze.py', D, D + '_out'], capture_output=True, text=True); return r, json.load(open(D + '_out/stage.json')) if r.returncode == 0 else None
def boot(per):  # independent stratified bootstrap: per = {task: list of differences}
    g = random.Random(5); v = sorted(sum(sum(g.choices(x, k=len(x))) for x in per.values()) / N for _ in range(8000)); return v[200], v[7799]
def case(nm, want, lost, won, **kw):
    """lost / won = {task: k}: the first k units of a task fail on the board / the next k fail in sim"""
    L = lambda c, a, t, j: c == 'mov' and ((a in ('BOARD', 'MIX') and j < lost.get(t, 0)) or (a == 'SIM' and lost.get(t, 0) <= j < lost.get(t, 0) + won.get(t, 0)))
    r, S = make(nm, kw.pop('lose', L), **kw); assert S, r.stderr[-800:]; b = S['contrasts']['B: BOARD - SIM, moving']['success']; k = sum(won.values()) - sum(lost.values())
    e = boot({t: [-1] * lost.get(t, 0) + [1] * won.get(t, 0) + [0] * (len(U[t]) - lost.get(t, 0) - won.get(t, 0)) for t in TK})
    assert abs(b['est'] - k / N) < 1e-12 and all(abs(x - y) < .0125 for x, y in zip(b['ci95'], e)), (nm, b, e); assert (S['outcome'], S['rule_holds'], S['rule_gap']) == (want, int(want == 'HOLDS'), int(want == 'GAP')), (nm, S['outcome'], b)
    print(f"ok {nm:14s} {want:10s} B {100*b['est']:+.1f} [{100*b['ci95'][0]:+.1f}, {100*b['ci95'][1]:+.1f}]"); return S
for x, w in (((-.15, -.01), 'GAP'), ((-.10, -.01), 'GAP'), ((-.099, -.01), 'SMALL LOSS'), ((-.05, 0.), 'HOLDS'), ((0., .05), 'HOLDS'), ((0., 0.), 'HOLDS'), ((-.10, .02), 'OPEN'), ((-.05, .10), 'OPEN'), ((.01, .05), 'OPEN'), ((-.2, .2), 'OPEN')): assert outcome(*x) == w, (x, w)
one = {t: 1 for t in TK}; three = {t: 3 for t in TK}
S = case('holds', 'HOLDS', {0: 1, 1: 1}, {2: 1, 6: 1}); assert S['first_grasp_agrees']  # throughput gate fails here: one 60 s failure weighs as much as ten successes
assert S['latency']['mov|BOARD']['steps_decision'] == {'1': .5, '2': .5} and S['latency']['mov|BOARD']['steps_npu_head_only'] == {'1': 1.} and S['latency']['mov|BOARD']['steps_full_round_trip'] == {'2': 1.} and len(S['board_only_failures']) == 2
S = case('identical', 'HOLDS', {}, {}); assert S['throughput_agrees']; case('small_loss', 'SMALL LOSS', {0: 1, 1: 1, 2: 1, 6: 1}, {}); S = case('gap', 'GAP', three, {})
f, d = (S['contrasts'][k]['success']['est'] for k in ('features: MIX - SIM, moving', 'delay: BOARD - MIX, moving')); assert abs(f + 15 / N) < 1e-12 and d == 0
S = case('gap_delay', 'GAP', three, {}, lose=lambda c, a, t, j: c == 'mov' and a == 'BOARD' and j < 3); assert S['contrasts']['features: MIX - SIM, moving']['success']['est'] == 0 and abs(S['contrasts']['delay: BOARD - MIX, moving']['success']['est'] + 15 / N) < 1e-12
case('open_wide', 'OPEN', {0: 4, 1: 4, 2: 3}, {6: 3, 8: 3}); case('open_better', 'OPEN', {}, three)
S = case('grasp_gate', 'HOLDS', {}, {}, nofg=lambda c, a, t, j: c == 'mov' and a == 'BOARD' and j < 3); assert not S['first_grasp_agrees'] and S['throughput_agrees'] and abs(S['contrasts']['B: BOARD - SIM, moving']['first_grasp']['est'] + 15 / N) < 1e-12
S = case('speed_gate', 'HOLDS', {}, {}, sec=lambda c, a: 8. if (c, a) == ('mov', 'BOARD') else 6.); assert S['first_grasp_agrees'] and not S['throughput_agrees'] and abs(S['contrasts']['B: BOARD - SIM, moving']['throughput_ratio']['est'] - .75) < 1e-9
def bad(nm, edit, word): r, S = make(nm, edit=edit); assert S is None and word in r.stderr, (nm, r.stderr[-300:]); print('ok refused:', nm)
bad('missing_job', lambda d, c, a, t, i0: d.update(drop=(c, a, t, i0) == ('mov', 'MIX', 6, 10)), 'missing units'); bad('missing_unit', lambda d, c, a, t, i0: d['rows'].pop() if (c, a, t, i0) == ('s0', 'SIM', 1, 0) else None, 'missing units')
bad('torch_noise', lambda d, c, a, t, i0: d.update(e40_noise='0') if a == 'SIM' else None, 'AssertionError'); bad('board_drawn_delay', lambda d, c, a, t, i0: d['args'].update(dd_mix=.07), 'AssertionError')
for nm, want in (('holds', (1, 0)), ('gap', (0, 1)), ('small_loss', (0, 0)), ('open_wide', (0, 0))):  # rule rows: one per group, SIM 0
    x = [json.loads(l) for l in open(f'{T}/{nm}_out/per_unit.jsonl')]; v = {(r['metric'], r['group']): r['value'] for r in x if r['unit'] == 'rule'}
    assert v == {('rule_holds', 'BOARD'): want[0], ('rule_gap', 'BOARD'): want[1], ('rule_holds', 'SIM'): 0, ('rule_gap', 'SIM'): 0} and len(x) == 4 + 3 * 5 * N and all((r['ran_on'] == 'sim') == r['group'].startswith('SIM') for r in x), (nm, v); print('ok rows', nm)
print('ALL PASS')
