# usage: gen_p2.py OUT.jobs GPUS ARMS [cells comma list]  -> one rt_eval call per development cell and arm (E-0046 p2; dev namespace)
import sys,os,json
here=os.path.dirname(os.path.abspath(__file__)); G=[int(x) for x in sys.argv[2].split(',')]; ARMS=sys.argv[3].split(',')
D=json.load(open(here+'/dev_cells_p3.json')); V=[d['vid'] for d in D]
if len(sys.argv)>4: V=[int(x) for x in sys.argv[4].split(',')]
W='/SSD/dl_imp_vla/work/E-0046'; L=[]; i=0
for arm in ARMS:
    for v in V:
        o=f'{W}/out/{arm}/c{v}'
        L.append(f'--policy sp --ckpt t2_l10_dagger3bcall.pt --suite libero_10 --v 0 --E 8 --d 2 --mode async --nfe 4 --task {v} --eps 1 --seed 5000 --init0 0 --dev cuda:{G[i%len(G)]} --trace 1 --e46 {arm.split("_")[0]} --e46_ns dev46p3 --e46_npz {o}.npz --out {o}.json'); i+=1
open(sys.argv[1],'w').write('\n'.join(L)+'\n'); print(len(L))
