# probe p1 job list: F3 v10, tasks 0-9 x inits 40-43, arms E8/RC consecutive on the same worker. Usage: gen_probe_p1.py OUT.jobs --out-dir DIR
import sys
out,od=sys.argv[1],sys.argv[3]
POL='--policy sp --suite libero_spatial --ckpt t2_ours_para_t.pt'; AR='--d 2 --dauto 1 --dd_mix 0.07 --mode async --E 8 --nfe 4'
F3='--recbelt 1 --belt rand --v 10 --amp 10 --rel 0.03'
W=[(g,k) for g in range(4) for k in (1,2)]; J=[]
for t in range(10):
    g,k=W[t%8]
    for arm in (['E8','RC'] if t%2==0 else ['RC','E8']):
        J.append(f"W {g} {k} {POL} --task {t} --eps 4 --seed {8000+100*t} --init0 40 {AR} {F3} --rc {int(arm=='RC')} --wallcap 1200 --trace 1 --dev cuda:{g} --out {od}/F3_{arm}_t{t}_c0.json")
open(out,'w').write('\n'.join(J)+'\n'); print(len(J))
