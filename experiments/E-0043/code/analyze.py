# E-0043 analysis (prereg with "Revision after review_1"). Usage: analyze.py RESULT_DIR OUT_DIR [--units units.json --config config.json] [--tasks 1,6 --dry 1] [--boardlogs DIR] [--cont DIR]
# Stage (config.json): S = every arm simulated on gs09 with board-measured delays, verdict SIM-WIN / SIM-LOSS / OPEN, says nothing about the board; B = OURS and TV on the Pi (checks kept from before Revision 2, tested on synthetic files only).
# RESULT_DIR: <ARM>_<mov|s0>_t<task>_i<init0>.json from rt_eval_e43.py, ARM = OURS TV TV0 TV7 TVX PI0. A missing, double or extra unit in ANY arm stops the analysis: no verdict from an incomplete panel.
# Episode time = start of the 3 s window if solved, else 60 s. T = solved / total time, per minute. Y = solved. Intervals: 95% percentile bootstrap, tasks resampled, then units within each drawn task, the same draws for both arms, 20k, seed 20261218.
# Rule on the moving units (ordered verdict per panel): LOSS if upper(T ratio) < 1 or upper(Y difference) < 0; else WIN if lower(T ratio) > 1 and lower(Y difference) > -10 pp; else OPEN. Applied to the full moving panel and again with task 5 left out. SIM-LOSS if the full panel gives LOSS; SIM-WIN only if BOTH panels give WIN; everything else OPEN (a LOSS only without task 5 is OPEN).
# No sentence attributes the lead to decision time: the report prints T(TV0)/T(TV) and T(OURS)/T(TV0) with their intervals (moving) and nothing more.
# The verdict of record: results/<name>/stage.json + the rule rows (rule_win, rule_loss; unit "rule") in per_unit.jsonl, read by scripts/score.py.
import sys, os, re, json, hashlib, glob, argparse, zlib, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); from first_grasp import first_grasp
CAP, DT, M, LOO = 1200, 0.05, 0.10, 5; DFN = dict(rel='tv_pi_ms_rel.json', bc='tv_pi_ms.json'); ARMS = ('OURS', 'TV', 'TV0', 'TV7', 'TVX', 'PI0'); BOARD = ('OURS', 'TV'); SEED, BOOT = 20261218, 20000
CLAIM_WIN = 'success-margin claim against released TurboVLA only'; CLAIM_NONE = 'no claim (verdict is not a WIN)'

def panel(ratio_ci, diff_ci):
    """The complete ordered verdict on ONE panel: LOSS first, then WIN, else OPEN. ratio_ci, diff_ci: (lower, upper)."""
    if ratio_ci[1] < 1 or diff_ci[1] < 0: return 'LOSS'
    return 'WIN' if ratio_ci[0] > 1 and diff_ci[0] > -M else 'OPEN'

def verdict(ratio_ci, diff_ci, ratio5=None, diff5=None):
    """Full moving panel and the same panel with task 5 left out (ratio5, diff5; None if task 5 is not in the panel), each by panel().
    LOSS if the full panel gives LOSS; WIN only if BOTH panels give WIN; everything else OPEN (also a LOSS on the panel without task 5)."""
    f = panel(ratio_ci, diff_ci)
    if f == 'LOSS': return 'LOSS'
    return 'WIN' if f == 'WIN' and (ratio5 is None or panel(ratio5, diff5) == 'WIN') else 'OPEN'

class Boot:
    """Paired two-level bootstrap on arrays [task][unit]; every contrast of one cell uses the same draws."""
    def __init__(s, nt, nu, n=BOOT, seed=SEED):
        g = np.random.default_rng(seed); s.T = g.integers(0, nt, (n, nt)); s.U = {c: g.integers(0, k, (n, nt, k)) for c, k in nu.items()}
    def tot(s, c, x): return x[s.T[:, :, None], s.U[c]].sum((1, 2))
    @staticmethod
    def ci(x):
        lo, hi = np.where(np.isnan(x), -np.inf, x), np.where(np.isnan(x), np.inf, x); f = lambda z, q: float(np.percentile(z, q, method='lower' if np.isinf(z).any() else 'linear')); return [f(lo, 2.5), f(hi, 97.5)]

def rate(ok, s):
    with np.errstate(all='ignore'): return 60 * ok / s
def div(a, b):
    with np.errstate(all='ignore'): return np.asarray(a, float) / b

def contrast(b, c, X, Y):
    """X, Y: dict(ok, s) of arrays [task][unit]"""
    t = lambda z, k: b.tot(c, z[k]); r = div(rate(t(X, 'ok'), t(X, 's')), rate(t(Y, 'ok'), t(Y, 's'))); d = (t(X, 'ok') - t(Y, 'ok')) / X['ok'].size
    return dict(ratio=float(div(rate(X['ok'].sum(), X['s'].sum()), rate(Y['ok'].sum(), Y['s'].sum()))), ratio_ci=b.ci(r), diff=float((X['ok'] - Y['ok']).mean()), diff_ci=b.ci(d)), r

def load(res, want_units, K, dry):
    q, dec = {}, []; RT = {}; ot = {'rel': 'bc', 'bc': 'rel'}[K['board_checkpoint']]
    for f in sorted(glob.glob(res + '/*.json')):
        m = re.match(r'(OURS|TV|TV0|TV7|TVX|PI0)_(mov|s0)_t(\d+)_i(\d+)\.json$', os.path.basename(f))
        if not m: continue
        a, c, t, lo = m[1], m[2], int(m[3]), int(m[4]); d = json.load(open(f)); g = d['args']; P = d.get('prof_dec') or []
        assert (g['arm'], g['cond'], g['task'], g['init0']) == (a, c, t, lo) and g['stay'] == 3 and g['stage'] == 1 and g['m1'] == 1 and g['v'] == (10 if c == 'mov' else 0), ('settings', f)
        assert g['seed'] == K['seed_base'] + 100 * t + lo, ('seed', f); sim = K['stage'] == 'S'; assert g['policy'] == ('sp' if sim else 'pi') * (a == 'OURS') + 'remote' * (a != 'OURS') and g['pace'] == int(a in BOARD and not sim), ('policy / pace', f); assert not sim or a != 'OURS' or (g['ckpt'] == 't2_ours_para_t.pt' and d['e40_noise'] == '1'), ('head', f)
        want = dict(TV=f"{K['board_checkpoint']}@{'gpu' if sim else 'pi'}", TV0=f"{K['board_checkpoint']}@gpu", TV7=f"{K['board_checkpoint']}@gpu", TVX=f'{ot}@gpu').get(a); assert want is None or g['rck'] == want, ('checkpoint', f)
        if sim: RT[os.path.basename(f)] = runtime_of(d.get('runtime'), a, f)
        for r in d['rows']:
            k = (c, a, t, lo + r['ep']); assert k not in q, ('double unit', k); acc = r['stay']['acc'].get('3'); ok = bool(r['ok']) and acc is not None and acc[0] <= CAP; p = [x for x in P if x['ep'] == r['ep']]; arr = r['m']['arr']; steps = [b_ - a_ for a_, b_ in arr]
            if sim:
                assert len(p) == (len(r['dd']) if r['dd'] is not None else len(arr)) and all(x['where'] == 'gpu' for x in p if a != 'PI0'), (k, 'decision log')
                allow = dict(OURS={2}, PI0={3}, TV0={0}, TV7={7}, TV=K['pi_steps'][K['board_checkpoint']], TVX=K['pi_steps'][ot])[a]; assert set(steps) <= allow, (k, 'delay rule', sorted(set(steps))); assert a not in ('TV', 'TVX') or os.path.basename(g['dd_file']) == DFN[K['board_checkpoint'] if a == 'TV' else ot], (k, 'delay file')
            elif a in ('OURS', 'TV', 'PI0'):  # measured in every decision
                assert g['dd_mix'] == 0 and len(p) == len(r['dd']), (k, 'decision log'); assert all(s == max(1, int(np.ceil(x['dec_ms'] / 50))) for x, s in zip(p, r['dd'])), (k, 'delay rule'); steps = r['dd']
                assert a == 'PI0' or all(x['where'] == 'pi' for x in p), (k, 'not decided on the board')
            elif a == 'TV0': assert set(steps) <= {0}, (k, steps)
            elif a == 'TV7': assert set(steps) <= {7}, (k, steps)
            else: assert set(steps) <= K['pi_steps'][ot], (k, steps)
            for x, s in zip(p, steps): dec.append(dict(x, arm=a, cond=c, task=t, init=lo + r['ep'], steps=s, key=[g['seed'] * 1000003 + r['ep'], None]))
            L = np.array(r['st'], float); ix = {n: i for i, n in enumerate(r['st_cols'])}; off = None
            if ok: z = L[acc[0] - 1]; off = 100 * float(np.hypot(z[ix['bx']] - z[ix['px']], z[ix['by']] - z[ix['py']]))
            fg = first_grasp(r); su = r['m']['suc']; kind = None if ok else 'bowl never lifted' if not su['lifted'] else 'lifted, never released on the plate' if not r['stay']['rel'] else 'released on the plate, did not stay 3 s'
            q[k] = dict(rt=RT.get(os.path.basename(f)), inp=dict(rck=g.get('rck') or None, dd_file=os.path.basename(g['dd_file']) if g.get('dd_file') else None, seed=g['seed']), ok=int(ok), s=(acc[0] if ok else CAP) * DT, win_s=(acc[1] - acc[0] + 1) * DT if ok else 0.0, fg=int(fg['ok']), fg_kind=fg['kind'], off_cm=off, fail=kind, steps=list(map(int, steps)), n_dec=len(steps), rng=r['m']['rng'], bowl0=[round(float(v), 4) for v in L[0][[ix['bx'], ix['by']]]], plate=L[:, ix['cmd_off']], file=os.path.basename(f)[:-5] + f"_e{r['ep']}")
    W = {(c, a, t, i) for a in ARMS for t, u in want_units.items() for c in ('mov', 's0') for i in (u['dry'] if dry else u[c])}; miss, extra = sorted(W - set(q)), sorted(set(q) - W)
    if miss or extra: sys.exit(f'INCOMPLETE PANEL: no verdict. {len(miss)} missing units {miss[:5]}, {len(extra)} unexpected units {extra[:5]}')
    if RT: runtime_check(RT)
    return q, dec

def runtime_of(x, arm, f):
    """The identity the policy runtime itself logged (rtid.py): refuse a file whose device is missing or not one CUDA device, or without GPU name, UUID and checkpoint sha256."""
    why = None if isinstance(x, dict) else 'no runtime record'
    if why is None:
        if not x.get('devices') or len(x['devices']) != 1 or not str(x['devices'][0]).startswith('cuda'): why = f"device of the loaded model is {x.get('devices')}, not one GPU"
        elif not x.get('gpu_name') or not x.get('gpu_uuid') or not x.get('ckpt_sha256'): why = 'GPU name, UUID or checkpoint sha256 missing'
    if why: sys.exit(f'RUNTIME IDENTITY: no verdict. arm {arm}, {os.path.basename(f)}: {why}')
    return {k: x.get(k) for k in ('device', 'gpu_name', 'gpu_uuid', 'gpu_uuid_nvml', 'ckpt_sha256', 'dtype', 'stored_bytes', 'server')}

def runtime_check(RT):
    """One GPU model name over all arms (the registered 'one GPU type'); one checkpoint sha256 per arm."""
    names = sorted({x['gpu_name'] for x in RT.values()})
    if len(names) != 1: sys.exit(f'RUNTIME IDENTITY: no verdict. GPU names differ between files: {names}')
    sh = {}
    for f, x in RT.items(): sh.setdefault(re.match(r'(\w+?)_(mov|s0)_', f)[1], set()).add(x['ckpt_sha256'])
    bad = {a: sorted(v) for a, v in sh.items() if len(v) != 1}
    if bad: sys.exit(f'RUNTIME IDENTITY: no verdict. checkpoint sha256 differs within an arm: {bad}')

def board_match(dec, D):
    """Every board decision of the episodes against the board's own log lines: same input checksum, same chunk checksum, same time."""
    L = {}; n = 0
    for f in sorted(glob.glob(D + '/**/*.jsonl', recursive=True)):
        for l in open(f):
            try: x = json.loads(l)
            except ValueError: continue
            n += 1; L.setdefault((x['policy'].split('_')[0], x['raw_crc'], x['chunk_crc']), []).append(x)
    out = dict(board_lines=n); hot = []
    for a, nm in (('OURS', 'ours'), ('TV', 'tv')):
        e = [x for x in dec if x['arm'] == a]; hit = 0
        for x in e:
            y = L.get((nm, x['raw_crc'], x['chunk_crc']), []); tot = (lambda z: z['total'] - z['enc_prev'] - z['resize_prev']) if a == 'OURS' else (lambda z: z['total']); z = [v for v in y if abs(tot(v) - x['dec_ms']) < 0.1]; hit += bool(z); hot += [v['temp'] for v in z[:1]]
        out[a] = dict(decisions=len(e), found_on_board=hit)
    out['temp_max'] = max(hot) if hot else None; st = [json.load(open(f)) for f in glob.glob(D + '/**/board_state.json', recursive=True)]; out['throttled'] = sorted({s['throttled'] for s in st}); return out

def main():
    p = argparse.ArgumentParser(); p.add_argument('res'); p.add_argument('out'); p.add_argument('--units', default=H + '/../results/units.json'); p.add_argument('--config', default=H + '/../results/config.json'); p.add_argument('--delays', default=H + '/../results', help='folder with tv_pi_ms_rel.json (released) and tv_pi_ms.json (BC)'); p.add_argument('--tasks', default=''); p.add_argument('--dry', type=int, default=0); p.add_argument('--boardlogs', default=''); p.add_argument('--cont', default=''); p.add_argument('--boot', type=int, default=BOOT); A = p.parse_args()
    if os.path.exists(A.res + '/GPU_LOST'): sys.exit('GPU_LOST marker: resume the run first')
    U = json.load(open(A.units)); K = dict(json.load(open(A.config)), seed_base=U['seed_base']); K['pi_steps'] = {k: {max(1, int(np.ceil(x / 50))) for x in json.load(open(f'{A.delays}/{f}'))['ms']} for k, f in DFN.items()}; T = [int(x) for x in A.tasks.split(',')] if A.tasks else U['tasks']; un = {t: U['units'][str(t)] for t in T}; Q, dec = load(A.res, un, K, A.dry); os.makedirs(A.out, exist_ok=True)
    sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest(); IDS = {f: sha(f'{A.delays}/{f}') for f in DFN.values()}; INP = dict(units_json_sha256=sha(A.units), config_json_sha256=sha(A.config), delay_files_sha256=IDS, board_checkpoint=K['board_checkpoint'])
    I = {c: {t: (un[t]['dry'] if A.dry else un[t][c]) for t in T} for c in ('mov', 's0')}; arr = lambda c, a, f, TT=T: np.array([[float(Q[(c, a, t, i)][f]) for i in I[c][t]] for t in TT]); cell = lambda c, a, TT=T: dict(ok=arr(c, a, 'ok', TT), s=arr(c, a, 's', TT), sw=arr(c, a, 's', TT) + 3.0 * arr(c, a, 'ok', TT)); nu = lambda: {c: len(I[c][T[0]]) for c in I}
    B = Boot(len(T), nu(), A.boot); X = {(c, a): cell(c, a) for c in I for a in ARMS}; C = {}; keep = {}
    for nm, a, b in (('OURS / TV', 'OURS', 'TV'), ('OURS / PI0', 'OURS', 'PI0'), ('OURS / TV0', 'OURS', 'TV0'), ('TV0 / TV', 'TV0', 'TV'), ('OURS / TV7', 'OURS', 'TV7'), ('TV7 / TV', 'TV7', 'TV'), ('OURS / TVX', 'OURS', 'TVX'), ('TV / TVX', 'TV', 'TVX')):
        for c in ('mov', 's0'): C[f'{nm} | {c}'], keep[(nm, c)] = contrast(B, c, X[(c, a)], X[(c, b)])
    loo = {}
    for t in T if len(T) > 1 else []:
        TT = [x for x in T if x != t]; b = Boot(len(TT), nu(), A.boot); loo[str(t)] = contrast(b, 'mov', cell('mov', 'OURS', TT), cell('mov', 'TV', TT))[0]
    m = C['OURS / TV | mov']; l5 = loo.get(str(LOO)); V = verdict(m['ratio_ci'], m['diff_ci'], l5 and l5['ratio_ci'], l5 and l5['diff_ci']); V_full = panel(m['ratio_ci'], m['diff_ci']); loo_v = {t: verdict(x['ratio_ci'], x['diff_ci']) for t, x in loo.items()}
    rr = div(keep[('OURS / TV', 'mov')], keep[('OURS / TV', 's0')]); sec = dict(ratio_of_ratios=dict(est=m['ratio'] / C['OURS / TV | s0']['ratio'] if C['OURS / TV | s0']['ratio'] else None, ci=Boot.ci(rr)))
    w = lambda c, a: dict(ok=X[(c, a)]['ok'], s=X[(c, a)]['sw']); sec['window_charged'] = {c: {k: contrast(B, c, w(c, 'OURS'), w(c, 'TV'))[0][k] for k in ('ratio', 'ratio_ci')} for c in ('mov', 's0')}
    ct = {}
    for f in glob.glob(A.cont + '/*.json') if A.cont else []:
        for r in json.load(open(f)): ct[r['file']] = int(r['on'][199] == '1')
    cells = {}
    for (c, a), x in X.items():
        v = [Q[(c, a, t, i)] for t in T for i in I[c][t]]; off = [z['off_cm'] for z in v if z['off_cm'] is not None]; st = [s for z in v for s in z['steps']]; kn = [ct[z['file']] for z in v if z['ok'] and z['file'] in ct]; F = [z['fail'] for z in v if z['fail']]
        cells[f'{a} | {c}'] = dict(n=len(v), ok=int(x['ok'].sum()), robot_s=float(x['s'].sum()), per_min=float(rate(x['ok'].sum(), x['s'].sum())), time_when_solved=float(np.mean(x['s'][x['ok'] > 0])) if x['ok'].any() else None, ok_by_task={str(t): int(o.sum()) for t, o in zip(T, x['ok'])}, per_min_by_task={str(t): round(float(rate(o.sum(), s.sum())), 2) for t, o, s in zip(T, x['ok'], x['s'])},
            first_grasp=int(sum(z['fg'] for z in v)), offset_cm=[round(float(y), 2) for y in (np.median(off), np.percentile(off, 90))] if off else None, failures={k: F.count(k) for k in sorted(set(F))}, decisions=len(st), steps={str(k): round(st.count(k) / len(st), 4) for k in sorted(set(st))} if st else {}, on_plate_10s_later=[sum(kn), len(kn)])
    ms = {}
    for a in ('OURS', 'TV', 'PI0'):
        for c in ('mov', 's0'):
            e = [x for x in dec if (x['arm'], x['cond']) == (a, c)]
            if e: ms[f'{a} | {c}'] = {k: [round(float(y), 1) for y in (*np.percentile(z, [50, 95]), max(z))] for k in ('dec_ms', 'resize', 'npu_now', 'head', 'pre', 'prep', 'net', 'post', 'rtt_ms', 'gap_ms') for z in [[x[k] for x in e if x.get(k) is not None]] if z}
    # pairing: same start and same commanded plate path in every arm of a unit (path compared over the common length)
    pair = dict(units=0, start_differs=0, path_differs=0)
    for c in I:
        for t in T:
            for i in I[c][t]:
                z = [Q[(c, a, t, i)] for a in ARMS]; n = min(len(y['plate']) for y in z); pair['units'] += 1; pair['start_differs'] += any(np.abs(np.subtract(y['bowl0'], z[0]['bowl0'])).max() > 1e-3 or y['rng'] != z[0]['rng'] for y in z); pair['path_differs'] += any(np.abs(y['plate'][:n] - z[0]['plate'][:n]).max() > 1e-4 for y in z)
    sim = K['stage'] == 'S'; RTS = {a: sorted({json.dumps({k: v for k, v in z['rt'].items()}, sort_keys=True) for z in Q.values() if z['file'].startswith(a + '_') and z['rt']}) for a in ARMS} if sim else None; name = f'SIM-{V}' if sim and V != 'OPEN' else V; dev = (lambda a: 'sim') if sim else (lambda a: 'pi5-hailo8l' if a in BOARD else 'gs09-rtx3090')
    xm = C['OURS / TVX | mov']; xr = xm['ratio_ci']; xd = xm['diff_ci']  # the success-margin claim is about released TurboVLA only (the registered comparison); TVX is descriptive and printed separately
    claim = dict(rule='SIM-WIN licenses the success-margin claim against released TurboVLA (TV) only; OURS against TVX is descriptive', ours_over_tvx_ci=xr, ours_over_tvx_ratio=xm['ratio'], ours_minus_tvx_success_pp=100 * xm['diff'], ours_minus_tvx_success_ci_pp=[100 * xd[0], 100 * xd[1]], tvx_interval_reaches_1=bool(xr[0] <= 1), claim_scope=CLAIM_WIN if name.endswith('WIN') else CLAIM_NONE)
    S = dict(stage=K['stage'], verdict=name, rule_win=int(V == 'WIN'), rule_loss=int(V == 'LOSS'), without_task5=l5 and dict(l5, win_condition=loo_v[str(LOO)] == 'WIN', verdict_alone=loo_v[str(LOO)]), all_tasks_win_condition=V_full == 'WIN', panel_verdicts=dict(full=V_full, without_task5=loo_v.get(str(LOO))), ratios_moving={k: dict(ratio=C[k + ' | mov']['ratio'], ci=C[k + ' | mov']['ratio_ci']) for k in ('TV0 / TV', 'OURS / TV0')}, board_checkpoint=K['board_checkpoint'], contrasts=C, leave_one_task_out={t: dict(x, verdict=loo_v[t]) for t, x in loo.items()},
             secondary=sec, claim=claim, inputs=INP, runtime={a: [json.loads(z) for z in v] for a, v in RTS.items()} if sim else None, cells=cells, decision_ms=ms, pairing=pair, board_logs=board_match(dec, A.boardlogs) if A.boardlogs and not sim else None, bootstrap=dict(n=A.boot, seed=SEED), panel={c: {str(t): I[c][t] for t in T} for c in I})
    json.dump(S, open(A.out + '/stage.json', 'w'), indent=1)
    with open(A.out + '/per_unit.jsonl', 'w') as fb:
        wr = lambda **k: fb.write(json.dumps(k) + '\n')
        for mt in ('rule_win', 'rule_loss'):
            for g, v in (('OURS', S[mt]), ('TV', 0)): wr(ran_on=dev('OURS'), runtime=RTS and {x: json.loads(RTS[x][0]) for x in ('OURS', 'TV')}, metric=mt, group=g, unit='rule', value=v)
        for (c, a, t, i), v in sorted(Q.items()):
            for mt, x in (('success_60s', v['ok']), ('episode_s', v['s']), ('first_grasp', v['fg'])): wr(ran_on=dev(a), runtime=v['rt'], inputs=dict(v['inp'], dd_sha256=IDS.get(v['inp']['dd_file'])), metric=mt, group=f'{a}|{c}', unit=f't{t}_i{i}', value=x, by=dict(task=str(t), cond=c))
    p1 = lambda x: f"{x['ratio']:.2f} [{x['ratio_ci'][0]:.2f}, {x['ratio_ci'][1]:.2f}] | {100*x['diff']:+.1f} [{100*x['diff_ci'][0]:+.1f}, {100*x['diff_ci'][1]:+.1f}]"
    L = [f"Verdict: **{name}** (moving, OURS against TV, {'in simulation with board-measured delays' if sim else 'both on the same Pi'}, TurboVLA checkpoint {K['board_checkpoint']}). Panel verdicts (LOSS, then WIN, else OPEN): all tasks {V_full}; without task 5 {S['panel_verdicts']['without_task5']}. SIM-WIN needs both WIN; SIM-LOSS needs LOSS on all tasks. Ratios of completions per minute, moving: T(TV0)/T(TV) = {S['ratios_moving']['TV0 / TV']['ratio']:.2f} [{S['ratios_moving']['TV0 / TV']['ci'][0]:.2f}, {S['ratios_moving']['TV0 / TV']['ci'][1]:.2f}], T(OURS)/T(TV0) = {S['ratios_moving']['OURS / TV0']['ratio']:.2f} [{S['ratios_moving']['OURS / TV0']['ci'][0]:.2f}, {S['ratios_moving']['OURS / TV0']['ci'][1]:.2f}].", '', '| contrast | completions per minute, ratio | success difference, pp |', '|---|---|---|'] + [f"| {n.replace(' | ', ', ')} | {p1(x)} |" for n, x in C.items()]
    L += ['', '| left out (moving) | ratio | success pp | verdict alone |', '|---|---|---|---|'] + [f"| task {t} | {p1(x)} | {loo_v[t]} |" for t, x in loo.items()] + ['', f"Window of 3 s charged to each success: {sec['window_charged']}", f"Ratio moving over ratio at speed 0 (no conclusion drawn): {sec['ratio_of_ratios']}"]
    L += ['', '| cell | solved | per min | s when solved | first grasp | offset cm, median / p90 | still on the plate 10 s later | solved by task | failures | delay steps |', '|' + '---|' * 10] + [f"| {n.replace(' | ', ', ')} | {x['ok']}/{x['n']} | {x['per_min']:.2f} | {x['time_when_solved'] or 0:.1f} | {x['first_grasp']} | {x['offset_cm']} | {x['on_plate_10s_later']} | {list(x['ok_by_task'].values())} | {x['failures']} | {x['steps']} |" for n, x in cells.items()]
    L += ['', 'Runtime identity read from the policy processes (device, GPU, UUID, checkpoint sha256):'] + ([f"- {a}: {[(z['device'], z['gpu_name'], z['gpu_uuid'], z['ckpt_sha256'][:16]) for z in map(json.loads, v)]}" for a, v in RTS.items()] if sim else ['- stage B: not read']) + ['', 'Decision time reported by the policy server, ms (median, p95, max)' + (': GPU servers shared by several clients, NOT the delays used' if sim else ':')] + [f'- {k}: {v}' for k, v in ms.items()] + ['', f'Pairing: {pair}', f"Claim: {claim['claim_scope']}.", f"Descriptive, not part of the claim: OURS / TVX moving ratio {xm['ratio']:.2f} [{xr[0]:.2f}, {xr[1]:.2f}] (interval reaches 1: {claim['tvx_interval_reaches_1']}); OURS - TVX success difference {100*xm['diff']:+.1f} pp [{100*xd[0]:+.1f}, {100*xd[1]:+.1f}].", f"Board logs: {S['board_logs']}"]
    open(A.out + '/stage.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
if __name__ == '__main__': main()
