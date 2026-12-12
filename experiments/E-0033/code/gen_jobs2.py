# Call-2 job list. Usage: gen_jobs2.py OUT.jobs --out-dir DIR --tstar N [--smoke]
# Lines: "W g k <args>" = worker (GPU g, client k) + one rt_eval_e33b.py call. Arms: L0, SAT (ours), TV (TurboVLA stop-and-think 1.2 s, its chunk 12), PI0 (pi0.5 async, delay 2 or 3 steps with mean 2.414 = 120.7 ms).
# Reused from the first screen (same seeds 7000+100*task, init 0-4): F1 v15 L0 / SAT.
import argparse
p=argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('--out-dir',required=True); p.add_argument('--tstar',type=int,required=True); p.add_argument('--smoke',action='store_true'); a=p.parse_args()
OURS='--policy sp --ckpt t2_ours_dagger3bcall.pt --suite libero_spatial'; REM='--policy remote --suite libero_spatial'
ARM={'L0':(OURS,'--d 2 --dauto 1 --dd_mix 0.07 --mode async',1),'SAT':(OURS,'--d 24 --mode sync',3),
     'TV':(REM,'--d 24 --mode sync --E 12',3),'PI0':(REM,'--d 2 --dauto 1 --dd_lo 2 --dd_mix 0.414 --mode async',2)}
SET={'F1_v15':'--belt rand --v 15 --amp 10 --rel 0.03','F1_v25':'--belt rand --v 25 --amp 10 --rel 0.03','F2_d8t':f'--f2 8,8 --tstar {a.tstar}'}
todo=[('F1_v15','TV'),('F1_v15','PI0'),('F1_v25','L0'),('F1_v25','SAT'),('F1_v25','TV'),('F1_v25','PI0'),('F2_d8t','L0'),('F2_d8t','SAT')]
W=[(g,k) for g in (4,5,6,7) for k in (1,2)]; load={w:0 for w in W}; J=[]
tasks=[0] if a.smoke else range(10); eps=1 if a.smoke else 5
for fs,arm in todo:
    if a.smoke and fs=='F2_d8t' and arm=='SAT': pass
    pol,ar,wt=ARM[arm]; cand=[w for w in W if w[0] in (6,7)] if arm=='PI0' else W
    for t in tasks:
        g,k=min(cand,key=lambda w:load[w]); load[(g,k)]+=wt
        port=(10400 if arm=='PI0' else 9900)+10*g+k
        rp=f'--rport {port} ' if pol.startswith('--policy remote') else ''
        fam,sn=fs.split('_',1)
        J.append(f"W {g} {k} {pol} --task {t} --eps {eps} --seed {7000+100*t} --init0 0 --E 8 --nfe 4 {ar} {SET[fs]} {rp}--trace 1 --dev cuda:{g} --out {a.out_dir}/{fam}_{sn}_{arm}_t{t}.json")
open(a.out,'w').write('\n'.join(J)+'\n'); print(len(J),'jobs ->',a.out)
