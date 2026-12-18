# E-0041 g4 smoke job list: OURS (t2_ours_para_t, async, E-0038's delay mix) and TV (TurboVLA, stop-and-think 1.2 s, 12 actions), plate moving at 10 cm/s and at speed 0.
# Units: tasks 3 4 5 7 9 x inits 31-34, seed 41000+100*task+init (never used by E-0038 / E-0039; in tasks 0 1 2 6 8 those two used every init state). Usage: g4_jobs.py OUT_DIR GPUS K > jobs
import sys
O, G, K = sys.argv[1], sys.argv[2].split(','), int(sys.argv[3]); E = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0041'; n = 0; X = f'--wallcap 1320 --stay 4 --snaps {O}/snaps' if len(sys.argv) > 4 else f'--wallcap 1200 --e41_frames {O}/fr'  # 4th argument: revision 1 (a window must start within 1200 steps; W = 2 and 3 are read from the same run)
ARM = dict(OURS='--policy sp --ckpt t2_ours_para_t.pt --d 2 --dauto 1 --dd_mix 0.07 --mode async --E 8 --nfe 4', TV='--policy remote --d 24 --mode sync --E 12 --nfe 4')
for t in (3, 4, 5, 7, 9):
    for c, v in (('mov', 10), ('s0', 0)):
        for arm in ('OURS', 'TV'):
            g = G[n % len(G)]; k = 1 + (n // len(G)) % K; n += 1; rp = f'--rport {9900+10*int(g)+k} ' if arm == 'TV' else ''
            print(f"W {g} {k} {ARM[arm]} {rp}--suite libero_spatial --task {t} --eps 4 --init0 31 --seed {41031+100*t} --m1 1 --stage 1 --m1_ranges {E}/results/ranges.json --tau 1 --v {v} {X} --trace 1 --dev cuda:{g} --out {O}/{arm}_{c}_t{t}.json")
