# E-0035 call 3: BASE-arm job lists for Slurm. Usage: slurm_base_gen.py OUTDIR [--smoke]
# Same flags as gen_jobs.py eval/reg (base = t2_ours_para_t.pt); F3 v10 uses init 0-19 (prereg rev 1), F2 d8t init 5-14 (E-0034 stage S), static init 0-9.
# One line per (set, task) = args after rt_eval_e35.py. Written to OUTDIR/shardK.jobs (K=0..3, balanced by episodes).
import sys,os
od=sys.argv[1]; smoke='--smoke' in sys.argv
POL='--policy sp --suite libero_spatial --ckpt t2_ours_para_t.pt'; AR='--d 2 --dauto 1 --dd_mix 0.07 --mode async --E 8 --nfe 4'
SET=[('F3_v10','--recbelt 1 --belt rand --v 10 --amp 10 --rel 0.03',0,20),('F2_d8t','--f2 8,8 --tstar 26',5,10),('REG_static','',0,10)]
J=[]; W_={'F3_v10':2.7,'F2_d8t':0.7,'REG_static':0.2}; NS=1 if smoke else 12
for pre,extra,i0,n in SET:
    for t in ([0] if smoke else range(10)):
        o=f'/SSD/dl_imp_vla/work/E-0035/{os.path.basename(od)}/{pre}_base_t{t}.json'
        J.append((W_[pre],f"{POL} --task {t} --eps {2 if smoke else n} --seed {8000+100*t} --init0 {i0} {AR} {extra} --wallcap 1200 --trace 1 --dev cuda:0 --out {o}"))
    if smoke: break
S=[[] for _ in range(NS)]; L=[0]*NS
for n,l in sorted(J,key=lambda x:-x[0]):
    k=L.index(min(L)); S[k].append(l); L[k]+=n
os.makedirs(od,exist_ok=True)
for k in range(NS): open(f'{od}/shard{k}.jobs','w').write('\n'.join(S[k])+'\n')
print(L)
