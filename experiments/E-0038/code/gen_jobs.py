# E-0038 job list. Usage: gen_jobs.py OUT.jobs --out-dir DIR [--gpus 0,1,..,7] [--k 2] [--smoke] [--tasks 0,1] [--eps 10] [--init0 0] [--arms OURS,N,TV,PI0] [--conds mov,s0]
# Lines "W g k <args>": worker (GPU g, client k) + one rt_eval_e38.py call (10 episodes of one (family, condition, arm, task)).
# Seeds (prereg): task 0-9 x init 0-9, seed 12000+100*task, identical for every arm / condition (paired). M1 drops the tasks listed in results/m1_ranges.json.
# Conditions: mov = belt 10 cm/s, mean run 1 s (OURS, N, TV, PI0); s0 = belt speed 0, same flags and success check (OURS, TV).
# Arms: OURS / N = our head (t2_ours_para_t / t2_ours_E35_N) async E8, delay 1 step (93%) / 2 (7%); TV = TurboVLA stop-and-think 1.2 s (24 steps), chunk 12; PI0 = pi0.5 async, 2 or 3 steps (mean 120.7 ms).
import argparse,json,os
p=argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('--out-dir',required=True); p.add_argument('--gpus',default='0,1,2,3,4,5,6,7'); p.add_argument('--k',type=int,default=2)
p.add_argument('--smoke',action='store_true'); p.add_argument('--tasks',default=''); p.add_argument('--eps',type=int,default=10); p.add_argument('--init0',type=int,default=0); p.add_argument('--arms',default='OURS,N,TV,PI0'); p.add_argument('--conds',default='mov,s0'); p.add_argument('--fams',default='M1,M2')
p.add_argument('--ranges',default='/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/results/m1_ranges.json'); a=p.parse_args()
RG=json.load(open(a.ranges)); DROP=set(RG['dropped'])
OURS='--policy sp --ckpt t2_ours_para_t.pt --suite libero_spatial'; NN='--policy sp --ckpt t2_ours_E35_N.pt --suite libero_spatial'; REM='--policy remote --suite libero_spatial'
D_OURS='--d 2 --dauto 1 --dd_mix 0.07 --mode async'
ARM={'OURS':(OURS,D_OURS,1.0),'N':(NN,D_OURS,1.0),'TV':(REM,'--d 24 --mode sync --E 12',1.0),'PI0':(REM,'--d 2 --dauto 1 --dd_lo 2 --dd_mix 0.414 --mode async',5.0)}  # last field: relative wall time per env step (smoke: OURS ~30 s, TV ~25-35 s, PI0 ~170-190 s per 1000 env steps)
FAM={'M1':f'--m1 1 --m1_ranges {a.ranges} --tau 1','M2':'--m2 1 --amp 10 --tau 1 --m2_on table'}
COND={'mov':('--v 10',('OURS','N','TV','PI0')),'s0':('--v 0',('OURS','TV'))}
G=[int(x) for x in a.gpus.split(',')]; W=[(g,k) for g in G for k in range(1,a.k+1)]; load={w:0.0 for w in W}; J=[]
tasks=[int(x) for x in a.tasks.split(',')] if a.tasks else ([0] if a.smoke else list(range(10))); eps=1 if a.smoke else a.eps
arms=a.arms.split(','); jobs=[]
for fam in a.fams.split(','):
    for cond in a.conds.split(','):
        vf,carms=COND[cond]
        for arm in arms:
            if arm not in carms: continue
            for t in tasks:
                if fam=='M1' and t in DROP: continue
                jobs.append((fam,cond,arm,t))
jobs.sort(key=lambda j:-ARM[j[2]][2]*(0.5 if j[1]=='s0' else 1.0))  # longest first (greedy balance)
for fam,cond,arm,t in jobs:
    pol,ar,wt=ARM[arm]; wt*=(0.5 if cond=='s0' else 1.0)
    cand=[w for w in W if w[1]==1] if arm=='PI0' else W  # PI0 clients: client 1 of each GPU (one pi0.5 server per GPU)
    g,k=min(cand,key=lambda w:load[w]); load[(g,k)]+=wt
    rp=f'--rport {10400+10*g} ' if arm=='PI0' else f'--rport {9900+10*g+k} ' if arm=='TV' else ''
    J.append(f"W {g} {k} {pol} --task {t} --eps {eps} --seed {12000+100*t} --init0 {a.init0} --E 8 --nfe 4 {ar} {FAM[fam]} {COND[cond][0]} {rp}--wallcap 1200 --trace 1 --mtrace 1 --dev cuda:{g} --out {a.out_dir}/{fam}_{cond}_{arm}_t{t}.json")
open(a.out,'w').write('\n'.join(J)+'\n'); print(len(J),'jobs ->',a.out,'| M1 dropped tasks',sorted(DROP))
