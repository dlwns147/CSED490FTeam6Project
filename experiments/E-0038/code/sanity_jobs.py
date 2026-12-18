# E-0038 sanity job list (OURS only, no servers). Usage: sanity_jobs.py OUT.jobs --out-dir DIR [--gpus 0,1,2,3] [--k 3]
# Seeds disjoint from the run: M1 init 10+ (run 0-9), M2 init 20+ (run 0-19), seed 13000+100*task (run 12000+100*task+init).  (a) M1 / M2 moving, (b) the same seeds at v = 0 and plain static LIBERO,
# (c-held) M1 moving with --m_test held, (d) M2 moving with --m_test hold24, and the same at v = 0 (closing-transient baseline).
import argparse,json,math
p=argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('--out-dir',required=True); p.add_argument('--gpus',default='0,1,2,3'); p.add_argument('--k',type=int,default=3)
p.add_argument('--ranges',default='/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/results/m1_ranges.json'); a=p.parse_args()
RG=json.load(open(a.ranges)); DROP=set(RG['dropped']); T1=[t for t in range(10) if t not in DROP]
OURS='--policy sp --ckpt t2_ours_para_t.pt --suite libero_spatial --E 8 --nfe 4 --d 2 --dauto 1 --dd_mix 0.07 --mode async --wallcap 1200 --trace 1 --mtrace 1'
M1=f'--m1 1 --m1_ranges {a.ranges} --tau 1'; M2='--m2 1 --amp 10 --tau 1 --m2_on table'
J=[]
e1=math.ceil(20/len(T1))
for t in T1:
    J.append((f'{M1} --v 10','a_M1',t,e1,10)); J.append((f'{M1} --v 0','b_M1s0',t,e1,10)); J.append((f'{M1} --v 10 --m_test held','c_M1held',t,1,30))
    J.append(('','b_static',t,e1,10))
for t in (0,1,2,6,8):  # M2 panel tasks
    J.append((f'{M2} --v 10','a_M2',t,4,20)); J.append((f'{M2} --v 0','b_M2s0',t,4,20)); J.append(('','b_staticM2',t,4,20)); J.append((f'{M2} --v 10 --m_test hold24','d_M2hold',t,6,30)); J.append((f'{M2} --v 0 --m_test hold24','d_M2hold0',t,6,30))
G=[int(x) for x in a.gpus.split(',')]; W=[(g,k) for g in G for k in range(1,a.k+1)]; load={w:0 for w in W}; L=[]
for fl,nm,t,eps,i0 in sorted(J,key=lambda j:-j[3]):
    g,k=min(W,key=lambda w:load[w]); load[(g,k)]+=eps*(0.4 if 'hold' in fl or nm.startswith('b_static') else 1)
    L.append(f"W {g} {k} {OURS} --task {t} --eps {eps} --seed {13000+100*t} --init0 {i0} {fl} --dev cuda:{g} --out {a.out_dir}/{nm}_t{t}.json")
open(a.out,'w').write('\n'.join(L)+'\n'); print(len(L),'jobs')
