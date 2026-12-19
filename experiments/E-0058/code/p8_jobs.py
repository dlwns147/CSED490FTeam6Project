# E-0058 p8 job list. Usage: p8_jobs.py OUT_DIR PATHS_JSON smoke|main  -> OUT_DIR.jobs
# Starts: tasks 2 6 8 9, inits 10-15 (24 starts, all in p7's 40). Arms: FAST = sync rule, decision 100 ms (--d 2); SLOW = same rule, decision drawn from tv_pi_ms.json (--dauto 1); NATQ = async 2-step queue (p7's NAT), pass only (not deciding).
# Plates: pass = one pass (PassStage, --pas), rest = plate at rest (--v 0). Chunks as p7 (inits 10-14 seed 43000+100t+10, init 15 seed 43000+100t+15) so seeds, resets and noise keys equal in every arm.
import json, sys
E43 = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043'; out = sys.argv[1].rstrip('/'); PATHS = sys.argv[2]; kind = sys.argv[3]; T = [2, 6, 8, 9]
COMMON = '--policy sp --ckpt t2_ours_para_t.pt --E 8 --suite libero_spatial --nfe 4 --m1 1 --stage 1 --stay 3 --m1_ranges %s/results/ranges.json --tau 1 --wallcap 1320 --trace 1 --mtrace 1 --pas %s' % (E43, PATHS)
ARM = dict(FAST='--mode sync --d 2', SLOW='--mode sync --dauto 1 --d 2 --dd_file %s/results/tv_pi_ms.json' % E43, NATQ='--mode async --d 2')
J = []
for arm in ARM:
    for c in ('pass', 'rest'):
        if arm == 'NATQ' and c == 'rest' and kind == 'main': continue
        for t in T:
            if kind == 'smoke' and t != 2: continue
            for lo, I in ((10, [10, 11, 12, 13, 14] if kind == 'main' else [10]), (15, [15] if kind == 'main' else [])):
                if not I: continue
                tag = f'{arm}_{c}_t{t}_i{lo}'
                J.append((-len(I) * (3 if arm == 'SLOW' else 1) * (2 if c == 'pass' else 1), f"J {COMMON} {ARM[arm]} --arm {arm} --cond {c} --task {t} --eps {max(I) - lo + 1} --m_inits {','.join(map(str, I))} --seed {43000 + 100 * t + lo} --init0 {lo} --v {10 if c == 'pass' else 0} --dev cuda:GPU --out {out}/{tag}.json"))
J.sort(key=lambda x: x[0]); open(out + '.jobs', 'w').write('\n'.join(x[1] for x in J) + '\n'); print(len(J), 'jobs')
