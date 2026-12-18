# E-0038 gates g1-g5 (prereg revisions after review_2 and its re-check; thresholds fixed there) + sanity (a), (b) for M2. Usage: gates.py GATE_DIR OUT.json
# g1  0 moving episodes with a launch (> 1 m/s, not grasped) before the first gripper-bowl contact, per family and arm.
# g2  moving episodes with any launch or stuck event <= 10%, per family and arm (runner log).
# g3  M2: belt-driven steps during two-finger contact = 0 (trace: belt mode != 0 with both fingers touching), per arm.
# g4  M2 hold tests: >= 15 settled holds pooled over OURS and TV, >= 90% of them < 1 cm change of the bowl in the hand frame over 24 steps (1.2 s).
# g5  M2: <= 10% of failed closures with a launch, the start of a stuck event, or a belt position write while the gripper touches the bowl, per arm.
#     Closure = first step with both fingers touching and the gripper commanded closed (a new one needs both fingers off the bowl after the 24-step
#     window of the last). Failed = no settled grasp (both fingers for 5 steps in a row, finger opening within 1 mm, commanded closed) within 24 steps.
#     The window for the signs is the same 24 steps. (These definitions were fixed before any gate output was read.)
import sys, json, glob, re, os, numpy as np
D = sys.argv[1]; X = {}; res = {}
for f in sorted(glob.glob(D + '/*.json')):
    m = re.match(r'(main|hold|plain)_(M\d)_(mov|s0|static)_(OURS|TV)_t(\d+)_i(\d+)\.json$', os.path.basename(f))
    if m:
        d = json.load(open(f))
        for r in d['rows']: r['task'] = int(m[5]); r['init'] = d['args']['init0'] + r['ep']; X.setdefault(m.groups()[:4], []).append(r)
def settled(g, op, cl, i): return i >= 4 and g[i-4:i+1].all() and cl[i-4:i+1].all() and np.ptp(op[i-4:i+1]) < 0.001
def closures(r):
    tr = np.array(r['mtr'], float); lf, rf = tr[:, 31] > 0, tr[:, 32] > 0; g = lf & rf; cl = tr[:, 27] > 0; op = tr[:, 39]; n = len(tr)
    st = (lf != rf) & ~cl & (tr[:, 42] == 0); sb = []; k = 0
    while k < n:
        if st[k]:
            e = k
            while e < n and st[e]: e += 1
            if e - k >= 20: sb.append(k)
            k = e
        else: k += 1
    out = []; i = 0
    while i < n:
        if g[i] and cl[i]:
            w = range(i, min(i + 25, n)); ok = any(settled(g[i:], op[i:], cl[i:], j - i) for j in w)
            sg = dict(launch=any(tr[j, 41] > 1 and not g[j] for j in w), stuck=any(i <= b <= i + 24 for b in sb), write=any(tr[j, 40] == 1 and tr[j, 30] > 0 for j in w)); out.append((ok, sg)); i += 25
            while i < n and (lf[i] or rf[i]): i += 1
        else: i += 1
    return out
G = {}
for fam in ('M1', 'M2'):
    for arm in ('OURS', 'TV'):
        for c in ('mov', 's0'):
            R = X.get(('main', fam, c, arm), []); E = [r['m']['ev'] for r in R]; n = len(R)
            if not n: continue
            la = [e['n_launch'] > 0 for e in E]; stk = [e['stuck']['n'] > 0 for e in E]; o = dict(n=n, success=sum(bool(r['ok']) for r in R), launch_before_contact=sum(bool(e['launch_pre']) for e in E), launch_any=sum(la), stuck=sum(stk), launch_or_stuck=sum(x or y for x, y in zip(la, stk)),
                     max_speed_before_contact=max(e['vmax_pre'] for e in E), flagged=[dict(task=r['task'], init=r['init'], ok=bool(r['ok']), t_ok=r['t_ok'], n_launch=e['n_launch'], pre=e['launch_pre'], t_launch=e['t_launch'], v=e.get('launch_v'), z_above_start=e.get('launch_z'), stuck=e['stuck']) for r, e in zip(R, E) if e['n_launch'] or e['stuck']['n']],
                     per_task={t: [sum(bool(r['ok']) for r in R if r['task'] == t), sum(r['task'] == t for r in R)] for t in sorted({r['task'] for r in R})})
            o['g1'] = o['launch_before_contact'] == 0; o['g2'] = o['launch_or_stuck'] <= 0.1 * n
            if fam == 'M2':
                T = [np.array(r['mtr'], float) for r in R]; o['belt_steps_two_finger'] = int(sum(((x[:, 40] != 0) & (x[:, 31] > 0) & (x[:, 32] > 0)).sum() for x in T)); o['two_finger_steps'] = int(sum(((x[:, 31] > 0) & (x[:, 32] > 0)).sum() for x in T)); o['g3'] = o['belt_steps_two_finger'] == 0
                K = [k for r in R for k in closures(r)]; F = [s for ok, s in K if not ok]; b = sum(any(s.values()) for s in F)
                o.update(closures=len(K), failed_closures=len(F), failed_with_sign=b, signs={k: sum(s[k] for s in F) for k in ('launch', 'stuck', 'write')}); o['g5'] = None if not F else b <= 0.1 * len(F)
                o['undone_writes'] = sum(e['n_undo'] for e in E); o['range_rescans_after_drop'] = sum(x[0] for e in E for x in e['rescans'])
                mv = lambda mode: [float(np.hypot(*(x[i+1, 1:3] - x[i, 1:3])) / 0.05) for x in T for i in range(len(x) - 1) if x[i, 40] == mode]
                m1, m2 = mv(1), mv(2); o['driven_steps'] = dict(position=len(m1), velocity_only=len(m2)); o['driven_share_of_steps'] = (len(m1) + len(m2)) / sum(len(x) for x in T)
                if m1: o['speed_cms'] = dict(position_median=100 * float(np.median(m1)), position_moving=float(np.mean(np.array(m1) > .005)), velocity_only_median=100 * float(np.median(m2)) if m2 else None, velocity_only_moving=float(np.mean(np.array(m2) > .005)) if m2 else None)
                z = np.array(m2); o['touched_driven_speed_cms'] = dict(steps=len(z), mean=100 * float(z.mean()), median=100 * float(np.median(z)), share_over_8=float((z >= .08).mean())) if len(z) else None  # belt on, gripper touching, no two-finger grasp
                pc = [(x, next((i for i in range(len(x)) if x[i, 30]), len(x) - 1)) for x in T]; o['moving_share_before_contact'] = {t: round(float(np.mean([np.hypot(*(x[i+1, 1:3] - x[i, 1:3])) / 0.05 > .005 for (x, e), r in zip(pc, R) if r['task'] == t for i in range(e)] or [0])), 3) for t in o['per_task']}
                # (a): driven steps after the first contact / release that move
                aa = lambda key: [np.hypot(*(x[i+1, 1:3] - x[i, 1:3])) / 0.05 > .005 for x, e in zip(T, E) if key(e) is not None for i in range(len(x) - 1) if i >= key(e) and x[i, 40] != 0]
                for nm, key in (('after_contact', lambda e: e['c_gt']), ('after_release', lambda e: e['rel'][0] if e['rel'] else None)): z = aa(key); o['a_' + nm] = [int(sum(z)), len(z)]
            G[f'{fam}_{arm}_{c}'] = o
H = {}
for arm in ('OURS', 'TV'):
    for c in ('mov', 's0'):
        R = X.get(('hold', 'M2', c, arm), []); h = []; cat = dict(settled=0, failed=0, never_closed=0)
        for r in R:
            z = r['m']['hold']
            if z['t0'] is not None: cat['settled'] += 1
            else: cat['failed' if any(x[31] and x[32] and x[27] > 0 for x in r['mtr']) else 'never_closed'] += 1
            if z['t0'] is not None and len(z['off']) >= 25: o = np.array([x[:3] for x in z['off']]); h.append([r['task'], r['init'], round(100 * float(np.linalg.norm(o - o[0], axis=1).max()), 2)])
        E = [r['m']['ev'] for r in R]; v = np.array([x[2] for x in h]); H[f'{arm}_{c}'] = dict(n=len(R), **cat, complete_holds=len(h), under_1cm=int((v < 1).sum()), median_cm=float(np.median(v)) if len(v) else None, max_cm=float(v.max()) if len(v) else None, launch_or_stuck_eps=sum(e['n_launch'] > 0 or e['stuck']['n'] > 0 for e in E), over=[x for x in h if x[2] >= 1])
for c in ('mov', 's0'):
    n = sum(H[f'{a}_{c}']['complete_holds'] for a in ('OURS', 'TV')); u = sum(H[f'{a}_{c}']['under_1cm'] for a in ('OURS', 'TV')); H['pooled_' + c] = dict(holds=n, under_1cm=u, share=u / n if n else None)
H['g4'] = H['pooled_mov']['holds'] >= 15 and H['pooled_mov']['share'] >= 0.9
S = {(r['task'], r['init']): bool(r['ok']) for r in X.get(('plain', 'M2', 'static', 'OURS'), [])}; B = {(r['task'], r['init']): bool(r['ok']) for r in X.get(('main', 'M2', 's0', 'OURS'), [])}; ks = sorted(set(S) & set(B))
res = dict(main=G, hold=H, b_M2=dict(n=len(ks), static=sum(S[k] for k in ks), v0=sum(B[k] for k in ks), differ=[k for k in ks if S[k] != B[k]]))
FM = [f for f in ('M1', 'M2') if f + '_OURS_mov' in G]; m = lambda f, a: G[f'{f}_{a}_mov']; P = {f'g1_{f}_{a}': m(f, a)['g1'] for f in FM for a in ('OURS', 'TV')}; P.update({f'g2_{f}_{a}': m(f, a)['g2'] for f in FM for a in ('OURS', 'TV')}); P.update({f'g3_M2_{a}': m('M2', a)['g3'] for a in ('OURS', 'TV')}); P['g4_M2'] = H['g4']; P.update({f'g5_M2_{a}': m('M2', a)['g5'] for a in ('OURS', 'TV')})
res['gates'] = P; res['n_ok'] = all(G[k]['n'] == 20 for k in G) and len(G) == 4 * len(FM); res['family_pass'] = {f: all(v is not False for k, v in P.items() if f'_{f}' in k) for f in FM}
json.dump(res, open(sys.argv[2], 'w'), indent=1)
for k, o in G.items(): print(k, {x: y for x, y in o.items() if x != 'flagged'}); [print('    flagged', z) for z in o['flagged']]
for k, o in H.items(): print('hold', k, o)
print('b', res['b_M2']); print(json.dumps(P)); print('20 episodes everywhere:', res['n_ok'], '| family pass:', res['family_pass'])
