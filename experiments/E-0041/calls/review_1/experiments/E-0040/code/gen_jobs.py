# E-0040 p1 jobs: 10 tasks x 4 cells, F3 v10, N (t2_ours_E35_N.pt), fresh keyed inits: init0 30-33, seed 6000+100*task (E-0034: init 5-14 seed 8000+100t; E-0035 F3: init 0-19 seed 8000+100t).
import sys
smoke=len(sys.argv)>1 and sys.argv[1]=='smoke'; out='/SSD/dl_imp_vla/work/E-0040/out'
tasks=[0] if smoke else range(10); eps=2 if smoke else 4; L=[]
for i,t in enumerate(tasks):
    g=4+i%4
    L.append(f"{g} --policy sp --suite libero_spatial --ckpt t2_ours_E35_N.pt --task {t} --eps {eps} --seed {6000+100*t} --init0 30 --E 8 --nfe 4 --d 2 --dauto 1 --dd_mix 0.07 --mode async --recbelt 1 --belt rand --v 10 --amp 10 --rel 0.03 --wallcap 1200 --trace 1 --arms bcd --tport {10400+10*g+1} --dev cuda:{g} --out {out}/{'smoke' if smoke else 'p1b'}_t{t}.json")
open('jobs_smoke.txt' if smoke else 'jobs_p1b.txt','w').write('\n'.join(L)+'\n'); print(len(L))
