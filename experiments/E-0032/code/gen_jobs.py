# E-0032 job-list generator. Usage: gen_jobs.py KIND OUT.jobs [--ckpt NAME] [--gpus 4,5,6,7] [--port0 10950] [--nplus N] [--K 120,240,360] [--fails fails.json]
# Paths are as seen inside the dlimp container / singularity image (/SSD/dl_imp_vla). One line = one rt_eval_exp.py call (rt_run_plus.sh).
import argparse,json,os,re
p=argparse.ArgumentParser(); p.add_argument('kind',choices=['eval','collect','recover']); p.add_argument('out'); p.add_argument('--ckpt',default='t2_l10_dagger3bcall.pt'); p.add_argument('--tag',default='base')
p.add_argument('--gpus',default='4,5,6,7'); p.add_argument('--port0',type=int,default=10950); p.add_argument('--nplus',type=int,default=140); p.add_argument('--nstd',type=int,default=10)
p.add_argument('--K',default='120,240,360'); p.add_argument('--fails',default=''); p.add_argument('--W',default='/SSD/dl_imp_vla/work/E-0032'); p.add_argument('--only',default='')
a=p.parse_args(); here=os.path.dirname(os.path.abspath(__file__)); G=[int(x) for x in a.gpus.split(',')]
EV=[int(x) for x in open(os.path.join(here,'eval_plus_ids.txt')).read().split()]; TR=[int(x) for x in open(os.path.join(here,'train_plus_ids.txt')).read().split()]
only=a.only or None
base='--policy sp --ckpt %s --suite libero_10 --v 0 --E 8 --d 2 --mode async --nfe 4'
L=[]
def add(s): L.append(s)
if a.kind=='eval':   # 105 LIBERO-Plus cells (seed 5000, init 0, 1 ep) + LIBERO-10 standard inits 0-19 of tasks 0-9
    cells=[('p%d'%t,t,1,0) for t in EV]+[('s%d'%t,t,20,0) for t in range(10)]
    for i,(nm,t,e,i0) in enumerate(cells):
        if only is not None and nm not in a.only.split(','): continue
        o=f'{a.W}/eval/{a.tag}/e_{nm}'; g=G[i%len(G)]
        add(f'{base%a.ckpt} --task {t} --eps {e} --seed 5000 --init0 {i0} --dev cuda:{g} --trace 1 --out {o}.json')
else:   # training inits only: LIBERO-Plus training ids (disjoint from the 105 eval ids) x 2 eps, and standard inits 20-29 of tasks 0-9
    assert not set(TR)&set(EV)
    if a.kind=='collect':
        cells=[(t,2,0,600000+t) for t in TR[:a.nplus]]+[(t,10,20,610000+t) for t in range(a.nstd and 10)]
        for i,(t,e,i0,sd) in enumerate(cells):
            o=f'{a.W}/new/{a.tag}/c_t{t}_i{i0}'; g=G[i%len(G)]; port=a.port0+G.index(g)
            add(f'{base%a.ckpt} --task {t} --eps {e} --seed {sd} --init0 {i0} --dev cuda:{g} --rec {o}.npz --label_rport {port} --trace 1 --out {o}.json')
    else:   # replay each collection job that has a failure, teacher takes over at step K (same seed -> same student prefix)
        fl=json.load(open(a.fails)); i=0   # {"t:i0": seed_and_eps...}: list of [task,eps,init0,seed]
        for (t,e,i0,sd) in fl:
            for K in a.K.split(','):
                o=f'{a.W}/new/{a.tag}/r_t{t}_i{i0}_K{K}'; g=G[i%len(G)]; port=a.port0+G.index(g); i+=1
                add(f'{base%a.ckpt} --task {t} --eps {e} --seed {sd} --init0 {i0} --dev cuda:{g} --rec {o}.npz --label_rport {port} --takeover {K},{K} --trace 1 --out {o}.json')
open(a.out,'w').write('\n'.join(L)+'\n'); print(len(L),'jobs ->',a.out)
