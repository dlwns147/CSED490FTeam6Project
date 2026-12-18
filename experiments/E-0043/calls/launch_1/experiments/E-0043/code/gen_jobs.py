# E-0043 stage S job list (all arms simulated on gs09). Usage: gen_jobs.py OUT_DIR [--dry 1 --tasks 1,6] [--pilot 1] ; writes OUT_DIR/../<name>.jobs, longest expected jobs first.
# Units from results/units.json; results/config.json names the TurboVLA checkpoint of arms TV, TV0, TV7 (the other one is TVX) and the measured Pi times. GPU, PORT_rel, PORT_bc, PORT_pi0 are filled in by pool.py.
# Chunks: inits 10-14, 15-19, 2-7 moving, 10-14 at speed 0 (one job each). Episode with initial state i has seed 43000+100*task+i in every arm; the plate path depends on the seed base and the chunk, equal in every arm. Stage B must use the same chunks.
# Delays in 50 ms steps: OURS 2 (E-0040, every board decision); TV and TVX a seeded draw per decision from the times measured on the Pi for their own checkpoint (released: tv_pi_ms_rel.json, BC: tv_pi_ms.json; the same uniform draw per decision in both); TV0 0; TV7 7; PI0 3 (120.7 ms, sd 0.5, on an RTX 3090, E-0033; rounded up as for the others).
import argparse, json, os
p = argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('--tasks', default=''); p.add_argument('--dry', type=int, default=0); p.add_argument('--pilot', type=int, default=0); p.add_argument('--arms', default='TV,TVX,TV7,PI0,TV0,OURS'); p.add_argument('--conds', default='mov,s0'); a = p.parse_args()
H = os.path.dirname(os.path.abspath(__file__)); E = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043'; U = json.load(open(H + '/../results/units.json')); out = a.out.rstrip('/'); SB = U['seed_base']; T = [int(x) for x in a.tasks.split(',')] if a.tasks else U['tasks']
ck = 'rel' if a.pilot else json.load(open(H + '/../results/config.json'))['board_checkpoint']; ot = {'rel': 'bc', 'bc': 'rel'}[ck]; R = '--policy remote --rport'; DFN = dict(rel='tv_pi_ms_rel.json', bc='tv_pi_ms.json'); DF = lambda k: f'--dd_file {E}/results/{DFN[k]}'  # each checkpoint draws from its own Pi times
ARM = dict(OURS='--policy sp --ckpt t2_ours_para_t.pt --d 2 --mode async --E 8', TV=f'{R} PORT_{ck} --rck {ck}@gpu --d 24 --dauto 1 {DF(ck)} --mode sync --E 12', TVX=f'{R} PORT_{ot} --rck {ot}@gpu --d 24 --dauto 1 {DF(ot)} --mode sync --E 12',
           TV0=f'{R} PORT_{ck} --rck {ck}@gpu --d 0 --mode sync --E 12', TV7=f'{R} PORT_{ck} --rck {ck}@gpu --d 7 --mode sync --E 12', PI0=f'{R} PORT_pi0 --d 3 --mode async --E 8')
COST = dict(TV=24, TVX=24, TV7=16, PI0=16, TV0=11, OURS=10)  # expected robot seconds when solved; only the order of the jobs depends on it
def chunks(t, c):
    u = U['units'][str(t)]
    if a.dry: return [(min(u['dry']), sorted(u['dry']))]
    if a.pilot: return [(min(u['pilot']), sorted(u['pilot']))]
    s = u['mov' if c == 'mov' else 's0']; return [(lo, sorted(i for i in s if lo <= i <= hi)) for lo, hi in ((10, 14), (15, 19), (2, 9)) if any(lo <= i <= hi for i in s)]
J = []
for arm in (['TV', 'TVX'] if a.pilot else a.arms.split(',')):
    for c in (['mov'] if a.pilot else a.conds.split(',')):
        for t in T:
            for lo, I in chunks(t, c):
                J.append((-len(I) * (COST[arm] + (15 if c == 'mov' else 2)), len(I), f"J {ARM[arm]} --arm {arm} --cond {c} --suite libero_spatial --task {t} --eps {max(I) - lo + 1} --m_inits {','.join(map(str, I))} --seed {SB + 100 * t + lo} --init0 {lo} --nfe 4 --m1 1 --stage 1 --stay 3 --m1_ranges {E}/results/ranges.json --tau 1 --v {10 if c == 'mov' else 0} --wallcap 1320 --trace 1 --mtrace 1 --snaps {out}/snaps --dev cuda:GPU --out {out}/{arm}_{c}_t{t}_i{lo}.json"))
J.sort(key=lambda x: x[0]); open(out + '.jobs', 'w').write('\n'.join(x[2] for x in J) + '\n'); print(len(J), 'jobs', sum(x[1] for x in J), 'episodes ->', out + '.jobs')
