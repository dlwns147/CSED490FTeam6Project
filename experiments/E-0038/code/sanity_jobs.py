# E-0038 exec_3 sanity job list, M2 only (OURS, no servers; M1 code path unchanged since exec_1 except logging). Usage: sanity_jobs.py OUT.jobs --out-dir DIR
# Panel-disjoint: inits 24-29 (panel 0-19), seed 16000+100*task+init (panel 13000+). (a) moving, (b) the same units at v = 0 and plain static LIBERO;
# (d1), (d2) are read from the same episodes (sanity.py). The runner skips units with a belt range < 5 cm.
import argparse,json,math
p=argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('--out-dir',required=True); p.add_argument('--gpus',default='0,1,2,3'); p.add_argument('--k',type=int,default=3)
p.add_argument('--ranges2',default='/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/results/m2_ranges.json'); p.add_argument('--ranges',default='/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/results/m1_ranges.json'); a=p.parse_args()
OURS='--policy sp --ckpt t2_ours_para_t.pt --suite libero_spatial --E 8 --nfe 4 --d 2 --dauto 1 --dd_mix 0.07 --mode async --wallcap 1200 --trace 1 --mtrace 1'
M2=f'--m2 1 --m2_ranges {a.ranges2} --tau 1 --m2_on table'; J=[]
for t in (0,1,2,6,8):
    J.append((f'{M2} --v 10','a_M2',t,6,24)); J.append((f'{M2} --v 0','b_M2s0',t,6,24)); J.append(('','b_staticM2',t,6,24))
G=[int(x) for x in a.gpus.split(',')]; W=[(g,k) for g in G for k in range(1,a.k+1)]; load={w:0 for w in W}; L=[]
for fl,nm,t,eps,i0 in sorted(J,key=lambda j:-j[3]):
    g,k=min(W,key=lambda w:load[w]); load[(g,k)]+=eps*(0.4 if 'hold' in fl or nm.startswith('b_static') else 1)
    L.append(f"W {g} {k} {OURS} --task {t} --eps {eps} --seed {16000+100*t+i0} --init0 {i0} {fl} --dev cuda:{g} --out {a.out_dir}/{nm}_t{t}.json")
open(a.out,'w').write('\n'.join(L)+'\n'); print(len(L),'jobs')
