# E-0035 job lists. Usage: gen_jobs.py {collect|eval|reg} OUT.jobs --out-dir DIR [--smoke] [--ckpts base,N]
# collect: student t2_ours_para_t on F2 d8t / F3 v10, TRAINING seeds (init 20-39, seed 9000+100*task; E-0034 stage S used init 5-14, seed 8000+100*task), pi0.5 teacher labels (--label_rport, 10500+g) at every step, rec npz per job of 5 episodes; 4 jobs per (family, task) = init 20-39 (20 episodes; 400 in total); labels only at decision points (--lab_dec 1).
# eval (N only; base runs on Slurm in call 3 with the same call shapes): F3 v10 init 0-19 (20 eps/task), F2 d8t init 5-14, seed 8000+100*task.
# reg: static LIBERO-Spatial, 10 tasks x 10 inits (init0 0), base vs N, same student settings, no perturbation.
import argparse
p=argparse.ArgumentParser(); p.add_argument('mode'); p.add_argument('out'); p.add_argument('--out-dir',required=True); p.add_argument('--smoke',action='store_true'); p.add_argument('--ckpts',default='N:t2_ours_E35_N.pt'); a=p.parse_args()
POL='--policy sp --suite libero_spatial'; AR='--d 2 --dauto 1 --dd_mix 0.07 --mode async'
SET={'F2_d8t':'--f2 8,8 --tstar 26','F3_v10':'--recbelt 1 --belt rand --v 10 --amp 10 --rel 0.03'}
W=[(g,k) for g in (4,5,6,7) for k in (1,2)]; load={w:0 for w in W}; J=[]
def add(args,out):
    g,k=min(W,key=lambda w:load[w]); load[(g,k)]+=1
    return f"W {g} {k} {args.replace('@G',str(g))} --dev cuda:{g} --out {out}"
if a.mode=='collect':
    tasks=[0,1,2,3] if a.smoke else range(10)
    for fs in SET:
        for t in tasks:
            fam,sn=fs.split('_',1)
            for c in ([0] if a.smoke else range(4)):
                eps=1 if a.smoke else 5; i0=20+5*c
                o=f'{a.out_dir}/{fam}_{sn}_t{t}_c{c}'
                J.append(add(f"{POL} --ckpt t2_ours_para_t.pt --task {t} --eps {eps} --seed {9000+100*t} --init0 {i0} --E 8 --nfe 4 {AR} {SET[fs]} --label_rport 10500+@G --lab_dec 1 --wallcap 1200 --trace 1 --rec {o}.npz",o+'.json'))
    J=[l.replace('10500+4','10504').replace('10500+5','10505').replace('10500+6','10506').replace('10500+7','10507') for l in J]
else:
    arms=dict(x.split(':') for x in a.ckpts.split(',')); tasks=[0] if a.smoke else range(10)
    sets=SET if a.mode=='eval' else {'S_static':''}
    for fs in sets:
        for arm,ck in arms.items():
            for t in tasks:
                fam,sn=fs.split('_',1); pre='REG' if a.mode=='reg' else fam
                eps=2 if a.smoke else (20 if fam=='F3' else 10)   # F3: init 0-19 (prereg rev 1; same call shape as call 3's base shards); F2: init 5-14; static: init 0-9
                J.append(add(f"{POL} --ckpt {ck} --task {t} --eps {eps} --seed {8000+100*t} --init0 {5 if fam=='F2' else 0} --E 8 --nfe 4 {AR} {sets[fs]} --wallcap 1200 --trace 1",f"{a.out_dir}/{pre}_{sn}_{arm}_t{t}.json"))
open(a.out,'w').write('\n'.join(J)+'\n'); print(len(J),'jobs ->',a.out)
