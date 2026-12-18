# E-0042 job list. gen_jobs.py OUT.jobs --out-dir DIR [--cells ..] [--inits 0,1] [--seed 5000] [--arms PP,PC,CP,CC]
# One line = one job = the run_cell.py arguments without the GPU: one cell x one initial state, all arms (the slowest cells: two arms a job).
# Defaults = the registered units (panel.json: 45 cells x inits 0, 1). Longest expected jobs first; pool.py hands them out in this order.
import argparse, json, os
C = os.path.dirname(os.path.abspath(__file__)); N = json.load(open(C + '/panel.json')); p = argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('--out-dir', required=True); 
p.add_argument('--cells', default=','.join(map(str, N['cells']))); p.add_argument('--inits', default=','.join(map(str, N['inits']))); p.add_argument('--seed', type=int, default=N['seed']); p.add_argument('--arms', default=','.join(N['arms'])); a = p.parse_args()
SLOW = {1879: 4, 1880: 4, 1559: 1.5, 1659: 1.5, 1707: 1.5, 118: 1.6, 119: 1.6, 128: 1.6, 1047: 1.6}; J = []; A = a.arms.split(',')  # seconds an episode, relative (smoke runs)
for c in map(int, a.cells.split(',')):
    for i in map(int, a.inits.split(',')):
        for m in ([A[:2], A[2:]] if SLOW.get(c, 1) >= 3 and len(A) > 2 else [A]): J.append((SLOW.get(c, 1) * len(m), c, i, ','.join(m)))
J.sort(key=lambda x: -x[0]); L = [f'{c} --inits {i} --arms {m} --seed {a.seed} --out-dir {a.out_dir}' for _, c, i, m in J]
open(a.out, 'w').write('\n'.join(L) + '\n'); print(len(L), 'jobs', sum(len(x[3].split(',')) for x in J), 'episodes')
