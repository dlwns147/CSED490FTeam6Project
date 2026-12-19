# E-0058 p8: per-episode recorded lift / release times of p7 (read only), for choosing the plate's waiting time. Usage: p8_rec.py P7_MAIN_DIR OUT.json
import json, glob, sys
o = []
for f in sorted(glob.glob(sys.argv[1] + '/*.json')):
    d = json.load(open(f)); a = d['args']; stl = a.get('stay'); nm = f.split('/')[-1][:-5]; arm, cond = nm.split('_')[0], nm.split('_')[1]
    for i, r in enumerate(d['rows']):
        L = r.get('st') or []; tl = r['t_lift']; lo, hi = r['m']['rng']
        off_l = L[int(tl)][1] if L and tl is not None and 0 <= int(tl) < len(L) else None
        o.append(dict(arm=arm, cond=cond, task=a['task'], init=[int(x) for x in str(a['m_inits']).split(',')][i], ep=i, ok=r['ok'], t_lift=tl, rel=r['m']['ev']['rel'], rel_off=r['m']['ev']['rel_off'], t_ok=r['t_ok'], T=r['t'], lo=lo, hi=hi, off_lift=off_l))
json.dump(o, open(sys.argv[2], 'w'))
print(len(o), o[0])
