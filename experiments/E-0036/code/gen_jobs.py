# E-0036 job list. Usage: gen_jobs.py OUT.jobs --out-dir DIR [--smoke]
# Registered grid: F3 v10 tasks 0-9 x inits 0-19 (200 cells), F2 d8t tasks 0-9 x inits 5-14 (100), static LIBERO-Spatial tasks 0-9 x inits 0-9 (100), each cell under both arms.
# A job = (family, task, chunk of 5 inits) x arm; the two arms of a chunk are consecutive lines on the SAME worker (same GPU, same host), order alternating with parity. Same --seed / --init0 in both arms.
import argparse
p=argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('--out-dir',required=True); p.add_argument('--smoke',action='store_true'); a=p.parse_args()
POL='--policy sp --suite libero_spatial --ckpt t2_ours_para_t.pt'; AR='--d 2 --dauto 1 --dd_mix 0.07 --mode async --E 8 --nfe 4'
FAM={'F3':dict(extra='--recbelt 1 --belt rand --v 10 --amp 10 --rel 0.03',i0s=[0,5,10,15],cap=1200),
     'F2':dict(extra='--f2 8,8 --tstar 26',i0s=[5,10],cap=1200),
     'static':dict(extra='',i0s=[0,5],cap=220)}
W=[(g,k) for g in (0,1,2,3) for k in (1,2)]; load={w:0 for w in W}; J=[]; n=0
for fam,F in FAM.items():
    for t in range(10):
        for c,i0 in enumerate(F['i0s']):
            if a.smoke: continue
            w=min(W,key=lambda w:load[w]); load[w]+=2; g,k=w
            order=['E8','RC'] if (t+c)%2==0 else ['RC','E8']
            for arm in order:
                o=f"{a.out_dir}/{fam}_{arm}_t{t}_c{c}"
                J.append(f"W {g} {k} {POL} --task {t} --eps 5 --seed {8000+100*t} --init0 {i0} {AR} {F['extra']} --rc {int(arm=='RC')} --wallcap {F['cap']} --trace 1 --dev cuda:{g} --out {o}.json")
open(a.out,'w').write('\n'.join(J)+'\n'); print(len(J),'runs ->',a.out)
