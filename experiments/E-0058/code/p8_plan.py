# E-0058 p8 part 1: per-start path from geometry (clearance json) + recorded p7 lift/release times only. Usage: p8_plan.py OUTDIR  (reads OUTDIR/clear_t*.json and OUTDIR/p7_rec.json; writes OUTDIR/paths.json and a table)
# Rule (fixed before any scripted or policy run on the pass):
#  E = 0.20 m (exit offset: the plate is "out of reach" beyond E + 3 cm), F = E + 0.20 m (far point; the one full reversal happens at F, outside the reach), v = 10 cm/s.
#  free angles = the 15-degree directions whose clearance (no contact with another object, no other object moved > 3 mm) is >= F + 5 cm, restricted to AMIN..AMAX degrees (v2: -45..30: the first scripted trials moved other objects up to 23 cm with the arm at 45 / 60 degrees, none at -45..30 and 150).
#  T_leave (s after the lift flag) = 1.25 x (the native policy's recorded first release time after the lift, p7 moving plate, this start) + 1.0 s
#     (x 1.25: the sync rule of part 2 spends 2 hold steps per 8 actions; + 1.0 s: the plate stays until a second try is just not possible).
#  wait (env steps after the lift flag before the plate starts) = max(0, round((T_leave - E / v) / 0.05)).
import sys, json, glob
D = sys.argv[1]; AMIN, AMAX = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (-180, 180); E = 0.20; F = E + 0.20; V = 0.10; rec = json.load(open(D + '/p7_rec.json')); out = []
nat = {(r['task'], r['init']): r for r in rec if r['arm'] == 'NAT' and r['cond'] == 'mov'}
for f in sorted(glob.glob(D + '/clear_t*.json')):
    for r in json.load(open(f)):
        k = (r['task'], r['init']); n = nat[k]; first = (n['rel'][0] - n['t_lift']) * 0.05; tl = 1.25 * first + 1.0; wt = max(0, round((tl - E / V) / 0.05))
        ang = [int(a) for a, c in r['clear'].items() if c >= F + 0.05 and AMIN <= int(a) <= AMAX]
        out.append(dict(task=r['task'], init=r['init'], angles=sorted(ang), E=E, F=F, v=V, wait=wt, t_leave=round(tl, 3), first_rel_native=round(first, 3), clear=r['clear'], stop=r['stop'], plate0=r['plate0'], eef0=r.get('eef0')))
json.dump(out, open(D + '/paths.json', 'w'), indent=1)
for o in out: print(o['task'], o['init'], 'native first release', o['first_rel_native'], 's  T_leave', o['t_leave'], 'wait', o['wait'] * 0.05, 's  free angles', o['angles'])
