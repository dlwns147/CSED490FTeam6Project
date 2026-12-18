"""E-0043 probe p7 step 3. Run from experiments/E-0043."""
import sys, json, numpy as np
sys.path.insert(0, 'probes_code/p6'); sys.path.insert(0, 'probes_code/p7'); sys.path.insert(0, 'code')
from p6_lib import load_arm
from p7_lib import *
import analyze as A
OUT = 'results/probes/p7_out'; U = json.load(open('results/units.json')); TASKS = U['tasks']
def rate(n, s): return 60.0 * n / s
def main():
    eps = []
    for u in load_arm('OURS', 'mov'): eps.append(episode(u['row'], u['task'], u['init'] + u['ep']))
    P = []
    for u in load_arm('PI0', 'mov'): P.append(episode(u['row'], u['task'], u['init'] + u['ep']))
    pi_ok = {(e['task'], e['unit']): (e['ok'], e['steps'] * DT) for e in P}
    L = ['## Step 3 (OURS, moving panel; post hoc)']
    for e in eps: e['key'] = (e['task'], e['unit'])
    cws = {e['key']: contact_windows(e) for e in eps}
    pool = []; passwin = []
    for e in eps:
        for c in control_windows(e):
            c['key'] = e['key']; pool.append(c)
            if c['cause'] == 'ok': passwin.append(c)
    for e in eps:
        for c in cws[e['key']]: c['key'] = e['key']
    Lm = steady_limits(passwin); n_hand = sum(len(v) for v in cws.values())
    # rim estimate: offset (cm) at the last on-plate step of table-ended stays
    rim = [feats(e['st'], stay_j(s)[1])[2] for e in eps for s in e['stays'] if s['cause'] == 'table']
    L.append(f"Steady limits (95th percentile over {len(passwin)} 0.5 s windows of {len({(c['key'], c['si']) for c in passwin})} passing stays, fixed before counting): relative speed max <= {Lm['vmax']:.3f} m/s, tilt max <= {Lm['tilt']:.1f} deg, centre offset max <= {Lm['off']:.2f} cm. Plate radius is not logged; offset at the last on-plate step of the {len(rim)} table-ended stays: median {np.median(rim):.1f} cm (p10 {np.percentile(rim,10):.1f}, p90 {np.percentile(rim,90):.1f}); 'distance to rim' = that median minus the offset.")
    rimc = float(np.median(rim))
    st_pass = np.mean([is_steady(c['win'], Lm) for c in passwin])
    L.append(f'Share of passing-stay windows steady by these limits: {100*st_pass:.1f}%.')
    allc = [(e, c) for e in eps for c in cws[e['key']]]
    full = [(e, c) for e, c in allc if c['full']]; short = [(e, c) for e, c in allc if not c['full']]
    L.append(f'Hand-ended stays: {n_hand}; with a full 0.5 s window before the contact {len(full)}; shorter (stay < 0.5 s): {len(short)}.')
    # matching
    M = []; unm = 0; rows = []
    for e, c in full:
        m = match(c, pool); 
        if not m: unm += 1; rows.append(dict(key=list(e['key']), si=c['si'], matched=0, **c['win'])); continue
        cf = lambda f: float(np.mean([p['win'][f] for p in m]))
        rows.append(dict(key=list(e['key']), si=c['si'], matched=len(m), **c['win'], ctrl=dict(vmax=cf('vmax'), vmean=cf('vmean'), tilt=cf('tilt'), off=cf('off'), steady=float(np.mean([is_steady(p['win'], Lm) for p in m])), n=len(m)), steady=bool(is_steady(c['win'], Lm)), phase=c['phase'][0], fail_ep=not e['ok']))
    mt = [r for r in rows if r['matched']]
    L.append(f'Full-window contacts {len(full)}: matched {len(mt)}, no match {unm}. Matching rule: other stay not ended by the hand (ok, or table/air with the window ending >= 0.5 s before the end), same plate phase at the window end (cruise / ramp; for cruise time to next turn within 10 steps), age since the stay start within 10 steps, let-go (stay-start) offset within 1 cm, tilt within 5 deg, relative speed within 0.05 m/s; up to 5 nearest, other episodes or other stays only.')
    L.append(f"Overlap: median matches per matched contact {np.median([r['matched'] for r in mt]):.0f}; control windows in the pool {len(pool)} from {len({(c['key'], c['si']) for c in pool})} stays; contacts by phase: cruise {sum(r['phase'] for r in mt)}, ramp {sum(not r['phase'] for r in mt)}.")
    f = lambda k, rr: float(np.median([r[k] for r in rr])); g = lambda k, rr: float(np.median([r['ctrl'][k] for r in rr]))
    L.append('\n| feature (0.5 s window before the contact) | contact, median | matched controls, median | contact steady share | control steady share |\n|---|---|---|---|---|')
    for k, nm in (('vmax', 'max relative speed m/s'), ('vmean', 'mean relative speed m/s'), ('tilt', 'max tilt deg'), ('off', 'max centre offset cm')):
        L.append(f"| {nm} | {f(k, mt):.3f} | {g(k, mt):.3f} | {100*np.mean([r['steady'] for r in mt]):.1f}% | {100*np.mean([r['ctrl']['steady'] for r in mt]):.1f}% |")
    L.append(f"\nDistance to rim (cm, from the rim estimate {rimc:.1f}): contact windows {rimc - f('off', mt):.1f}, matched controls {rimc - g('off', mt):.1f}.")
    # task bootstrap of steady-share difference
    tk = np.array([r['key'][0] for r in mt]); d = np.array([float(r['steady']) - r['ctrl']['steady'] for r in mt]); g_ = np.random.default_rng(20261218)
    bs = []; 
    for _ in range(2000):
        ts = g_.integers(0, 10, 10); x = np.concatenate([d[tk == t] for t in ts if (tk == t).any()]); bs.append(x.mean())
    L.append(f'Steady share, contact minus matched control: {100*d.mean():+.1f} pp, task bootstrap 95% [{100*np.percentile(bs,2.5):+.1f}, {100*np.percentile(bs,97.5):+.1f}].')
    # by episode outcome of the contact
    for nm, sel in (('contacts in failed episodes', [r for r in mt if r['fail_ep']]), ('contacts in solved episodes', [r for r in mt if not r['fail_ep']])):
        if sel: L.append(f"- {nm} (matched {len(sel)}): steady {100*np.mean([r['steady'] for r in sel]):.1f}% vs controls {100*np.mean([r['ctrl']['steady'] for r in sel]):.1f}%; max rel speed median {f('vmax', sel):.3f} vs {g('vmax', sel):.3f}; tilt {f('tilt', sel):.1f} vs {g('tilt', sel):.1f}; offset {f('off', sel):.2f} vs {g('off', sel):.2f}")
    # per task
    L.append('\nPer task (matched contacts): task: n, steady contact share / control share')
    L.append(', '.join(f"t{t}: {int((tk==t).sum())}, {100*np.mean([r['steady'] for r in mt if r['key'][0]==t]):.0f}%/{100*np.mean([r['ctrl']['steady'] for r in mt if r['key'][0]==t]):.0f}%" for t in TASKS if (tk == t).any()))
    # which feature fails when not steady
    ns = [r for r in mt if not r['steady']]
    L.append(f"Contacts not steady (matched): {len(ns)}; by the limit exceeded: speed {sum(r['vmax']>Lm['vmax'] for r in ns)}, tilt {sum(r['tilt']>Lm['tilt'] for r in ns)}, offset {sum(r['off']>Lm['off'] for r in ns)}.")
    # first touch of each episode
    first = [(e, cws[e['key']][0]) for e in eps if cws[e['key']]]
    L.append(f"\nFirst touch (first hand-ended stay) exists in {len(first)} of 150 episodes; no touch: {150-len(first)} (solved {sum(e['ok'] for e in eps if not cws[e['key']])}).")
    # restricted ceilings
    def ceil_rate(tasks, tight, short_steady, only_failed_first=False):
        okk = np.zeros((len(tasks), 15)); ss = np.zeros((len(tasks), 15)); nc = 0
        for i, t in enumerate(tasks):
            for j, e in enumerate(sorted([e for e in eps if e['task'] == t], key=lambda e: e['unit'])):
                cr, w = credited(e, cws[e['key']], Lm, tight, short_steady)
                if cr: okk[i, j] = 1; ss[i, j] = min(w, e['steps'] if e['ok'] else 10**9) * DT; nc += 1
                else: okk[i, j] = e['ok']; ss[i, j] = e['steps'] * DT
        return dict(ok=okk, s=ss), nc
    PI = lambda tasks: dict(ok=np.array([[pi_ok[(t, e)][0] for e in sorted(u for (tt, u) in pi_ok if tt == t)] for t in tasks], float), s=np.array([[pi_ok[(t, e)][1] for e in sorted(u for (tt, u) in pi_ok if tt == t)] for t in tasks], float))
    L.append('\n### Ceiling crediting only episodes whose first touch came while steady (and solved episodes with no touch); the rest keep their recorded outcome and time\n\n| panel | credit time | stay < 0.5 s | credited episodes | solved | seconds | rate /min | vs pi0.5 recorded ratio [95%] | success diff pp [95%] |\n|---|---|---|---|---|---|---|---|---|')
    R = {}
    for pn, tasks in (('full', TASKS), ('no_task5', [t for t in TASKS if t != 5])):
        b = A.Boot(len(tasks), {'mov': 15}); Pp = PI(tasks)
        for tight, tn in ((False, 'first lifted opening'), (True, 'start of the touched stay')):
            for ss_, sn in ((False, 'not steady'), (True, 'judged by features')):
                X, nc = ceil_rate(tasks, tight, ss_); c, _ = A.contrast(b, 'mov', X, Pp)
                L.append(f"| {pn} | {tn} | {sn} | {nc} | {int(X['ok'].sum())} | {X['s'].sum():.1f} | {rate(X['ok'].sum(), X['s'].sum()):.3f} | {c['ratio']:.2f} [{c['ratio_ci'][0]:.2f}, {c['ratio_ci'][1]:.2f}] | {100*c['diff']:+.1f} [{100*c['diff_ci'][0]:+.1f}, {100*c['diff_ci'][1]:+.1f}] |")
                R[f'{pn}|{tn}|{sn}'] = dict(nc=nc, ok=int(X['ok'].sum()), s=float(X['s'].sum()), rate=rate(X['ok'].sum(), X['s'].sum()), ratio=c['ratio'], ratio_ci=c['ratio_ci'], diff=c['diff'], diff_ci=c['diff_ci'])
    # sensitivity: limits at 90 / 99
    for q in (90, 99):
        Lq = steady_limits(passwin, q); X = None
        okk = 0; 
        cnt = sum(credited(e, cws[e['key']], Lq, False, False)[0] for e in eps)
        L.append(f'- sensitivity, limit percentile {q} (speed {Lq["vmax"]:.3f}, tilt {Lq["tilt"]:.1f}, offset {Lq["off"]:.2f}): credited episodes {cnt}')
    L.append(f"- credited episodes by group at the 95th-percentile limit (full panel): solved with no touch {sum(1 for e in eps if not cws[e['key']] and e['ok'])}, steady first touch and solved {sum(1 for e,c in first if is_steady(c['win'],Lm) and c['full'] and e['ok'])}, steady first touch and failed {sum(1 for e,c in first if is_steady(c['win'],Lm) and c['full'] and not e['ok'])}; not steady / short first touch: {sum(1 for e,c in first if not (is_steady(c['win'],Lm) and c['full']))}")
    json.dump(dict(limits=Lm, rim=rimc, R=R, rows=rows), open(f'{OUT}/p7b.json', 'w'), default=float)
    open(f'{OUT}/p7b.md', 'w').write('\n'.join(L)); print('\n'.join(L))
main()
