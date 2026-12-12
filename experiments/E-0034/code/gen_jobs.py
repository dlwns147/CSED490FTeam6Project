# E-0034 stage-S job list. Usage: gen_jobs.py OUT.jobs --out-dir DIR [--smoke]
# Lines "W g k <args>": worker (GPU g, client k) + one rt_eval_e34.py call. 10 tasks x 10 init states (init 5-14, seed 8000+100*task: disjoint from E-0033's init 0-4 / seed 7000+100*task), same for every arm.
# Arms: OURS = t2_ours_para_t async, delay 1 step (93%) / 2 (7%); TV = TurboVLA stop-and-think 1.2 s (24 steps), chunk 12; PI0 = pi0.5 async, delay 2 or 3 steps (mean 2.414 = 120.7 ms).
import argparse
p=argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('--out-dir',required=True); p.add_argument('--smoke',action='store_true'); a=p.parse_args()
OURS='--policy sp --ckpt t2_ours_para_t.pt --suite libero_spatial'; REM='--policy remote --suite libero_spatial'
ARM={'OURS':(OURS,'--d 2 --dauto 1 --dd_mix 0.07 --mode async',1),'TV':(REM,'--d 24 --mode sync --E 12',3),'PI0':(REM,'--d 2 --dauto 1 --dd_lo 2 --dd_mix 0.414 --mode async',2)}
SET={'F2_d8t':'--f2 8,8 --tstar 26','F3_v10':'--recbelt 1 --belt rand --v 10 --amp 10 --rel 0.03'}
W=[(g,k) for g in (4,5,6,7) for k in (1,2)]; load={w:0 for w in W}; J=[]
tasks=[0] if a.smoke else range(10); eps=1 if a.smoke else 10
for fs in SET:
    for arm in ARM:
        pol,ar,wt=ARM[arm]; cand=[w for w in W if w[0] in (6,7)] if arm=='PI0' else W
        for t in tasks:
            g,k=min(cand,key=lambda w:load[w]); load[(g,k)]+=wt
            port=(10400 if arm=='PI0' else 9900)+10*g+k
            rp=f'--rport {port} ' if pol.startswith('--policy remote') else ''
            fam,sn=fs.split('_',1)
            J.append(f"W {g} {k} {pol} --task {t} --eps {eps} --seed {8000+100*t} --init0 5 --E 8 --nfe 4 {ar} {SET[fs]} {rp}--wallcap 1200 --trace 1 --dev cuda:{g} --out {a.out_dir}/{fam}_{sn}_{arm}_t{t}.json")
open(a.out,'w').write('\n'.join(J)+'\n'); print(len(J),'jobs ->',a.out)
