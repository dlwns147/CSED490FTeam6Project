# Probe p1 job list: PP of the 90 units; CC once per base task and initial state (first panel cell of the task), plus a check CC on the task's last cell at
# initial state 0 (the clean scene must not depend on the cell). Plain sentence, seeds of E-0042. jobs_p1.py OUT.jobs OUT_DIR
import sys, json, glob, collections
F = '/SSD/dl_imp_vla/work/E-0042/out/full'; N = json.load(open('/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0042/code/panel.json')); T = collections.defaultdict(list); sec = {}
for c in N['cells']:
    for m in ('PP', 'CC'):
        J = json.load(open(f'{F}/c{c}_i0_{m}.json')); sec[c, m] = J['s']
    T[J['base']].append(c)
assert len(T) == 10; L = [(sec[c, 'PP'], c, i, 'PP') for c in N['cells'] for i in N['inits']] + [(sec[v[0], 'CC'], v[0], i, 'CC') for v in T.values() for i in N['inits']] + [(sec[v[-1], 'CC'], v[-1], 0, 'CC') for v in T.values()]
L.sort(reverse=True); open(sys.argv[1], 'w').write(''.join(f'{c} --inits {i} --arms {m} --seed {N["seed"]} --text plain --out-dir {sys.argv[2]}\n' for _, c, i, m in L)); print(len(L), 'episodes')
