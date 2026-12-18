# Sanity job lists (no registered unit). sanity_jobs.py OUT_DIR GPU -> OUT_DIR/../sanity.jobs (board, mix, sim with the server's noise) and old.jobs (sim, stored torch noise; run with E40_NOISE=0)
# 5 static plain LIBERO-Spatial episodes (tasks 3,4,5,7,9 x init 45, speed 0); M2 task 1 x inits 45,46, moving and speed 0, with the seeds of E-0038's smoke4.
import sys, os, json
O, g = sys.argv[1], sys.argv[2]; RS = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/resize_ms.json'))['resize_ms']
RG = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/results/m2_ranges.json'; b = f'--policy pi --resize_ms {RS} --d 2 --dauto 1 --mode async'
P = dict(BOARD=b + ' --pace 1', MIX=b + ' --dd_mix 0.07', SIM='--policy sp --ckpt t2_ours_para_t.pt --d 2 --dauto 1 --dd_mix 0.07 --mode async'); P['OLD'] = P['SIM']
com = '--suite libero_spatial --E 8 --nfe 4 --init0 45 --wallcap 1200 --trace 1'; m2 = f'--m2 1 --m2_ranges {RG} --tau 1 --m2_on table --m2_belt step --mtrace 1'; J = {'sanity': [], 'old': []}
for arm in ('BOARD', 'SIM'): J['sanity'] += [f'{P[arm]} {com} --task {t} --eps 1 --seed {15045+100*t} --v 0 --dev cuda:{g} --out {O}/static_{arm}_t{t}_i45.json' for t in (3, 4, 5, 7, 9)]
for arm in ('BOARD', 'MIX', 'SIM', 'OLD'):
    for c, v in (('mov', 10), ('s0', 0)):
        if (arm, c) != ('MIX', 's0'): J['old' if arm == 'OLD' else 'sanity'].append(f'{P[arm]} {com} {m2} --task 1 --eps 2 --seed 15145 --v {v} --dev cuda:{g} --out {O}/M2_{c}_{arm}_t1_i45.json')
for n, j in J.items(): open(f'{O}/../{n}.jobs', 'w').write('\n'.join(f'W {g} 1 {x}' for x in j) + '\n')
