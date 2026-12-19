# E-0058 p9 job lists. Usage: p9_jobs.py WORK OUTNAME KIND [D_OPENPI]   kinds: main | L<T> (leave time T s, plate passes) | stay (plate stays) | smoke | p4chk
# One job per start (eps 1, init0 = init, seed 43000+100*task+init), so reset, plate seed, direction draw and flow-noise key are the same in every arm. Arms: OURS = native async queue (d 2, E 8);
# TVrel / TVbc = their rule (sync: ask, hold, run 12 actions, ask) with decision times drawn from the Pi measurements of their own checkpoint; OPENPI = official openpi, async, E 5, delay D steps.
import json, sys
W, NAME, KIND = sys.argv[1].rstrip('/'), sys.argv[2], sys.argv[3]; DOP = int(sys.argv[4]) if len(sys.argv) > 4 else 4
E43 = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/results'; S = json.load(open(W + '/paths_main.json')); starts = [(q['task'], q['init']) for q in S]
paths = {'main': 'paths_main.json', 'smoke': 'paths_main.json', 'stay': 'paths_main.json'}.get(KIND, f'paths_{KIND}.json')
COMMON = f'--suite libero_spatial --nfe 4 --m1 1 --stage 1 --stay 3 --m1_ranges {E43}/ranges.json --tau 1 --wallcap 1320 --trace 1 --mtrace 1 --pas {W}/{paths}'
ARM = dict(OURS='--policy sp --ckpt t2_ours_para_t.pt --E 8 --mode async --d 2',
           TVrel=f'--policy remote --rport PORT_rel --rck rel@gpu --d 24 --dauto 1 --dd_file {E43}/tv_pi_ms_rel.json --mode sync --E 12',
           TVbc=f'--policy remote --rport PORT_bc --rck bc@gpu --d 24 --dauto 1 --dd_file {E43}/tv_pi_ms.json --mode sync --E 12',
           OPENPI=f'--policy remote --rport PORT_openpi --rck openpi@gpu --d {DOP} --mode async --E 5')
J = []
sel = starts if KIND != 'smoke' else [(2, 16)]
for arm in ARM:
    for t, i in sel:
        cond, v = ('rest', 0) if KIND == 'stay' else ('pass', 10)
        tag = f'{arm}_{cond}_t{t}_i{i}'
        J.append((0 if arm in ('OPENPI',) else 1, f"J {COMMON} {ARM[arm]} --arm {arm} --cond {cond} --task {t} --eps 1 --m_inits {i} --seed {43000 + 100 * t + i} --init0 {i} --v {v} --dev cuda:GPU --out {W}/{NAME}/{tag}.json"))
J.sort(key=lambda x: -x[0]); open(f'{W}/{NAME}.jobs', 'w').write('\n'.join(x[1] for x in J) + '\n'); print(len(J), 'jobs', NAME)
