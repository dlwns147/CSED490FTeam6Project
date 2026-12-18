# E-0038 sanity read-out (a), (b), (c-held), (d) from the sanity job outputs (code/sanity_jobs.py). Usage: sanity.py SANITY_DIR OUT.json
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
for fam, pre in (('M1', 'a_M1'), ('M2', 'a_M2')):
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
# (b) v = 0 known answer vs plain static LIBERO (same seeds)
st = {(r['task'], r['ep']): r['ok'] for r in load('b_static')}
for fam, pre in (('M1', 'b_M1s0'), ('M2', 'b_M2s0')):
    R = load(pre); keys = [(r['task'], r['ep']) for r in R if (r['task'], r['ep']) in st]
    s0 = float(np.mean([r['ok'] for r in R if (r['task'], r['ep']) in st])) if keys else None; s = float(np.mean([st[k] for k in keys])) if keys else None
    both = sum(1 for r in R if (r['task'], r['ep']) in st and r['ok'] and st[(r['task'], r['ep'])]); only_s = sum(1 for r in R if (r['task'], r['ep']) in st and not r['ok'] and st[(r['task'], r['ep'])]); only_m = sum(1 for r in R if (r['task'], r['ep']) in st and r['ok'] and not st[(r['task'], r['ep'])])
    res['b_' + fam] = dict(n=len(keys), success_v0=s0, success_static=s, diff_pp=None if s is None else 100 * (s0 - s), pass_=None if s is None else abs(s0 - s) <= 0.10, both=both, static_only=only_s, v0_only=only_m,
        static_only_eps=[[r['task'], r['ep'], (r['m']['suc'] or {}).get('t_goal'), (r['m']['suc'] or {}).get('n_goal_held'), (r['m']['suc'] or {}).get('lifted')] for r in R if (r['task'], r['ep']) in st and not r['ok'] and st[(r['task'], r['ep'])]])
# (c-held) M1 moving, gripper forced closed after the lift
R = load('c_M1held')
res['c_held'] = dict(n=len(R), successes=sum(r['ok'] for r in R), eps_goal_while_held=sum(1 for r in R if r['m']['suc']['n_goal_held'] > 0),
    steps_goal_while_held=sum(r['m']['suc']['n_goal_held'] for r in R), eps_bowl_plate_contact=sum(1 for r in R if r['m']['ev']['c_bp'] is not None))
res['c_held']['pass'] = res['c_held']['successes'] == 0
# (d) M2: two-finger grasp hold 24 steps (1.2 s) with the belt running
def hold(prefix):
    R = load(prefix); ch = []; ch5 = []; info = []
    for r in R:
        h = r['m'].get('hold') or {}
        if not h or h.get('t0') is None or not h.get('off'): info.append([r['task'], r['ep'], None]); continue
        o = np.array([x[:3] for x in h['off']]); g = [x[3] for x in h['off']]; vc = [x[4] for x in h['off']]
        c = float(np.max(np.linalg.norm(o - o[0], axis=1))); c5 = float(np.max(np.linalg.norm(o[5:] - o[5], axis=1))) if len(o) > 6 else None
        ch.append(c); ch5.append(c5); info.append([r['task'], r['ep'], round(100 * c, 2), None if c5 is None else round(100 * c5, 2), int(sum(g)), len(g), int(sum(1 for v in vc if v != 0))])
    return dict(n=len(R), n_holds=len(ch), max_offset_change_cm=float(100 * max(ch)) if ch else None, median_cm=float(100 * np.median(ch)) if ch else None,
        n_over_1cm=sum(1 for c in ch if c >= 0.01), max_after5_cm=float(100 * max(x for x in ch5 if x is not None)) if any(x is not None for x in ch5) else None,
        n_steps_belt_drove=sum(x[-1] for x in info if x[2] is not None), per_ep=info,
        cols='task, ep, max offset change cm (from hold start), same from hold step 5 (after the fingers settle), steps with two-finger contact, hold steps, steps the belt drove')
res['d'] = hold('d_M2hold'); res['d0_static'] = hold('d_M2hold0')
res['d']['pass'] = bool(res['d']['n_holds']) and res['d']['n_steps_belt_drove'] == 0 and res['d']['n_over_1cm'] <= res['d0_static']['n_over_1cm']
json.dump(res, open(sys.argv[2], 'w'), indent=1); print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk not in ('per_ep', 'static_only_eps')} for k, v in res.items()}, indent=1))
