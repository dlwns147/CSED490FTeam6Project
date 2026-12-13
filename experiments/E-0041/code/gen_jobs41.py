# E-0041 job lists: "g args" lines. full: 10 tasks x 2 chunks (init 20-29, 34-43), seed 8000+100*task (ep index = init state, as E-0035), F3 v10 flags of E-0035, N = t2_ours_E35_N.pt, arms bc after a.
# smoke: tasks 0,5,6,7 x init 20-22 (one lane per GPU 4-7).
import sys
smoke=len(sys.argv)>1 and sys.argv[1]=='smoke'; out='/SSD/dl_imp_vla/work/E-0041/'+('smoke' if smoke else 'out')
J=[]; k=0
for t in ([0,5,6,7] if smoke else range(10)):
    for i0 in ([20] if smoke else [20,34]):
        g=4+(len(J)%4); eps=3 if smoke else 10
        J.append(f"{g} --policy sp --suite libero_spatial --ckpt t2_ours_E35_N.pt --task {t} --eps {eps} --seed {8000+100*t} --init0 {i0} --E 8 --nfe 4 --d 2 --dauto 1 --dd_mix 0.07 --mode async --recbelt 1 --belt rand --v 10 --amp 10 --rel 0.03 --wallcap 1200 --trace 1 --arms bc --tport {10400+10*g+1} --dev cuda:{g} --out {out}/t{t}_i{i0}.json")
open('jobs_smoke.txt' if smoke else 'jobs_full.txt','w').write('\n'.join(J)+'\n'); print(len(J))
