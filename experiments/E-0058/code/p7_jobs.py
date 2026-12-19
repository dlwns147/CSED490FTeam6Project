# E-0058 p7 job list: 2 speeds (NAT = ours at its Pi time, 2 steps; SLOW = same policy, every decision delayed by a draw from the TurboVLA Pi times, ~1.2 s = 24-31 steps) x 2 plates (mov = swing 10 cm/s, s0 = at rest).
# Units: first 10 of E-0043 results/units.json 'mov' list per task, tasks 2 6 8 9 (task 2: 10-17, 7, 19). Chunks as in E-0043 gen_jobs (10-14, 15-19, 2-9; seed 43000+100*task+chunk start), so plate path / noise key are the same as there and equal in every arm.
# Usage: p7_jobs.py OUT_DIR smoke|main   -> writes OUT_DIR.jobs
import json, sys
E43 = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043'; U = json.load(open(E43 + '/results/units.json')); out = sys.argv[1].rstrip('/'); kind = sys.argv[2]; T = [2, 6, 8, 9]
COMMON = '--policy sp --ckpt t2_ours_para_t.pt --d 2 --E 8 --suite libero_spatial --nfe 4 --m1 1 --stage 1 --stay 3 --m1_ranges %s/results/ranges.json --tau 1 --wallcap 1320 --trace 1 --mtrace 1' % E43
ARM = dict(NAT='--mode async', SLOWH='--mode sync --dauto 1 --dd_file %s/results/tv_pi_ms.json' % E43, SLOW='--mode async --from_start 1 --dauto 1 --dd_file %s/results/tv_pi_ms.json' % E43)
units = {t: U['units'][str(t)]['mov'][:10] for t in T}
def chunks(t):
    s = units[t] if kind == 'main' else [10]
    return [(lo, sorted(i for i in s if lo <= i <= hi)) for lo, hi in ((10, 14), (15, 19), (2, 9)) if any(lo <= i <= hi for i in s)]
J = []
for arm in ARM:
    for c in ('mov', 's0'):
        for t in T:
            for lo, I in chunks(t):
                tag = f'{arm}_{c}_t{t}_i{lo}'
                fr = f'--frames {out}/frames/{tag}.npz --frames_every 8' if kind == 'smoke' and c == 'mov' else ''
                J.append((-len(I) * (1 if arm == 'NAT' else 3) * (2 if c == 'mov' else 1), f"J {COMMON} {ARM[arm]} --arm {arm} --cond {c} --task {t} --eps {max(I) - lo + 1} --m_inits {','.join(map(str, I))} --seed {43000 + 100 * t + lo} --init0 {lo} --v {10 if c == 'mov' else 0} {fr} --dev cuda:GPU --out {out}/{tag}.json"))
J.sort(key=lambda x: x[0]); open(out + '.jobs', 'w').write('\n'.join(x[1] for x in J) + '\n'); print(len(J), 'jobs', 'units', {t: units[t] for t in T} if kind == 'main' else '')
