# E-0043: panel from the clearance alone (results/ranges.json), prereg revision (3). Writes results/units.json. Usage: units.py
# Moving: 15 per task, inits 10-19 then 2-6; speed 0: 5 per task, inits 10-14; a unit without clearance (plate range < 5 cm, E-0038's rule) is replaced by the next unused of inits 2-19, in order.
# A task counts as clear if it fills its 15 units. Also the off-panel units: pilot = the first 3 clear inits of 35 36 37 38 39 30 (31-34 left out: results known); dry run inits 40, 41.
import json, os, glob
H = os.path.dirname(os.path.abspath(__file__)); O = '/SSD/dl_imp_vla/work/E-0043/out/clear'; R = {}
for t in range(10): R[str(t)] = json.load(open(f'{O}/t{t}.json'))['tasks'][str(t)]
json.dump(dict(method='code/clearance.py (E-0041 / E-0038 sweep, 2.5 mm steps, back off 7.5 mm, cap 10 cm each way); seeds 43000+100*task+init; inits 2-19 and 30-41', tasks=R), open(H + '/../results/ranges.json', 'w'), indent=1)
w = {t: {p['init']: p['hi'] - p['lo'] for p in v['per_init']} for t, v in R.items()}; ok = lambda t, i: w[t][i] >= 0.05 - 1e-9; P, rep, drop = {}, [], []
for t in w:
    def fill(want):
        out, pool = [], [i for i in range(2, 20) if i not in want]
        for i in want:
            if ok(t, i): out.append(i); continue
            j = next((k for k in pool if ok(t, k)), None); pool = pool[pool.index(j) + 1:] if j is not None else []; rep.append(dict(task=int(t), init=i, range_cm=round(100 * w[t][i], 2), replaced_by=j, n=len(want)))
            if j is not None: out.append(j)
        return out
    m, s = fill(list(range(10, 20)) + list(range(2, 7))), fill(list(range(10, 15)))
    if len(m) < 15 or len(s) < 5: drop.append(int(t)); continue
    P[t] = dict(mov=m, s0=s, pilot=[i for i in (35, 36, 37, 38, 39, 30) if ok(t, i)][:3], dry=[i for i in (40, 41) if ok(t, i)])
out = dict(tasks=[int(t) for t in P], dropped_tasks=drop, replaced=rep, seed_base=43000, units=P, n=dict(mov=sum(len(p['mov']) for p in P.values()), s0=sum(len(p['s0']) for p in P.values())), smallest_range_cm=round(100 * min(w[t][i] for t in P for i in P[t]['mov'] + P[t]['s0']), 2))
json.dump(out, open(H + '/../results/units.json', 'w'), indent=1); print({k: v for k, v in out.items() if k != 'units'}); [print(t, p) for t, p in P.items()]
