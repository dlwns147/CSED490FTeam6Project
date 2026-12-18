# E-0038 gates (prereg revisions after review_2): job list for g1-g5, run through run_stage.sh (E38_GEN=gate_jobs.py). Usage: gate_jobs.py OUT.jobs
#   --out-dir DIR --gpus .. --k ..
# Main episodes (g1, g2, g3, g5): 20 per family, arm (OURS, TV) and belt condition: M1 tasks 0-7, 9 x init 20, 21 (+ init 22 for tasks 0, 1);
#   M2 tasks 0, 1, 2, 6, 8 x the first 4 usable inits from 20. Seed 16000+100*task+init. First inits as they come, no selection on outcome or clearance.
# Hold tests (g4; --m_test settle24): M2, the next 8 usable inits per task: 40 moving per arm, the first 4 of them also at speed 0 (20). Seed 17000+...
# Plain static LIBERO, OURS, on the M2 main units (sanity b). All outside the panel (inits 0-19, seeds 13000+).
import argparse, json
p = argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('--out-dir', required=True); p.add_argument('--gpus', default='0,1,2,3,4,5,6,7'); p.add_argument('--k', type=int, default=2); p.add_argument('--fams', default='M1,M2'); p.add_argument('--belt', default='step'); a = p.parse_args()
E = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/results'; R2 = json.load(open(E + '/m2_ranges.json'))['tasks']
SP = '--policy sp --ckpt t2_ours_para_t.pt --suite libero_spatial'; ARM = {'OURS': (SP, '--d 2 --dauto 1 --dd_mix 0.07 --mode async'), 'TV': ('--policy remote --suite libero_spatial', '--d 24 --mode sync --E 12')}
FAM = {'M1': f'--m1 1 --m1_ranges {E}/m1_ranges.json --tau 1', 'M2': f'--m2 1 --m2_ranges {E}/m2_ranges.json --tau 1 --m2_on table --m2_belt {a.belt}'}; V = {'mov': '--v 10', 's0': '--v 0'}
J = []
def add(kind, fam, cond, arm, t, inits, base, extra=''):
    if fam not in a.fams.split(','): return
    i0 = inits[0]; J.append((len(inits) * (2 if cond == 'mov' else 1), f"{kind}_{fam}_{cond}_{arm}_t{t}", arm, f"--task {t} --eps {inits[-1]-i0+1} --seed {base+100*t+i0} --init0 {i0} --m_inits {','.join(map(str, inits))} --E 8 --nfe 4", FAM.get(fam, '') + ' ' + V.get(cond, '') + extra))
for arm in ('OURS', 'TV'):
    for cond in ('mov', 's0'):
        for t in (0, 1, 2, 3, 4, 5, 6, 7, 9): add('main', 'M1', cond, arm, t, [20, 21, 22] if t < 2 else [20, 21], 16000)
        for t in (0, 1, 2, 6, 8):
            u = [q['init'] for q in R2[str(t)]['per_init'] if q['init'] >= 20 and q['hi'] - q['lo'] >= 0.05]
            add('main', 'M2', cond, arm, t, u[:4], 16000)
            for h in ((u[4:8], u[8:12]) if cond == 'mov' else (u[4:8],)): add('hold', 'M2', cond, arm, t, h, 17000, ' --m_test settle24')
for t in (0, 1, 2, 6, 8): add('plain', 'M2', 'static', 'OURS', t, [q['init'] for q in R2[str(t)]['per_init'] if q['init'] >= 20 and q['hi'] - q['lo'] >= 0.05][:4], 16000)
Wk = [(g, k) for g in a.gpus.split(',') for k in range(1, a.k + 1)]; load = {w: 0 for w in Wk}; L = []
for wt, nm, arm, ep, fl in sorted(J, key=lambda j: -j[0]):
    g, k = min(Wk, key=lambda w: load[w]); load[(g, k)] += wt; pol, ar = ARM[arm]; rp = f'--rport {9900+10*int(g)+k} ' if arm == 'TV' else ''
    i0 = ep.split('--init0 ')[1].split()[0]; L.append(f"W {g} {k} {pol} {ep} {ar} {fl} {rp}--wallcap 1200 --trace 1 --mtrace 1 --dev cuda:{g} --out {a.out_dir}/{nm}_i{i0}.json")
open(a.out, 'w').write('\n'.join(L) + '\n'); print(len(L), 'jobs', sum(len(x.split('--m_inits ')[1].split()[0].split(',')) for x in L), 'episodes')
