# E-0043 probe p1: compare the same episode in two result dirs. Usage: compare_eps.py DIR_A DIR_B OUT.json  (files ARM_mov_t1_i40.json)
import sys, json, numpy as np
A, B, O = sys.argv[1:4]; R = []
for arm in ('OURS', 'TV', 'PI0'):
    f = f'{arm}_mov_t1_i40.json'; x = json.load(open(f'{A}/{f}'))['rows']; y = json.load(open(f'{B}/{f}'))['rows']
    for p, q in zip(x, y):
        a, b = np.array(p['st']), np.array(q['st']); n = min(len(a), len(b)); d = np.abs(a[:n] - b[:n]).max(1)
        k = int(np.argmax(d > 0)) if (d > 0).any() else None
        R.append(dict(arm=arm, ep=p['ep'], ok=[bool(p['ok']), bool(q['ok'])], t_ok=[p.get('t_ok'), q.get('t_ok')], steps=[len(a), len(b)], identical=bool(len(a) == len(b) and k is None), first_diff_step=k,
                      first_diff_decision_8=None if k is None else k // 8, maxdiff_first_50_after=None if k is None else float(d[k:k + 50].max()), maxdiff_all=float(d.max())))
json.dump(R, open(O, 'w'), indent=1)
for r in R: print(r)
