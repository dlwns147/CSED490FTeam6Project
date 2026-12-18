# E-0038 job list. Usage: gen_jobs.py OUT.jobs --out-dir DIR [--gpus 0,1,..,7] [--k 2] [--smoke] [--tasks 0,1] [--eps N] [--init0 0] [--seed-base 13000] [--arms OURS,N,TV,PI0] [--conds mov,s0]
# Lines "W g k <args>": worker (GPU g, client k) + one rt_eval_e38.py call (<= 10 episodes of one (family, condition, arm, task, first init)).
# Panel (prereg revisions after exec_1 / exec_2): M1 = tasks 0-7, 9 x init 0-9 (90); M2 = tasks 0, 1, 2, 6, 8 x init 0-19 minus the units dropped in
# results/m2_ranges.json (the runner skips them). Episode with init i has seed 13000+100*task+i, identical for every arm / condition (paired). Jobs hold 10 episodes (M2: two jobs per task, inits 0-9 and 10-19).
# A smoke uses --tasks / --eps / --init0 / --seed-base outside the panel.
# Conditions: mov = belt 10 cm/s, mean run 1 s (OURS, N, TV, PI0); s0 = belt speed 0, same flags and success check (OURS, TV).
# Arms: OURS / N = our head (t2_ours_para_t / t2_ours_E35_N) async E8, delay 1 step (93%) / 2 (7%); TV = TurboVLA stop-and-think 1.2 s (24 steps), chunk 12; PI0 = pi0.5 async, 2 or 3 steps (mean 120.7 ms).
import argparse,json,os
p=argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('--out-dir',required=True); p.add_argument('--gpus',default='0,1,2,3,4,5,6,7'); p.add_argument('--k',type=int,default=2)
p.add_argument('--tasks',default=''); p.add_argument('--eps',type=int,default=0,help='episodes per task; 0 = panel'); p.add_argument('--init0',type=int,default=0); p.add_argument('--seed-base',type=int,default=13000); p.add_argument('--chunk',type=int,default=10); p.add_argument('--arms',default='OURS,N,TV,PI0'); p.add_argument('--conds',default='mov,s0'); p.add_argument('--fams',default='M1,M2')
p.add_argument('--ranges',default='/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/results/m1_ranges.json'); p.add_argument('--m2_belt',default='step',choices=['sub','step'],help='sub = conveyor force at every physics substep while touched (exec_4); step = exec_3 belt'); p.add_argument('--ranges2',default='/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/results/m2_ranges.json'); a=p.parse_args()
RG=json.load(open(a.ranges)); DROP=set(RG['dropped'])
OURS='--policy sp --ckpt t2_ours_para_t.pt --suite libero_spatial'; NN='--policy sp --ckpt t2_ours_E35_N.pt --suite libero_spatial'; REM='--policy remote --suite libero_spatial'
D_OURS='--d 2 --dauto 1 --dd_mix 0.07 --mode async'
ARM={'OURS':(OURS,D_OURS,1.0),'N':(NN,D_OURS,1.0),'TV':(REM,'--d 24 --mode sync --E 12',1.0),'PI0':(REM,'--d 2 --dauto 1 --dd_lo 2 --dd_mix 0.414 --mode async',5.0)}  # last field: relative wall time per env step (smoke: OURS ~30 s, TV ~25-35 s, PI0 ~170-190 s per 1000 env steps)
FAM={'M1':f'--m1 1 --m1_ranges {a.ranges} --tau 1','M2':f'--m2 1 --m2_ranges {a.ranges2} --tau 1 --m2_on table --m2_belt {a.m2_belt}'}
COND={'mov':('--v 10',('OURS','N','TV','PI0')),'s0':('--v 0',('OURS','TV'))}
OKU={(int(t),q['init']) for t,v in json.load(open(a.ranges2))['tasks'].items() for q in v['per_init'] if q['hi']-q['lo']>=0.05}  # usable M2 units
G=[int(x) for x in a.gpus.split(',')]; W=[(g,k) for g in G for k in range(1,a.k+1)]; load={w:0.0 for w in W}; J=[]
PANEL={'M1':([0,1,2,3,4,5,6,7,9],10),'M2':([0,1,2,6,8],20)}; assert not DROP&set(PANEL['M1'][0]),DROP
arms=a.arms.split(','); jobs=[]
for fam in a.fams.split(','):
    for cond in a.conds.split(','):
        vf,carms=COND[cond]
        for arm in arms:
            if arm not in carms: continue
            T_,n_=PANEL[fam]; T_=[int(x) for x in a.tasks.split(',')] if a.tasks else T_; n_=a.eps or n_
            for t in T_:
                for i0 in range(a.init0,a.init0+n_,a.chunk):
                    e_=min(a.chunk,a.init0+n_-i0)
                    if fam=='M1' or any((t,i) in OKU for i in range(i0,i0+e_)): jobs.append((fam,cond,arm,t,i0,e_))
jobs.sort(key=lambda j:-ARM[j[2]][2]*(0.5 if j[1]=='s0' else 1.0))  # longest first (greedy balance)
for fam,cond,arm,t,i0,eps in jobs:
    pol,ar,wt=ARM[arm]; wt*=(0.5 if cond=='s0' else 1.0)
    cand=[w for w in W if w[1]==1] if arm=='PI0' else W  # PI0 clients: client 1 of each GPU (one pi0.5 server per GPU)
    g,k=min(cand,key=lambda w:load[w]); load[(g,k)]+=wt
    rp=f'--rport {10400+10*g} ' if arm=='PI0' else f'--rport {9900+10*g+k} ' if arm=='TV' else ''
    J.append(f"W {g} {k} {pol} --task {t} --eps {eps} --seed {a.seed_base+100*t+i0} --init0 {i0} --E 8 --nfe 4 {ar} {FAM[fam]} {COND[cond][0]} {rp}--wallcap 1200 --trace 1 --mtrace 1 --dev cuda:{g} --out {a.out_dir}/{fam}_{cond}_{arm}_t{t}_i{i0}.json")
open(a.out,'w').write('\n'.join(J)+'\n'); print(len(J),'jobs',sum(1 for j in jobs for i in range(j[4],j[4]+j[5]) if j[0]=='M1' or (j[3],i) in OKU),'episodes ->',a.out,'| worker load (relative)',sorted(round(x,1) for x in load.values()))
