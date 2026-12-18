# E-0043: known-answer tests of analyze.py on synthetic episodes (no simulator, no board). Usage: test_analyze.py TMP_DIR S|B (stage)
import sys, os, json, math, random, shutil, subprocess
C = os.path.dirname(os.path.abspath(__file__)); T = sys.argv[1]; ST = sys.argv[2]; sys.path.insert(0, C); from analyze import verdict, panel, ARMS
U = json.load(open(C + '/../results/units.json')); K = dict(board_checkpoint='rel', stage=ST); SIM = ST == 'S'; V_ = lambda w: 'SIM-' + w if SIM and w != 'OPEN' else w; os.makedirs(T, exist_ok=True); json.dump(K, open(T + '/config.json', 'w')); json.dump(dict(ms=[1190., 1201.]), open(T + '/tv_pi_ms_rel.json', 'w')); json.dump(dict(ms=[1190., 1260.]), open(T + '/tv_pi_ms.json', 'w')); TK = U['tasks']; SB = U['seed_base']
COLS = 't,cmd_off,cmd_v,act_off,px,py,pz,bx,by,bz'.split(',')
def row(ep, ok, sec, arm, P):
    n = 4; st = [[k, .001 * k, 0, 0, 0, 0, 0, .01, 0, 0] for k in range(n)]; k = 4 if sec is None else round(sec / .05); d = dict(OURS=2, TV=24, PI0=3, TV0=0, TV7=7, TVX=24)[arm]; arr = [[j * 40, j * 40 + d] for j in range(2)]
    if SIM or arm in ('OURS', 'TV', 'PI0'): P += [dict(ep=ep, step=a, dec_ms=d * 50 - 10., where='gpu' if SIM or arm == 'PI0' else 'pi', raw_crc=1, chunk_crc=2, rtt_ms=1., gap_ms=None) for a, _ in arr]
    if ok: st = st + [[j, 0, 0, 0, 0, 0, 0, .02, 0, 0] for j in range(4, k)]
    m = []
    for t in range(40): w = [0.] * 43; w[0] = t; w[3] = .9 + (.05 if t >= 34 else 0); w[27] = 1. if t >= 27 else -1.; w[31] = w[32] = float(t >= 30); m.append(w)
    return dict(ep=ep, ok=ok, dd=[d, d] if arm in (('TV', 'TVX') if SIM else ('OURS', 'TV', 'PI0')) else None, z0=.9, mtr=m, st=st, st_cols=COLS, stay=dict(acc={'3': [k, k + 60]} if ok else {}, rel=[[k, .02, 1.]]), m=dict(arr=arr, rng=[-.05, .1], suc=dict(lifted=True)))
RUNT = lambda a: dict(device='cuda:1', devices=['cuda:1'], gpu_name='NVIDIA GeForce RTX 3090', gpu_uuid='GPU-0000', ckpt_sha256='sha_' + dict(TV0='TV', TV7='TV').get(a, a), dtype='torch.float32', stored_bytes=4, server='fixture')
def make(nm, ok, sec, edit=None, args=()):
    """ok(cond, arm, task, j) -> solved; sec(cond, arm, task) -> seconds when solved; j = position among the task's units"""
    D = f'{T}/{nm}'; shutil.rmtree(D, ignore_errors=True); shutil.rmtree(D + '_out', ignore_errors=True); os.makedirs(D)
    for c in ('mov', 's0'):
        for a in ARMS:
            for t in TK:
                u = U['units'][str(t)][c]
                for lo, hi in ((10, 14), (15, 19), (2, 9)):
                    I = [i for i in u if lo <= i <= hi]
                    if not I: continue
                    P = []; g = dict(arm=a, cond=c, task=t, init0=lo, stay=3, stage=1, m1=1, v=10. if c == 'mov' else 0., seed=SB + 100 * t + lo, policy=('sp' if SIM else 'pi') if a == 'OURS' else 'remote', ckpt='t2_ours_para_t.pt', dd_file='x/' + dict(TV='tv_pi_ms_rel.json', TVX='tv_pi_ms.json').get(a, ''), pace=int(a in ('OURS', 'TV') and not SIM), dd_mix=0., rck=dict(TV='rel@gpu' if SIM else 'rel@pi', TV0='rel@gpu', TV7='rel@gpu', TVX='bc@gpu').get(a, ''))
                    d = dict(args=g, runtime=RUNT(a), e40_noise='1', prof_dec=P, rows=[row(i - lo, bool(ok(c, a, t, u.index(i))), sec(c, a, t), a, P) for i in I])
                    if edit and edit(d, c, a, t, lo): continue
                    json.dump(d, open(f'{D}/{a}_{c}_t{t}_i{lo}.json', 'w'))
    r = subprocess.run([sys.executable, C + '/analyze.py', D, D + '_out', '--config', T + '/config.json', '--delays', T, *args], capture_output=True, text=True); return r, json.load(open(D + '_out/stage.json')) if r.returncode == 0 else None
def boot(ok, sec, tasks, n=4000):  # independent two-level bootstrap in plain python: ratio of T and difference of Y, OURS against TV, moving
    g = random.Random(7); E = {t: [[(int(bool(ok('mov', a, t, j))), sec('mov', a, t) if ok('mov', a, t, j) else 60.) for a in ('OURS', 'TV')] for j in range(15)] for t in tasks}; R, D = [], []
    for _ in range(n):
        k = [0, 0]; s = [0., 0.]
        for t in g.choices(tasks, k=len(tasks)):
            for e in g.choices(E[t], k=15):
                for z in (0, 1): k[z] += e[z][0]; s[z] += e[z][1]
        R.append(k[0] / s[0] / (k[1] / s[1]) if k[1] else math.inf); D.append((k[0] - k[1]) / (15 * len(tasks)))
    R.sort(); D.sort(); q = lambda x: (x[int(.025 * n)], x[int(.975 * n) - 1]); return q(R), q(D)
# the rule on hand-made intervals, the order first
for r, d, r5, d5, w in (((2, 4), (-.05, .1), (2, 4), (-.05, .1), 'WIN'), ((2, 4), (-.05, .1), (2, 4), (-.11, .1), 'OPEN'), ((2, 4), (-.05, .1), (.9, 4), (-.05, .1), 'OPEN'), ((2, 4), (-.10, .1), (2, 4), (-.05, .1), 'OPEN'), ((1, 4), (0, .1), (2, 4), (0, .1), 'OPEN'), ((2, 4), (-.09, -.01), (2, 4), (-.05, .1), 'LOSS'),
                         ((.5, .99), (.1, .2), (2, 4), (0, .1), 'LOSS'), ((.5, 1), (-.1, 0), (2, 4), (0, .1), 'OPEN'), ((2, 4), (-.05, .1), None, None, 'WIN')): assert verdict(r, d, r5, d5) == w, (r, d, r5, d5, w)
for r_, d_, w in (((.5, .99), (-.1, .2), 'LOSS'), ((.5, 2), (-.1, -.01), 'LOSS'), ((1.1, 2), (-.05, .1), 'WIN'), ((.9, 2), (-.05, .1), 'OPEN')): assert panel(r_, d_) == w, (r_, d_, w)
# the whole verdict: LOSS on the full panel stays LOSS; LOSS only without task 5 is OPEN; WIN needs both
assert verdict((.5, .99), (.1, .2), (2, 4), (0, .1)) == 'LOSS' and verdict((2, 4), (0, .1), (.5, .9), (-.1, -.01)) == 'OPEN' and verdict((2, 4), (0, .1), (2, 4), (0, .1)) == 'WIN' and verdict((.5, .99), (.1, .2), (.5, .99), (.1, .2)) == 'LOSS'; print('ok rule table')
def case(nm, want, ok, sec, full_win=None, say=None):
    r, S = make(nm, ok, sec); assert S, r.stderr[-1500:]; m = S['contrasts']['OURS / TV | mov']; f = lambda a, TT=TK: (sum(bool(ok('mov', a, t, j)) for t in TT for j in range(15)), sum(sec('mov', a, t) if ok('mov', a, t, j) else 60. for t in TT for j in range(15)))
    (k1, s1), (k2, s2) = f('OURS'), f('TV'); assert abs(m['ratio'] - (k1 / s1) / (k2 / s2)) < 1e-9 and abs(m['diff'] - (k1 - k2) / 150) < 1e-12, (nm, m)
    (rl, rh), (dl, dh) = boot(ok, sec, TK); near = lambda a, b, w: abs(a - b) <= w; tol = .06 * max(1, m['ratio_ci'][1]); assert near(m['ratio_ci'][0], rl, tol) and near(m['ratio_ci'][1], rh, 2 * tol) and near(m['diff_ci'][0], dl, .02) and near(m['diff_ci'][1], dh, .02), (nm, m, rl, rh, dl, dh)
    x = {(y['metric'], y['group']): y['value'] for y in map(json.loads, open(f'{T}/{nm}_out/per_unit.jsonl')) if y['unit'] == 'rule'}; assert x == {('rule_win', 'OURS'): int(want == 'WIN'), ('rule_loss', 'OURS'): int(want == 'LOSS'), ('rule_win', 'TV'): 0, ('rule_loss', 'TV'): 0}, x
    assert S['verdict'] == V_(want) and len(S['leave_one_task_out']) == 10, (nm, S['verdict'], m, S['without_task5']); assert full_win is None or (S['all_tasks_win_condition'], S['without_task5']['win_condition']) == full_win, (nm, S['all_tasks_win_condition'], S['without_task5']); assert 'may_say_lead_is_decision_time' not in S and all(S['ratios_moving'][k]['ci'][0] <= S['ratios_moving'][k]['ci'][1] for k in ('TV0 / TV', 'OURS / TV0')) and 'decision time' not in open(f'{T}/{nm}_out/stage.md').read().replace('Decision time reported', ''), nm
    print(f"ok {nm:16s} {want:5s} ratio {m['ratio']:.2f} [{m['ratio_ci'][0]:.2f}, {m['ratio_ci'][1]:.2f}] diff {100*m['diff']:+.1f} [{100*m['diff_ci'][0]:+.1f}, {100*m['diff_ci'][1]:+.1f}] without task 5: ratio {S['without_task5']['ratio_ci'][0]:.2f} diff {100*S['without_task5']['diff_ci'][0]:+.1f}", flush=True); return S
sec = lambda c, a, t: dict(OURS=10., TV=25., TV0=10., TV7=14., TVX=25., PI0=9.)[a]; alt = lambda k: (lambda t, j: j % 15 >= k)
W2 = lambda c, a, t, j: c == 's0' or (j + t) % 15 >= (1 if a in ('OURS', 'TV0') else 2)
S = case('win', 'WIN', W2, sec, (True, True), True)
assert S['cells']['OURS | mov']['ok'] == 140 and abs(S['cells']['OURS | mov']['per_min'] - 60 * 140 / (140 * 10 + 600)) < 1e-9 and abs(S['secondary']['window_charged']['s0']['ratio'] - 28 / 13) < 1e-9 and S['decision_ms']['TV | mov']['dec_ms'][0] == 1190. and S['cells']['TV | mov']['offset_cm'] == [2., 2.]
case('win_not_cause', 'WIN', W2, lambda c, a, t: 20. if a == 'TV0' else sec(c, a, t), (True, True), False)
case('loss_success', 'LOSS', lambda c, a, t, j: (j + t) % 15 >= (4 if a == 'OURS' else 0), sec)
case('loss_rate', 'LOSS', lambda c, a, t, j: (j + t) % 15 >= 1, lambda c, a, t: 30. if a == 'OURS' else 15.)
case('open_success', 'OPEN', lambda c, a, t, j: (t * 7 + j * 4) % 15 >= (4 if a == 'OURS' else 2) if a in ('OURS',) else (t * 11 + j * 7) % 15 >= 4, sec)
# task 5 alone decides: TurboVLA 0/15 there; on the other nine tasks both fail 4 of 15 on different units, so the lower bound of the difference without task 5 is below -10 pp
def t5(c, a, t, j):
    if t == 5: return a == 'OURS'
    return (t * 7 + j * 4) % 15 >= T5[0] if a == 'OURS' else (t * 11 + j * 7) % 15 >= T5[1]
T5 = (4, 4); S = case('win_only_task5', 'OPEN', t5, sec, (True, False))
def bad(nm, edit, word, args=()): r, S = make(nm, lambda c, a, t, j: j > 0, sec, edit, args); assert S is None and word in r.stderr and not os.path.exists(f'{T}/{nm}_out/stage.json'), (nm, r.stderr[-400:]); print('ok refused:', nm)
bad('missing_job', lambda d, c, a, t, lo: (c, a, t, lo) == ('mov', 'TV', 9, 2), 'INCOMPLETE PANEL'); bad('missing_unit', lambda d, c, a, t, lo: d['rows'].pop() and None if (c, a, t, lo) == ('s0', 'PI0', 3, 10) else None, 'INCOMPLETE PANEL'); bad('extra_unit', lambda d, c, a, t, lo: (d['prof_dec'].extend([dict(x, ep=9) for x in d['prof_dec'] if x['ep'] == 4]), d['rows'].append(dict(d['rows'][-1], ep=9)))[1] if (c, a, t, lo) == ('s0', 'TV0', 1, 10) else None, 'INCOMPLETE PANEL')
def slow(d, c, a, t, lo):
    if (c, a, t, lo) == ('mov', 'TV', 4, 10):
        if SIM: d['rows'][0]['m']['arr'][0][1] += 2
        else: d['prof_dec'][0]['dec_ms'] = 1201.
bad('delay_rule', slow, 'delay rule'); bad('wrong_checkpoint', lambda d, c, a, t, lo: d['args'].update(rck='bc@gpu') if a == 'TV' else None, 'checkpoint'); SIM or bad('not_on_board', lambda d, c, a, t, lo: [x.update(where='gpu') for x in d['prof_dec']] and None if a == 'TV' else None, 'not decided on the board')
# review_2 counterexample: six of the other nine tasks each lose one unit that only TV solved, ten successes only OURS has on task 5, OURS clearly faster: the panel without task 5 is a LOSS, so no SIM-WIN
SIX = (0, 1, 2, 3, 4, 6)
def cx(c, a, t, j):
    if c == 's0': return True
    if t == 5: return a == 'OURS' and j < 10
    return not (a == 'OURS' and t in SIX and j == 0)
S = case('review2_counter', 'OPEN', cx, sec, (True, False)); assert S['without_task5']['verdict_alone'] == 'LOSS' and S['panel_verdicts'] == dict(full='WIN', without_task5='LOSS') and S['verdict'] == 'OPEN' and S['contrasts']['OURS / TV | mov']['diff'] > 0, S['panel_verdicts']
print('ok no SIM-WIN for the review_2 counterexample; panels', S['panel_verdicts'], 'diff without task 5', S['without_task5']['diff'])
# full LOSS stays LOSS (also when the panel without task 5 is not a LOSS), both WIN gives SIM-WIN
S = case('loss_stays', 'LOSS', lambda c, a, t, j: c == 's0' or (j + t) % 15 >= (4 if a == 'OURS' else 0), sec); assert S['panel_verdicts']['full'] == 'LOSS' and S['verdict'] == V_('LOSS')
S = case('both_win', 'WIN', W2, sec, (True, True)); assert S['panel_verdicts'] == dict(full='WIN', without_task5='WIN') and S['verdict'] == V_('WIN')
# each checkpoint draws from its own Pi times (rel: 24-25 steps, BC: 24 and 26): TV with a 26-step delay, or with BC's file, is refused
def own(d, c, a, t, lo):
    if (c, a, t, lo) == ('mov', 'TV', 4, 10) and SIM: d['rows'][0]['m']['arr'][0][1] += 2
if SIM:
    bad('tv_step_of_bc_file', own, 'delay rule')
    bad('tv_with_bc_file', lambda d, c, a, t, lo: d['args'].update(dd_file='x/tv_pi_ms.json') if (a, c, t, lo) == ('TV', 'mov', 4, 10) and SIM else None, 'delay file')
    bad('tvx_with_rel_file', lambda d, c, a, t, lo: d['args'].update(dd_file='x/tv_pi_ms_rel.json') if (a, c, t, lo) == ('TVX', 'mov', 4, 10) and SIM else None, 'delay file')
# runtime identity (p3): a file without it, a CPU model, a mixed device, a GPU name that differs between arms, a checkpoint that differs within an arm: refused
if SIM:
    bad('rt_missing', lambda d, c, a, t, lo: d.pop('runtime') and None if (a, c, t, lo) == ('PI0', 'mov', 4, 10) else None, 'RUNTIME IDENTITY')
    bad('rt_cpu', lambda d, c, a, t, lo: d['runtime'].update(devices=['cpu'], device='cpu') if (a, c, t, lo) == ('PI0', 'mov', 4, 10) else None, 'RUNTIME IDENTITY')
    bad('rt_mixed', lambda d, c, a, t, lo: d['runtime'].update(devices=['cuda:1', 'cpu']) if a == 'OURS' else None, 'RUNTIME IDENTITY')
    bad('rt_name_differs', lambda d, c, a, t, lo: d['runtime'].update(gpu_name='NVIDIA RTX A5000') if a == 'PI0' else None, 'GPU names differ')
    bad('rt_sha_differs', lambda d, c, a, t, lo: d['runtime'].update(ckpt_sha256='other') if (a, c, t, lo) == ('TV', 'mov', 4, 10) else None, 'checkpoint sha256 differs')
    bad('rt_no_uuid', lambda d, c, a, t, lo: d['runtime'].update(gpu_uuid=None) if a == 'TV0' else None, 'RUNTIME IDENTITY')
print('ALL PASS')
