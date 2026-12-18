"""E-0043 probe p7 steps 1-2: counts that reconcile, and the after-release ceiling. Read-only on results/raw. Run from experiments/E-0043."""
import sys, json, numpy as np
sys.path.insert(0, 'probes_code/p6'); sys.path.insert(0, 'code')
from p6_lib import load_arm, CI
import analyze as A
OUT = 'results/probes/p7_out'; CAP = 1200; DT = 0.05
U = json.load(open('results/units.json')); TASKS = U['tasks']

def episode(u):
    row = u['row']; st = np.array(row['st'], float); N = len(st)
    rels = list(row['m']['ev']['rel']) if 'ev' in row['m'] else []
    acc = row['stay']['acc'].get('3'); ok = bool(row['ok']) and acc is not None and acc[0] <= CAP
    stays = [dict(ws=a, k_end=b, cause=c) for a, b, c in row['stay']['breaks']] + ([dict(ws=acc[0], k_end=acc[1], cause='ok')] if acc else [])
    stays.sort(key=lambda x: x['ws'])
    c_bg = st[:, CI['c_bg']]; letgo = []
    for r in rels:
        w = np.where(c_bg[min(r, N - 1):] == 0)[0]; letgo.append(None if len(w) == 0 else int(min(r, N - 1) + w[0]))
    # each stay -> the latest release command r with r <= ws-1 (ws = k = j+1)
    for s in stays:
        prev = [i for i, r in enumerate(rels) if r <= s['ws'] - 1]; s['rel_i'] = prev[-1] if prev else None
    opened = (st[:, CI['grip']] <= 0) & (st[:, CI['opening']] > 0.02)
    wsB = None
    if rels:
        w = np.where(opened[min(rels[0], N - 1):])[0]
        if len(w): wsB = int(min(rels[0], N - 1) + w[0] + 1)
    ws1 = stays[0]['ws'] if stays else None
    t = acc[0] if ok else CAP
    return dict(arm=u['arm'], kind=u['kind'], task=u['task'], init=u['init'] + 0, ep=u['ep'], unit=u['init'] + u['ep'], ok=int(ok), steps=int(t), n_rel=len(rels), r1=rels[0] if rels else None,
                n_letgo=sum(x is not None for x in letgo), stays=stays, ws_first_stay=ws1, wsB=wsB, ws_ok=acc[0] if ok else None, N=N)

def rate(n, s): return 60.0 * n / s

def main():
    eps = {}
    for arm in ('OURS', 'PI0', 'TV'):
        for kind in ('mov', 's0'):
            eps[(arm, kind)] = [episode(u) for u in load_arm(arm, kind)]
    with open(f'{OUT}/episodes.jsonl', 'w') as f:
        for k, v in eps.items():
            for e in v: f.write(json.dumps(dict(e, arm=k[0], kind=k[1])) + '\n')
    R = {}; L = []
    # ---- step 1
    L.append('## Step 1 counts (moving panel, 150 episodes per arm; speed 0 in the second block)')
    for kind in ('mov', 's0'):
        L.append(f'\n### {kind}\n\n| arm | episodes | solved | release cmds | let-gos | stays | stays ended by hand | table | air | passes (cause ok) | episodes with a release | with >=1 stay | stays per release (max) | 2nd+ stays of one release | passes that are a 2nd+ stay of their release |\n|' + '---|' * 15)
        for arm in ('OURS', 'PI0', 'TV'):
            v = eps[(arm, kind)]; S = [s for e in v for s in e['stays']]
            c = {x: sum(s['cause'] == x for s in S) for x in ('hand', 'table', 'air', 'ok')}
            nrel = sum(e['n_rel'] for e in v); nlg = sum(e['n_letgo'] for e in v)
            # stays per release
            per = {}
            for e in v:
                for s in e['stays']: per[(e['task'], e['unit'], s['rel_i'])] = per.get((e['task'], e['unit'], s['rel_i']), 0) + 1
            second = sum(max(0, n - 1) for n in per.values()); mx = max(per.values())
            sec_pass = 0
            for e in v:
                firsts = {}
                for s in e['stays']:
                    if s['rel_i'] in firsts and s['cause'] == 'ok': sec_pass += 1
                    firsts.setdefault(s['rel_i'], s)
            L.append(f"| {arm} | {len(v)} | {sum(e['ok'] for e in v)} | {nrel} | {nlg} | {len(S)} | {c['hand']} | {c['table']} | {c['air']} | {c['ok']} | {sum(e['n_rel']>0 for e in v)} | {sum(len(e['stays'])>0 for e in v)} | {len(S)/max(nrel,1):.2f} ({mx}) | {second} | {sec_pass} |")
            R[f'{arm}_{kind}'] = dict(n=len(v), solved=sum(e['ok'] for e in v), rel=nrel, letgo=nlg, stays=len(S), **c, ep_with_rel=sum(e['n_rel'] > 0 for e in v), second=second, sec_pass=sec_pass, per_ep=dict(rel=nrel/len(v), stays=len(S)/len(v), hand=c['hand']/len(v), table=c['table']/len(v), ok=c['ok']/len(v)))
    # ---- registered rates
    L.append('\n## Registered rates reproduced (moving; per minute = 60 x solved / sum of episode seconds, failures 60 s)')
    for arm in ('OURS', 'PI0', 'TV'):
        for kind in ('mov', 's0'):
            v = eps[(arm, kind)]; n = sum(e['ok'] for e in v); s = sum(e['steps'] for e in v) * DT
            L.append(f'- {arm} {kind}: solved {n}, seconds {s:.4f}, rate {rate(n, s):.10f}'); R[f'rate_{arm}_{kind}'] = dict(n=n, s=s, rate=rate(n, s))
    # ---- step 2
    def arr(v, f, tasks):
        return np.array([[f(e) for e in sorted([e for e in v if e['task'] == t], key=lambda e: e['unit'])] for t in tasks], float)
    def cells(arm, mode, tasks):
        v = eps[(arm, 'mov')]
        def ok_s(e):
            if mode == 'rec': return e['ok'], e['steps'] * DT
            if mode == 'B' or mode == 'A':   # ceiling: every episode with an eligible release succeeds at the earliest allowed start
                w = e['wsB'] if mode == 'B' else e['ws_first_stay']
                if e['n_rel'] > 0 and w is not None:
                    return 1, min(w, e['steps'] if e['ok'] else 10**9) * DT
                return e['ok'], e['steps'] * DT
            if mode == 'Bs':   # no new successes: only already-solved episodes move earlier
                if e['ok'] and e['wsB'] is not None: return 1, min(e['wsB'], e['steps']) * DT
                return e['ok'], e['steps'] * DT
            if mode == 'R1':   # retries free, time = release command itself
                if e['n_rel'] > 0: return 1, min(e['r1'], e['steps'] if e['ok'] else 10**9) * DT
                return e['ok'], e['steps'] * DT
        return dict(ok=arr(v, lambda e: ok_s(e)[0], tasks), s=arr(v, lambda e: ok_s(e)[1], tasks))
    L.append('\n## Step 2 ceilings (moving)')
    L.append('Check: wsB <= first stay start in every episode with both: ' + str(all((e['wsB'] <= e['ws_first_stay']) for e in eps[('OURS','mov')] + eps[('PI0','mov')] if e['wsB'] and e['ws_first_stay'])))
    L.append('Check: wsB <= recorded success start in every solved episode: ' + str(all((e['wsB'] <= e['ws_ok']) for a in ('OURS','PI0') for e in eps[(a,'mov')] if e['ok'] and e['wsB'])))
    L.append('solved episodes without a recorded release (ours, pi0): ' + str([(a, sum(e['ok'] and e['n_rel'] == 0 for e in eps[(a,'mov')])) for a in ('OURS','PI0')]))
    L.append('episodes with a release but no opening (wsB None): ' + str([(a, sum(e['n_rel']>0 and e['wsB'] is None for e in eps[(a,'mov')])) for a in ('OURS','PI0')]))
    NU = {'mov': 15}
    for pname, tasks in (('full', TASKS), ('no_task5', [t for t in TASKS if t != 5])):
        b = A.Boot(len(tasks), NU)
        P = cells('PI0', 'rec', tasks); L.append(f'\n### panel {pname} ({len(tasks)} tasks)\n\n| arm / credit | solved | seconds | rate /min | vs pi0.5 recorded (rate {rate(P["ok"].sum(), P["s"].sum()):.4f}) ratio [95%] | success diff pp [95%] |\n|---|---|---|---|---|---|')
        R[pname] = {}
        for arm in ('OURS', 'PI0'):
            for mode, nm in (('rec', 'recorded'), ('B', 'ceiling: every episode with a release succeeds at the first lifted opening'), ('A', 'ceiling, stricter: at the first stay start'), ('Bs', 'only solved episodes move earlier'), ('R1', 'time before first release alone (success at the release command)')):
                X = cells(arm, mode, tasks); c, _ = A.contrast(b, 'mov', X, P)
                L.append(f"| {arm} {nm} | {int(X['ok'].sum())} | {X['s'].sum():.1f} | {rate(X['ok'].sum(), X['s'].sum()):.3f} | {c['ratio']:.2f} [{c['ratio_ci'][0]:.2f}, {c['ratio_ci'][1]:.2f}] | {100*c['diff']:+.1f} [{100*c['diff_ci'][0]:+.1f}, {100*c['diff_ci'][1]:+.1f}] |")
                R[pname][f'{arm}_{mode}'] = dict(ok=int(X['ok'].sum()), s=float(X['s'].sum()), rate=rate(X['ok'].sum(), X['s'].sum()), ratio=c['ratio'], ratio_ci=c['ratio_ci'], diff=c['diff'], diff_ci=c['diff_ci'])
        XO = cells('OURS', 'B', tasks); XP = cells('PI0', 'B', tasks); c, _ = A.contrast(b, 'mov', XO, XP)
        L.append(f"\nOURS ceiling / PI0 ceiling: {c['ratio']:.2f} [{c['ratio_ci'][0]:.2f}, {c['ratio_ci'][1]:.2f}]"); R[pname]['ours_ceiling_over_pi0_ceiling'] = c
        # per-task ceiling for ours
        pt = []
        for i, t in enumerate(tasks):
            Xo = cells('OURS', 'B', tasks)
            pt.append(f"t{t}: {rate(Xo['ok'][i].sum(), Xo['s'][i].sum()):.2f}")
        L.append('OURS ceiling per task: ' + ', '.join(pt)); Pp = cells('PI0', 'rec', tasks); L.append('PI0 recorded per task: ' + ', '.join(f"t{t}: {rate(Pp['ok'][i].sum(), Pp['s'][i].sum()):.2f}" for i, t in enumerate(tasks)))
        Xr = cells('OURS', 'rec', tasks); L.append('OURS recorded per task: ' + ', '.join(f"t{t}: {rate(Xr['ok'][i].sum(), Xr['s'][i].sum()):.2f}" for i, t in enumerate(tasks)))
    # time split
    L.append('\n## Time split (moving, seconds; registered episode time)\n\n| arm | total s | before first release | first release -> success (solved) | after first release, timed out (failed with release) | no release (60 s) | solved without a recorded release |\n|---|---|---|---|---|---|---|')
    for arm in ('OURS', 'PI0'):
        v = eps[(arm, 'mov')]
        pre = sum(e['r1'] * DT for e in v if e['n_rel']); mid = sum((e['steps'] - e['r1']) * DT for e in v if e['n_rel'] and e['ok']); to = sum((e['steps'] - e['r1']) * DT for e in v if e['n_rel'] and not e['ok'])
        nor = sum(e['steps'] * DT for e in v if not e['n_rel'] and not e['ok']); sw = sum(e['steps'] * DT for e in v if not e['n_rel'] and e['ok'])
        L.append(f"| {arm} | {sum(e['steps'] for e in v)*DT:.1f} | {pre:.1f} | {mid:.1f} | {to:.1f} | {nor:.1f} | {sw:.1f} |"); R[f'split_{arm}'] = dict(pre=pre, mid=mid, timeout=to, norel=nor, solved_norel=sw)
    open(f'{OUT}/p7a.md', 'w').write('\n'.join(L)); json.dump(R, open(f'{OUT}/p7a.json', 'w'), indent=1, default=float); print('\n'.join(L))
main()
