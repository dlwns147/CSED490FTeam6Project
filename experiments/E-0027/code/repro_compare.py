#!/usr/bin/env python3
"""compare the repro rollouts (pert draw 0) with g360 reference: ok, t, first differing trace step, max abs trace diff"""
import json, sys, os
EXP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = []
for t in (412, 270):
    a = json.load(open(f'{EXP}/results/ref/g360/pi05Sp_Robot_sc5000_t{t}.json'))['rows'][0]
    b = json.load(open(f'{EXP}/results/smoke/repro/rollouts/pert_t{t}_n0.json'))['rows'][0]
    ta, tb = a['tr'], b['tr']; n = min(len(ta), len(tb)); first = None; mx = 0.0
    for i in range(n):
        d = max(abs(x - y) for x, y in zip(ta[i], tb[i]) if isinstance(x, (int, float)) and isinstance(y, (int, float)))
        mx = max(mx, d)
        if first is None and d > 1e-3: first = i
    res.append(dict(cell=t, g360_ok=a['ok'], repro_ok=b['ok'], g360_t=a['t'], repro_t=b['t'], len_g360=len(ta), len_repro=len(tb), first_diff_step=first, max_abs_diff=mx))
    print(res[-1])
json.dump(res, open(f'{EXP}/results/smoke/repro_compare.json', 'w'), indent=1)
