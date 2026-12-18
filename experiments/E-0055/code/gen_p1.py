# usage: gen_p1.py OUT.jobs GPUS [cells comma list e.g. 100,1012]  -> one rt_eval call per LIBERO-Plus L10 cell (as E-0032 gen_jobs.py eval, base), plus --e45 1
import sys,os
here=os.path.dirname(os.path.abspath(__file__)); G=[int(x) for x in sys.argv[2].split(',')]
EV=[int(x) for x in open(here+'/eval_plus_ids.txt').read().split()]
if len(sys.argv)>3: EV=[int(x) for x in sys.argv[3].split(',')]
W='/SSD/dl_imp_vla/work/E-0045'; L=[]
for i,t in enumerate(EV):
    o=f'{W}/eval/e_p{t}'
    L.append(f'--policy sp --ckpt t2_l10_dagger3bcall.pt --suite libero_10 --v 0 --E 8 --d 2 --mode async --nfe 4 --task {t} --eps 1 --seed 5000 --init0 0 --dev cuda:{G[i%len(G)]} --trace 1 --e45 1 --out {o}.json')
open(sys.argv[1],'w').write('\n'.join(L)+'\n'); print(len(L))
