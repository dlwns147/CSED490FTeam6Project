# E-0033 job-list generator (paths as seen inside the dlimp container). Usage: gen_jobs.py OUT.jobs --out-dir DIR [--set first|second|all] [--tasks 0-9] [--eps 5] [--gpus 4,5,6,7]
# One line = one rt_eval_e33.py call = one family x setting x arm x task (eps episodes, init states 0..eps-1, seed 7000+100*task: same scenes and noise for every arm).
import argparse
p=argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('--out-dir',required=True); p.add_argument('--set',default='first'); p.add_argument('--tasks',default='0-9'); p.add_argument('--eps',type=int,default=5)
p.add_argument('--gpus',default='4,5,6,7'); p.add_argument('--arms',default='L0,L1,L2,SAT'); p.add_argument('--fams',default='F1,F2,F3,F4'); a=p.parse_args()
lo,hi=[int(x) for x in a.tasks.split('-')]; G=[int(x) for x in a.gpus.split(',')]
ARM={'L0':'--d 2 --dauto 1 --dd_mix 0.07 --mode async',   # board-like: delay 1 step (93%) or 2 (7%), E-0031 fast-chain distribution
     'L1':'--d 7 --mode async',                            # 0.35 s
     'L2':'--d 24 --mode async --from_start 1',            # 1.2 s, async: the arm keeps running the old plan until it ends, then holds; a plan (24 steps old, longer than the 16-step chunk) is executed from its first action when it arrives (time-aligned execution would find every action expired)
     'SAT':'--d 24 --mode sync'}                           # 1.2 s stop-and-think (arm holds still while the plan is computed)
# family -> list of (setting name, suite, ckpt, extra args); first setting listed first
FAM={'F1':[('v15','libero_spatial','t2_ours_dagger3bcall.pt','--belt rand --v 15 --amp 10 --rel 0.03'),('v25','libero_spatial','t2_ours_dagger3bcall.pt','--belt rand --v 25 --amp 10 --rel 0.03')],
     'F2':[('d5-10','libero_spatial','t2_ours_dagger3bcall.pt','--f2 5,10')],
     'F3':[('v10','libero_spatial','t2_ours_dagger3bcall.pt','--recbelt 1 --belt rand --v 10 --amp 10 --rel 0.03'),('v20','libero_spatial','t2_ours_dagger3bcall.pt','--recbelt 1 --belt rand --v 20 --amp 10 --rel 0.03')],
     'F4':[('sw1','libero_object','t2_obj_dagger3bcall.pt','--f4 1')]}
J=[]
for f in a.fams.split(','):
    for si,(sn,suite,ck,ex) in enumerate(FAM[f]):
        if a.set=='first' and si>0: continue
        if a.set=='second' and si==0: continue
        for arm in a.arms.split(','):
            for t in range(lo,hi+1):
                g=G[len(J)%len(G)]
                J.append(f'--policy sp --ckpt {ck} --suite {suite} --task {t} --eps {a.eps} --seed {7000+100*t} --init0 0 --E 8 --nfe 4 {ARM[arm]} {ex} --trace 1 --dev cuda:{g} --out {a.out_dir}/{f}_{sn}_{arm}_t{t}.json')
open(a.out,'w').write('\n'.join(J)+'\n'); print(len(J),'jobs ->',a.out)
