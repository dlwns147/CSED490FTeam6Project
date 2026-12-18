# E-0038 exec_3 sanity read-out for M2: (a), (b), (d1), (d2), launches, from the sanity job outputs (code/sanity_jobs.py). Usage: sanity.py SANITY_DIR OUT.json
import sys, os, json, glob, re, numpy as np
D = sys.argv[1]; DT = 0.05; V0 = 0.005  # "moving" = measured speed > 0.5 cm/s
def load(prefix):
    out = []
    for f in sorted(glob.glob(os.path.join(D, prefix + '_t*.json'))):
        t = int(re.search(r'_t(\d+)\.json$', f).group(1))
        for r in json.load(open(f))['rows']: r['task'] = t; out.append(r)
    return out
res = {}
# (a) motion check
for fam, pre in (('M2', 'a_M2'),):
    R = load(pre); agg = dict(after_contact=[0, 0], after_release=[0, 0]); expo = [0, 0]; speeds = []; per_ep = []
    for r in R:
        m = r['m']; ev = m['ev']; tr = r['mtr']
        c1 = [x for x in (ev['c_gt'], ev['c_bp'], ev['c_gp']) if x is not None]; tc = min(c1) if c1 else None; trl = ev['rel'][0] if ev['rel'] else None
        if fam == 'M2':  # first release in M2 = first gripper opening after a lift (the runner logs releases only after the M1-style lift flag)
            trl = trl
        ep = dict(task=r['task'], ep=r['ep'], tc=tc, trel=trl, n=[0, 0, 0, 0])
        for i in range(len(tr) - 1):
            a, b = tr[i], tr[i + 1]
            if b[0] != a[0] + 1: continue
            if fam == 'M1':
                should = True; sp = float(np.hypot(b[8] - a[8], b[9] - a[9])) / DT
            else:
                rise = a[3] - r['m']['suc'].get('z0', a[3]) if False else None
                should = bool(a[34]) and not (a[31] and a[32]) and a[28] != 0.0  # driven this step (bt, no two-finger grasp, below lift: v cmd != 0)
                sp = float(np.hypot(b[1] - a[1], b[2] - a[2])) / DT
            if tc is not None and a[0] >= tc:
                if fam == 'M2':
                    expo[1] += 1; expo[0] += int(should)
                if should:
                    agg['after_contact'][1] += 1; agg['after_contact'][0] += int(sp > V0); ep['n'][0] += int(sp > V0); ep['n'][1] += 1; speeds.append(sp)
            if trl is not None and a[0] >= trl and should:
                agg['after_release'][1] += 1; agg['after_release'][0] += int(sp > V0); ep['n'][2] += int(sp > V0); ep['n'][3] += 1
        per_ep.append(ep)
    res['a_' + fam] = dict(n_eps=len(R), eps_with_contact=sum(e['tc'] is not None for e in per_ep), eps_with_release=sum(e['trel'] is not None for e in per_ep),
        frac_moving_after_contact=(agg['after_contact'][0] / agg['after_contact'][1]) if agg['after_contact'][1] else None, n_steps_after_contact=agg['after_contact'][1],
        frac_moving_after_release=(agg['after_release'][0] / agg['after_release'][1]) if agg['after_release'][1] else None, n_steps_after_release=agg['after_release'][1],
        median_speed_cms=float(100 * np.median(speeds)) if speeds else None, p10_speed_cms=float(100 * np.percentile(speeds, 10)) if speeds else None,
        m2_driven_frac_after_contact=(expo[0] / expo[1]) if expo[1] else None, success=float(np.mean([r['ok'] for r in R])) if R else None)
    res['a_' + fam]['pass'] = all(x is None or x >= 0.95 for x in (res['a_' + fam]['frac_moving_after_contact'], res['a_' + fam]['frac_moving_after_release']))
# M2 exposure before the grasp, per task: steps before the first two-finger contact (or the episode end) in which the bowl moved > 0.5 cm/s
pg = {}
for r in load('a_M2'):
    tr = r['mtr']; n = next((i for i, x in enumerate(tr) if x[31] and x[32]), len(tr) - 1); p = pg.setdefault(r['task'], dict(eps=0, steps=0, moved=0, driven=0, on_table=0, eps_driven=0, eps_grasp=0, oth_moved_1cm=0)); p['eps'] += 1; p['eps_grasp'] += int(n < len(tr) - 1)
    p['oth_moved_1cm'] += int(max(list((r['m']['ev'].get('oth_disp') or {}).values()) or [0]) > 0.01)
    dr = 0
    for i in range(min(n, len(tr) - 1)):
        a, b = tr[i], tr[i + 1]; p['steps'] += 1; p['moved'] += int(np.hypot(b[1] - a[1], b[2] - a[2]) / DT > V0); p['on_table'] += a[34]; dr += int(a[28] != 0)
    p['driven'] += dr; p['eps_driven'] += int(dr > 0)
res['m2_pregrasp'] = {t: dict(p, share_moved=p['moved'] / max(p['steps'], 1), share_driven=p['driven'] / max(p['steps'], 1)) for t, p in sorted(pg.items())}
# (b) v = 0 known answer vs plain static LIBERO (same seeds)
for fam, pre, sp_ in (('M2', 'b_M2s0', 'b_staticM2'),):
    R = load(pre); st = {(r['task'], r['ep']): r['ok'] for r in load(sp_)}; keys = [(r['task'], r['ep']) for r in R if (r['task'], r['ep']) in st]
    s0 = float(np.mean([r['ok'] for r in R if (r['task'], r['ep']) in st])) if keys else None; s = float(np.mean([st[k] for k in keys])) if keys else None
    both = sum(1 for r in R if (r['task'], r['ep']) in st and r['ok'] and st[(r['task'], r['ep'])]); only_s = sum(1 for r in R if (r['task'], r['ep']) in st and not r['ok'] and st[(r['task'], r['ep'])]); only_m = sum(1 for r in R if (r['task'], r['ep']) in st and r['ok'] and not st[(r['task'], r['ep'])])
    res['b_' + fam] = dict(n=len(keys), success_v0=s0, success_static=s, diff_pp=None if s is None else 100 * (s0 - s), pass_=None if s is None else abs(s0 - s) <= 0.10, both=both, static_only=only_s, v0_only=only_m,
        static_only_eps=[[r['task'], r['ep'], (r['m']['suc'] or {}).get('t_goal'), (r['m']['suc'] or {}).get('n_goal_held'), (r['m']['suc'] or {}).get('lifted')] for r in R if (r['task'], r['ep']) in st and not r['ok'] and st[(r['task'], r['ep'])]])
# (d1) belt-driven steps during two-finger contact; (d2) settled grasp = two-finger contact in 5 consecutive env steps with the finger opening changing
# < 1 mm and the gripper commanded closed; hold = the next 24 steps (1.2 s) without a release command (policy keeps moving the arm); measured: largest
# change of the bowl origin in the hand frame from the settled step. Holds in one episode do not overlap. Pass: < 1 cm in >= 90% of holds.
def settled(prefix):
    R = load(prefix); H = []; d1 = 0; n2 = 0; cut = 0
    for r in R:
        tr = np.array(r['mtr'], float); g2 = (tr[:, 31] > 0) & (tr[:, 32] > 0); d1 += int((g2 & (tr[:, 28] != 0)).sum()); n2 += int(g2.sum())
        o = np.einsum('nji,nj->ni', tr[:, 18:27].reshape(-1, 3, 3), tr[:, 1:4] - tr[:, 15:18])  # R^T (bowl - hand)
        i = 4
        while i < len(tr):
            w = slice(i - 4, i + 1)
            if g2[w].all() and np.ptp(tr[w, 39]) < 0.001 and (tr[w, 27] > 0).all():
                if i + 24 < len(tr) and (tr[i + 1:i + 25, 27] > 0).all():
                    c = np.linalg.norm(o[i:i + 25] - o[i], axis=1); H.append(dict(task=r['task'], ep=r['ep'], t=int(tr[i, 0]), change_cm=round(100 * float(c.max()), 2), two_finger_steps=int(g2[i + 1:i + 25].sum()), plate_contact_steps=int(tr[i + 1:i + 25, 33].sum()), lifted_end=int(tr[i + 24, 38]))); i += 24 + 5; continue
                cut += 1; j = i
                while j < len(tr) and g2[j] and tr[j, 27] > 0: j += 1
                i = j + 5; continue  # released (or ended) within 1.2 s: not a hold
            i += 1
    c = np.array([h['change_cm'] for h in H])
    return dict(n_eps=len(R), two_finger_steps=n2, d1_belt_steps_in_two_finger_contact=d1, n_holds=len(H), eps_with_hold=len({(h['task'], h['ep']) for h in H}), settled_but_released_within_1p2s=cut, under_1cm=int((c < 1).sum()), frac_under_1cm=float((c < 1).mean()) if len(c) else None,
                median_cm=float(np.median(c)) if len(c) else None, max_cm=float(c.max()) if len(c) else None, per_ep=H)
res['d_moving'] = settled('a_M2'); res['d_speed0'] = settled('b_M2s0')
res['d1_pass'] = res['d_moving']['d1_belt_steps_in_two_finger_contact'] == 0; res['d2_pass'] = None if not res['d_moving']['n_holds'] else res['d_moving']['frac_under_1cm'] >= 0.9
# launches (runner log): bowl > 1 m/s while not grasped, before / after the first gripper-bowl contact. Gate: 0 before contact, moving
for nm, pre in (('moving', 'a_M2'), ('speed0', 'b_M2s0')):
    R = load(pre); E = [r['m']['ev'] for r in R]
    res['launch_' + nm] = dict(n_eps=len(R), eps_pre_contact=sum(bool(e['launch_pre']) for e in E), eps_post_contact=sum(e['n_launch'] > 0 and not e['launch_pre'] for e in E), max_speed_before_contact=max(e['vmax_pre'] for e in E), eps_pre_contact_over_0p5=sum(e['vmax_pre'] > 0.5 for e in E),
        success=[sum(bool(r['ok']) for r in R), len(R)], fails=[[r['task'], r['ep'], e['n_launch'], e['launch_pre'], e['t_launch'], e['n_drive'], e['n_g2']] for r, e in zip(R, E) if not r['ok']], per_task={t: [sum(bool(r['ok']) for r in R if r['task'] == t), sum(r['task'] == t for r in R)] for t in (0, 1, 2, 6, 8)})
res['launch_gate_pass'] = res['launch_moving']['n_eps'] >= 20 and res['launch_moving']['eps_pre_contact'] == 0
json.dump(res, open(sys.argv[2], 'w'), indent=1); print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk not in ('per_ep', 'static_only_eps')} if isinstance(v, dict) else v for k, v in res.items()}, indent=1))
