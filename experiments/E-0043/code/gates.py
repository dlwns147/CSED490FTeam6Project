# E-0041 gates g1, g2 from the scripted runs. Definitions written before the gate runs (2026-12-18). Usage: gates.py DIR OUT.json
# g1 trial = a bowl placed by script (drop_*: released 1 cm above rest height, offset <= 3 cm = LIBERO's own On tolerance; hand_*: carried by the gripper and
#   released while the plate moves, offset <= 2 cm), then 10 s of motion. It passes if from 1 s after the release (hand: after the retreat) to the end the bowl
#   touches the plate in every step and never the table or another object; and over the whole time from the release: bowl speed <= 0.5 m/s in every substep
#   and bowl-plate penetration <= 2 mm in every substep. Gate: >= 95% of trials, for drop and hand separately and pooled.
# g2: |plate position - commanded position| (3-D, every substep) <= 5 mm in every step of every scripted trial (drop, hand, press); steps above are listed.
#   Split: no hand contact / hand touches the bowl / hand touches the plate. press_* = deliberate abuse (hand presses bowl onto the plate, pushes the plate sideways).
import sys, json, glob, os, numpy as np
D = sys.argv[1]; R = {}; bad = []; g2 = {}
for f in sorted(glob.glob(D + '/*.json')):
    d = json.load(open(f)); ix = {c: i for i, c in enumerate(d['cols'])}; mode = os.path.basename(f).split('_')[0]
    for r in d['rows']:
        a = np.array(r['log']); q = lambda c: a[:, ix[c]]; rel = r['ev'].get('rel', 0); e = q('err') * 1e3
        for nm, mk in (('free', (q('c_bg') == 0) & (q('f_handplate') == 0)), ('hand_on_bowl', (q('c_bg') > 0) & (q('f_handplate') == 0)), ('hand_on_plate', q('f_handplate') > 0)):
            z = g2.setdefault(mode, {}).setdefault(nm, dict(steps=0, over5=0, max_mm=0.0, fmax=0.0))
            if mk.any(): z['steps'] += int(mk.sum()); z['over5'] += int((e[mk] > 5).sum()); z['max_mm'] = round(max(z['max_mm'], float(e[mk].max())), 2); z['fmax'] = round(max(z['fmax'], float(q('f_handplate')[mk].max())), 1)
        if mode in ('drop', 'hand'):
            s = (rel if mode == 'drop' else r['ev']['clear']) + 20; on = (q('n_bp')[s:] > 0).all() and not q('c_bt')[s:].any(); rb = a[s:, ix['bx']:ix['bx'] + 3] - a[s:, ix['px']:ix['px'] + 3]
            t = dict(f=os.path.basename(f), init=r['init'], k=r['k'], off=round(r['off'][0], 4), stay=bool(on), n_after=len(a) - s, vmax=float(q('vb_max')[rel:].max()), pen_mm=float(q('pen')[rel:].max() * 1e3), drift_mm=round(float(np.linalg.norm(rb - rb[0], axis=1).max() * 1e3), 2), vrel_step=float(q('vrel_step')[s:].max()), plate_path_m=round(float(np.abs(np.diff(q('py')[rel:])).sum()), 3), nrev=r['nrev'], check_ok=r['ok'], held=r.get('held_at_release'))
            t['pass'] = bool(t['stay'] and t['vmax'] <= 0.5 and t['pen_mm'] <= 2.0); R.setdefault(mode, []).append(t)
            if not t['pass']: bad.append(t)
S = {m: dict(n=len(v), ok=sum(t['pass'] for t in v), stay=sum(t['stay'] for t in v), launch=sum(t['vmax'] > 0.5 for t in v), pen_over2=sum(t['pen_mm'] > 2 for t in v), check_ok=sum(t['check_ok'] for t in v), max={k: round(max(t[k] for t in v), 4) for k in ('vmax', 'pen_mm', 'drift_mm', 'vrel_step')}, nrev_total=sum(t['nrev'] for t in v), min_path_m=min(t['plate_path_m'] for t in v)) for m, v in R.items()}
n = sum(v['n'] for v in S.values()); k = sum(v['ok'] for v in S.values()); out = dict(g1=S, g1_pooled=f'{k}/{n}', g1_pass=all(v['ok'] >= 0.95 * v['n'] for v in S.values()), g2=g2, g2_pass=all(z['over5'] == 0 for m in g2.values() for z in m.values()), failed=bad, trials=R)
json.dump(out, open(sys.argv[2], 'w'), indent=1); print(json.dumps({k: v for k, v in out.items() if k != 'trials'}, indent=1))
