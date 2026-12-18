# E-0040 analysis (prereg revision after review_1). Usage: analyze.py RESULT_DIR OUT_DIR [--tasks 0,1,2,6,8 --inits 0-19] [--stored DIR] [--boot 20000]
# RESULT_DIR: M2_<mov|s0>_<BOARD|MIX|SIM>_t<task>_i<init0>.json from rt_eval_e40.py. A missing or double unit stops the analysis (resume the run; nothing is scored as a failure).
# B = success@60 s BOARD - SIM on moving units, paired by unit, mean over units; two-sided 95% bootstrap of units within each task (tasks fixed, 20k, seed 20261201).
# Outcome, first that applies: GAP upper < 0 and lower <= -10 pp | SMALL LOSS upper < 0 and lower > -10 pp | HOLDS interval inside (-10, +10) pp and containing 0 | OPEN.
# First grasp: first_grasp.py (E-0039's label, frozen copy). Throughput = (successes + 0.5) / total episode time, ratio of sums, same resamples.
# Wording gates: first-grasp difference interval inside (-10, +10) pp; BOARD / SIM throughput-ratio interval inside (0.8, 1.25).
# Attribution (secondary): MIX - SIM = features and on-board arithmetic; BOARD - MIX = delay.
# The registered verdict is the outcome this script writes (stage.json, stage.md, verdict line). per_unit.jsonl: every unit row with where it really ran, plus one
#   rule_holds / rule_gap row per group (SIM 0 by definition). scripts/score.py calls one-row metrics invalid (PI 2026-12-18); that is left as it is.
import sys, os, re, json, glob, argparse, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from first_grasp import first_grasp
CAP, DT, M = 1200, 0.05, 0.10; ARMS = {'mov': ('BOARD', 'MIX', 'SIM'), 's0': ('BOARD', 'SIM')}; H = os.path.dirname(os.path.abspath(__file__))

def outcome(lo, hi):
    if hi < 0: return 'GAP' if lo <= -M else 'SMALL LOSS'
    return 'HOLDS' if -M < lo <= 0 <= hi < M else 'OPEN'

def load(res):
    q, dec = {}, []
    for f in sorted(glob.glob(res + '/*.json')):
        m = re.match(r'M2_(mov|s0)_(BOARD|MIX|SIM)_t(\d+)_i(\d+)\.json$', os.path.basename(f))
        if not m: continue
        c, a, t, i0 = m[1], m[2], int(m[3]), int(m[4]); d = json.load(open(f)); g = d['args']; P = d.get('prof_dec') or []
        assert g['init0'] == i0 and g['task'] == t and g['m2_belt'] == 'step' and g['v'] == (10 if c == 'mov' else 0), f
        assert (g['policy'] == 'pi') == (a != 'SIM') and (g['dd_mix'] == 0) == (a == 'BOARD'), f
        assert d['e40_noise'] == '1' and (a == 'SIM' or g['resize_ms'] > 0), f
        for r in d['rows']:
            k = (c, a, t, i0 + r['ep']); assert k not in q, ('double unit', k); ok = bool(r['ok']) and r['t_ok'] <= CAP; e = r['m']['ev']
            p = [x for x in P if x['ep'] == r['ep']]; assert a == 'SIM' or len(p) == len(r['dd']), (k, 'decision log')
            for x, s in zip(p, r['dd']): dec.append(dict(cond=c, arm=a, task=t, steps=s, e31_ms=x['npu_now'] + x['head'], **{z: x[z] for z in ('dec_ms', 'npu_now', 'npu_prev', 'head', 'rtt_ms', 'enc_ms', 'gap_ms')}, pre=x['srv'][0], post=x['srv'][2] - x['srv'][0] - x['npu_now'] - x['npu_prev'] - x['head'], wait=x['srv'][3]))
            fg = first_grasp(r); q[k] = dict(ok=int(ok), t_ok=r['t_ok'], s=(r['t_ok'] if ok else min(r['t'], CAP)) * DT, fg=int(fg['ok']), fg_kind=fg['kind'], dd=r['dd'], lift=r['t_lift'], launch=int(e.get('n_launch', 0) > 0), stuck=int((e.get('stuck') or {}).get('n', 0) > 0))
    return q, dec

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('res'); ap.add_argument('out'); ap.add_argument('--tasks', default='0,1,2,6,8'); ap.add_argument('--inits', default='0-19'); ap.add_argument('--boot', type=int, default=20000); ap.add_argument('--seed', type=int, default=20261201)
    ap.add_argument('--stored', default=H + '/../../E-0038/results/raw'); A = ap.parse_args(); os.makedirs(A.out, exist_ok=True)
    if os.path.exists(A.res + '/GPU_LOST'): sys.exit('GPU_LOST marker: resume the run first')
    R = json.load(open(H + '/../../E-0038/results/m2_ranges.json'))['tasks']; a, b = map(int, A.inits.split('-')); T = [int(x) for x in A.tasks.split(',')]
    U = {t: [p['init'] for p in R[str(t)]['per_init'] if a <= p['init'] <= b and p['hi'] - p['lo'] >= 0.05] for t in T}; units = [(t, i) for t in T for i in U[t]]
    q, dec = load(A.res); want = {(c, z, t, i) for c in ARMS for z in ARMS[c] for t, i in units}; miss = sorted(want - set(q)); extra = sorted(set(q) - want)
    if miss or extra: sys.exit(f'{len(miss)} missing units {miss[:5]}, {len(extra)} unexpected units {extra[:5]}')
    rng = np.random.default_rng(A.seed); ix = np.concatenate([np.array([n0 + rng.integers(0, len(U[t]), (A.boot, len(U[t])))]).reshape(A.boot, -1) for t, n0 in zip(T, np.cumsum([0] + [len(U[t]) for t in T]))], 1)
    V = lambda c, z, f: np.array([q[(c, z, t, i)][f] for t, i in units], float); tk = np.array([t for t, _ in units]); ci = lambda x: [float(v) for v in np.percentile(x, [2.5, 97.5])]
    def diff(c, x, y, f):
        d = V(c, x, f) - V(c, y, f); pt = {str(t): float(d[tk == t].mean()) for t in T}
        return dict(est=float(d.mean()), ci95=ci(d[ix].mean(1)), per_task=pt, equal_task=float(np.mean(list(pt.values()))), only_first=[list(u) for u, v in zip(units, d) if v > 0], only_second=[list(u) for u, v in zip(units, d) if v < 0])
    def ratio(c, x, y):
        th = lambda z, k: (V(c, z, 'ok')[k].sum(-1) + .5) / V(c, z, 's')[k].sum(-1); al = np.arange(len(units)); return dict(est=float(th(x, al) / th(y, al)), ci95=ci(th(x, ix) / th(y, ix)))
    C = {n: dict(success=diff(c, x, y, 'ok'), first_grasp=diff(c, x, y, 'fg'), throughput_ratio=ratio(c, x, y)) for n, c, x, y in (('B: BOARD - SIM, moving', 'mov', 'BOARD', 'SIM'), ('features: MIX - SIM, moving', 'mov', 'MIX', 'SIM'), ('delay: BOARD - MIX, moving', 'mov', 'BOARD', 'MIX'), ('BOARD - SIM, speed 0', 's0', 'BOARD', 'SIM'))}
    m = C['B: BOARD - SIM, moving']; o = outcome(*m['success']['ci95']); fl, th = m['first_grasp']['ci95'], m['throughput_ratio']['ci95']; fg_ok = -M < fl[0] and fl[1] < M; th_ok = .8 < th[0] and th[1] < 1.25
    cells = {f'{c}|{z}': dict(n=len(units), success=int(V(c, z, 'ok').sum()), first_grasp=int(V(c, z, 'fg').sum()), robot_s=float(V(c, z, 's').sum()), launch=int(V(c, z, 'launch').sum()), stuck=int(V(c, z, 'stuck').sum()),
             success_by_task={str(t): int(V(c, z, 'ok')[tk == t].sum()) for t in T}, first_grasp_by_task={str(t): int(V(c, z, 'fg')[tk == t].sum()) for t in T}) for c in ARMS for z in ARMS[c]}
    st = lambda ms: np.maximum(1, np.ceil(np.asarray(ms, float) / 50)).astype(int); sh = lambda x: {str(k): round(float(np.mean(np.asarray(x) == k)), 4) for k in sorted(set(int(v) for v in x))}
    lat = {}
    for c in ARMS:
        for z in ARMS[c]:
            dd = [s for (c_, z_, *_), v in q.items() if (c_, z_) == (c, z) for s in v['dd']]; e = [x for x in dec if (x['cond'], x['arm']) == (c, z)]; L = lat[f'{c}|{z}'] = dict(decisions=len(dd), steps_used=sh(dd))
            if e:
                L.update(ms={f: [round(float(v), 2) for v in (*np.percentile(y, [50, 95]), np.max(y))] for f in ('dec_ms', 'e31_ms', 'npu_now', 'head', 'npu_prev', 'pre', 'post', 'wait', 'rtt_ms', 'gap_ms') for y in [[x[f] for x in e if x[f] is not None]] if y}, steps_decision=sh(st([x['dec_ms'] for x in e])), steps_npu_head_only=sh(st([x['e31_ms'] for x in e])), steps_full_round_trip=sh(st([x['rtt_ms'] for x in e])))
    sv = {}; dr = None
    for f in glob.glob(A.stored + '/M2_*_OURS_t*_i*.json'):
        g = re.match(r'M2_(mov|s0)_OURS_t(\d+)_i(\d+)\.json', os.path.basename(f)); d = json.load(open(f))
        for r in d['rows']: sv[(g[1], int(g[2]), int(g[3]) + r['ep'])] = int(bool(r['ok']))
    if all((c, t, i) in sv for c in ARMS for t, i in units): dr = {c: dict(stored=sum(sv[(c, t, i)] for t, i in units), sim=int(V(c, 'SIM', 'ok').sum()), discordant=sum(sv[(c, t, i)] != q[(c, 'SIM', t, i)]['ok'] for t, i in units)) for c in ARMS}
    S = dict(outcome=o, rule_holds=int(o == 'HOLDS'), rule_gap=int(o == 'GAP'), first_grasp_agrees=bool(fg_ok), throughput_agrees=bool(th_ok), units=len(units), contrasts=C, cells=cells, latency=lat, drift_vs_E0038=dr,
             board_only_failures=[dict(unit=[t, i], first_grasp=q[('mov', 'BOARD', t, i)]['fg_kind'], lifted=q[('mov', 'BOARD', t, i)]['lift'] is not None, mix_ok=q[('mov', 'MIX', t, i)]['ok'], launch=q[('mov', 'BOARD', t, i)]['launch']) for t, i in m['success']['only_second']])
    json.dump(S, open(A.out + '/stage.json', 'w'), indent=1)
    with open(A.out + '/per_unit.jsonl', 'w') as fb:
        for mt in ('rule_holds', 'rule_gap'):
            for g, v in (('BOARD', S[mt]), ('SIM', 0)): fb.write(json.dumps(dict(ran_on='pi5-hailo8l' if g == 'BOARD' else 'sim', metric=mt, group=g, unit='rule', value=v)) + '\n')
        for (c, z, t, i), v in sorted(q.items()):
            for mt, x in (('success_60s', v['ok']), ('first_grasp', v['fg']), ('episode_s', v['s'])): fb.write(json.dumps(dict(ran_on='sim' if z == 'SIM' else 'pi5-hailo8l', metric=mt, group=f'{z}|{c}', unit=f't{t}_i{i}', value=x, by=dict(task=str(t), cond=c))) + '\n')
    p = lambda d: f"{100*d['est']:+.1f} [{100*d['ci95'][0]:+.1f}, {100*d['ci95'][1]:+.1f}]"; r = lambda d: f"{d['est']:.3f} [{d['ci95'][0]:.3f}, {d['ci95'][1]:.3f}]"
    L = [f'Outcome: **{o}** (B = {p(m["success"])} pp, {len(units)} units). First grasp agrees: {fg_ok}; throughput agrees: {th_ok}.', '', '| contrast | success pp | first grasp pp | throughput ratio | success per task pp | units won / lost |', '|---|---|---|---|---|---|']
    L += [f"| {n} | {p(x['success'])} | {p(x['first_grasp'])} | {r(x['throughput_ratio'])} | {' '.join(f't{t} {100*v:+.0f}' for t, v in x['success']['per_task'].items())} | {len(x['success']['only_first'])} / {len(x['success']['only_second'])} |" for n, x in C.items()]
    L += ['', '| cell | success | first grasp | robot s | launch / stuck episodes | success by task | first grasp by task |', '|---|---|---|---|---|---|---|'] + [f"| {n} | {x['success']}/{x['n']} | {x['first_grasp']}/{x['n']} | {x['robot_s']:.0f} | {x['launch']} / {x['stuck']} | {x['success_by_task']} | {x['first_grasp_by_task']} |" for n, x in cells.items()]
    L += ['', 'Delay. ms as median / p95 / max; dec_ms = decision time of the registered formula, e31_ms = NPU-now + head.', '| cell | decisions | steps used | dec_ms | e31_ms | NPU now | head | pre + post | round trip | steps by formula | by NPU+head | by full round trip |', '|' + '---|' * 12]
    z3 = lambda x, f: ' / '.join(f'{v:.1f}' for v in x['ms'][f])
    L += [f"| {n} | {x['decisions']} | {x['steps_used']} | " + (f"{z3(x,'dec_ms')} | {z3(x,'e31_ms')} | {z3(x,'npu_now')} | {z3(x,'head')} | {x['ms']['pre'][0] + x['ms']['post'][0]:.1f} | {z3(x,'rtt_ms')} | {x['steps_decision']} | {x['steps_npu_head_only']} | {x['steps_full_round_trip']} |" if 'ms' in x else '- | ' * 8 + '- |') for n, x in lat.items()]
    L += ['', f'Failures on the board only (moving): {S["board_only_failures"]}', f'Drift, stored E-0038 rows against SIM (other noise stream): {dr}']
    open(A.out + '/stage.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
if __name__ == '__main__': main()
