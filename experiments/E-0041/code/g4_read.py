# E-0041: reads the g4 smoke episodes (and their stage logs). Usage: g4_read.py DIR OUT.json. Phases: pre = before the first bowl-hand contact; touch = hand on bowl; after = no hand contact after the lift.
import sys, json, glob, os, numpy as np
O = {}; E = []
for f in sorted(glob.glob(sys.argv[1] + '/*.json')):
    d = json.load(open(f)); arm, c, t = os.path.basename(f)[:-5].split('_')
    for r in d['rows']:
        a = np.array(r['st']); ix = {k: i for i, k in enumerate(r['st_cols'])}; q = lambda k: a[:, ix[k]]; n = len(a); bg = q('c_bg') > 0; first = int(bg.argmax()) if bg.any() else n
        vp = np.abs(np.diff(q('py'), prepend=q('py')[0])) / 0.05; i = np.arange(n); lifted = bool(r['m']['suc']['lifted']); tl = first
        fast = (q('vb_max') > 0.5) & ~bg; e = q('err') * 1e3; ph = dict(pre=i < first, touch=bg, after=(i > first) & ~bg)
        E.append(dict(arm=arm, cond=c, task=t, init=31 + r['ep'], ok=bool(r['ok']), n=n, err_max_mm=round(float(e.max()), 2), over5=int((e > 5).sum()), fhand_max=round(float(q('f_handplate').max()), 1), hand_plate_steps=int((q('f_handplate') > 0).sum()), pen_max_mm=round(float(q('pen').max() * 1e3), 2),
                      vb_free_max=round(float(q('vb_max')[~bg].max()), 2), vb_max=round(float(q('vb_max').max()), 2), t_fast=int(fast.argmax()) if fast.any() else None, po=int(q('c_po').sum()), goal=int(q('goal').sum()), goal_at_end=int(q('goal')[-1]), rest_max=int(q('run').max()), lifted=lifted, v={k: (round(float(np.median(vp[m])), 3) if m.any() else None) for k, m in ph.items()},
                      moving_share={k: (round(float((vp[m] > 0.02).mean()), 3) if m.any() else None) for k, m in ph.items()}, path_last20=round(float(vp[-20:].sum() * 0.05), 4), end=dict(bowl_plate_xy_cm=round(float(np.hypot(*(a[-1, ix['bx']:ix['bx'] + 2] - a[-1, ix['px']:ix['px'] + 2])) * 100), 1), dz_cm=round(float(a[-1, ix['bz']] - a[-1, ix['pz']]) * 100, 1), bt=int(q('c_bt')[-1]), bp=int(q('c_bp')[-1])), why=r['st_why']))
for e in E: O.setdefault(f"{e['arm']}_{e['cond']}", []).append(e)
S = {k: dict(ok=f"{sum(e['ok'] for e in v)}/{len(v)}", per_task={t: sum(e['ok'] for e in v if e['task'] == t) for t in sorted({e['task'] for e in v})}, steps=sum(e['n'] for e in v), steps_over5mm=sum(e['over5'] for e in v), episodes_over5mm=sum(e['over5'] > 0 for e in v), err_max_mm=max(e['err_max_mm'] for e in v), fhand_max_N=max(e['fhand_max'] for e in v), pen_max_mm=max(e['pen_max_mm'] for e in v), episodes_free_bowl_over_0p5=sum(e['vb_free_max'] > 0.5 for e in v), episodes_free_bowl_over_1=sum(e['vb_free_max'] > 1 for e in v),
     plate_hits_object_steps=sum(e['po'] for e in v), median_speed={p: round(float(np.median([e['v'][p] for e in v if e['v'][p] is not None])), 3) for p in ('pre', 'touch', 'after')}, moving_share_min={p: min(e['moving_share'][p] for e in v if e['moving_share'][p] is not None) for p in ('pre', 'touch', 'after')}, min_path_last_second_of_success_m=min([e['path_last20'] for e in v if e['ok']] or [0]), success_with_libero_goal=sum(e['ok'] and e['goal_at_end'] for e in v)) for k, v in O.items()}
json.dump(dict(summary=S, episodes=E), open(sys.argv[2], 'w'), indent=1)
for k, v in S.items(): print(k, json.dumps(v))
for e in E:
    if not e['ok'] or e['vb_free_max'] > 0.5 or e['over5']: print({k: e[k] for k in e if k not in ('v', 'moving_share')})
