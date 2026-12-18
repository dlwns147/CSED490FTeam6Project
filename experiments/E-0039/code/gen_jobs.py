# E-0039 job list. gen_jobs.py OUT.jobs --out-dir DIR [--gpus 0,..,7] [--k 2] [--tasks 0,1] [--eps N] [--init0 20] [--seed-base 19000] [--arms ..] [--conds mov,s0] [--ranges F]
# Lines "W g k <args>": worker (GPU g, client k) + one rt_eval_e39.py call (<= 10 episodes of one condition, arm, task).
# Registered panel = the defaults: tasks 0, 1, 2, 6, 8 x init 20-49, seed 19000 + 100*task + init, units of results/m2_ranges.json with >= 5 cm.
# Same chunks, seeds, belt ranges and belt draws in all 10 cells (paired). Any other run must change --seed-base.
# Arms (prereg revision after review_1). Decision arms, per policy one number differs, --d (hold in 50 ms steps between observation and plan):
#   OURSfast  sync --d 1,  OURSpause sync --d 24: observe, hold d steps, run actions 0-7 of the plan, observe again
#   TVfast    sync --d 1,  TVpause   sync --d 24 (= E-0038 TV): the same with actions 0-11
# Reference, no role in the rule: OURSasync = E-0038 OURS (async, plan 1 step (93%) or 2 steps after the observation, every 8 steps).
import argparse, json
E = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0039'
p = argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('--out-dir', required=True); p.add_argument('--gpus', default='0,1,2,3,4,5,6,7'); p.add_argument('--k', type=int, default=2)
p.add_argument('--tasks', default='0,1,2,6,8'); p.add_argument('--eps', type=int, default=30); p.add_argument('--init0', type=int, default=20); p.add_argument('--seed-base', type=int, default=19000); p.add_argument('--chunk', type=int, default=10)
p.add_argument('--arms', default='OURSfast,OURSpause,TVpause,TVfast,OURSasync'); p.add_argument('--conds', default='mov,s0'); p.add_argument('--ranges', default=E + '/results/m2_ranges.json'); a = p.parse_args()
SP = '--policy sp --ckpt t2_ours_para_t.pt --suite libero_spatial'; TV = '--policy remote --suite libero_spatial'
ARM = {'OURSfast': (SP, '--E 8 --mode sync --d 1', 1.1), 'OURSpause': (SP, '--E 8 --mode sync --d 24', 3.0), 'TVpause': (TV, '--E 12 --mode sync --d 24', 2.5), 'TVfast': (TV, '--E 12 --mode sync --d 1', 1.5),
       'OURSasync': (SP, '--E 8 --d 2 --dauto 1 --dd_mix 0.07 --mode async', 1.0)}  # last: relative wall time
COND = {'mov': '--v 10', 's0': '--v 0'}
OK = {(int(t), q['init']) for t, v in json.load(open(a.ranges))['tasks'].items() for q in v['per_init'] if q['hi'] - q['lo'] >= 0.05}
J = []; n = 0
for c in a.conds.split(','):
    for arm in a.arms.split(','):
        for t in map(int, a.tasks.split(',')):
            for i0 in range(a.init0, a.init0 + a.eps, a.chunk):
                e = min(a.chunk, a.init0 + a.eps - i0); u = sum((t, i) in OK for i in range(i0, i0 + e))
                if u: J.append((ARM[arm][2] * u * (1 if c == 'mov' else .7), c, arm, t, i0, e)); n += u
J.sort(key=lambda j: -j[0]); Wk = [(int(g), k) for g in a.gpus.split(',') for k in range(1, a.k + 1)]; load = dict.fromkeys(Wk, 0.0); L = []
for w, c, arm, t, i0, e in J:
    g, k = min(Wk, key=lambda x: load[x]); load[(g, k)] += w; pol, tm, _ = ARM[arm]; rp = f'--rport {9900+10*g+k} ' if arm[:2] == 'TV' else ''
    L.append(f"W {g} {k} {pol} --task {t} --eps {e} --seed {a.seed_base+100*t+i0} --init0 {i0} --nfe 4 {tm} --m2 1 --m2_ranges {a.ranges} --tau 1 --m2_on table --m2_belt step {COND[c]} {rp}--wallcap 1200 --trace 1 --mtrace 1 --dev cuda:{g} --out {a.out_dir}/{c}_{arm}_t{t}_i{i0}.json")
open(a.out, 'w').write('\n'.join(L) + '\n'); print(len(L), 'jobs', n, 'episodes')
