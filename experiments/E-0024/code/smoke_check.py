#!/usr/bin/env python3
"""E-0024 smoke checks: exact no-op replay through the 8th executed action (and the whole trace), and the gs09 vs gs11 comparison."""
import json, sys, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import score as S
R = 'experiments/E-0024/results'
ld = lambda p: json.load(open(p))['rows'][0]
a, b, g = ld(f'{R}/smoke/rollouts/pert_t270_n0.json'), ld(f'{R}/smoke/replay/pert_t270_n0.json'), ld(f'{R}/rollouts/pert_t270_n0.json')
def cmp(x, y, name):
    i0 = S._first_exec(x['tr']); k = i0 + S.KOPEN
    d8 = float(np.abs(np.array(x['tr'])[:k] - np.array(y['tr'])[:k]).max()) if min(len(x['tr']), len(y['tr'])) >= k else None
    n = min(len(x['tr']), len(y['tr']))
    dall = float(np.abs(np.array(x['tr'])[:n] - np.array(y['tr'])[:n]).max())
    print(f"{name}: i0={i0} len={len(x['tr'])}/{len(y['tr'])} max|diff| first8={d8} whole={dall} ok={x['ok']}/{y['ok']}")
    return d8, dall
cmp(a, b, 'REPLAY gs09 vs gs09 (pert t270 n0)')
cmp(a, g, 'SITE   gs09 vs gs11 (pert t270 n0)')
