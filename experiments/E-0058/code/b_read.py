# E-0058 Part B: success per task of the clean-Spatial pi0.5 runs. Usage: b_read.py DIR TAG
import sys, json, glob, numpy as np
D, T = sys.argv[1:3]; tot = 0; n = 0; per = {}
for t in range(10):
    f = f'{D}/{T}_t{t}.json'
    try: d = json.load(open(f))
    except Exception: per[t] = None; continue
    ok = [int(r['ok']) for r in d['rows']]; per[t] = (sum(ok), len(ok), [r.get('t_ok') for r in d['rows']]); tot += sum(ok); n += len(ok)
print(T, f'{tot}/{n}', {t: (v[0], v[1]) if v else None for t, v in per.items()})
