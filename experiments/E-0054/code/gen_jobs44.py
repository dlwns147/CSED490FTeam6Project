# 105 E-0032 Plus cells, C head (t2_E32_C.pt), same flags as E-0032 eval (seed 5000, init0 0, 1 ep) + --ptrace. GPUs 0-3 round robin.
import sys
W='/SSD/dl_imp_vla/work/E-0044'; ids=open('experiments/E-0032/code/eval_plus_ids.txt').read().split(); G=[0,1,2,3]
L=[f'--policy sp --ckpt t2_E32_C.pt --suite libero_10 --v 0 --E 8 --d 2 --mode async --nfe 4 --task {t} --eps 1 --seed 5000 --init0 0 --dev cuda:{G[i%4]} --trace 1 --ptrace {W}/out/C/e_p{t}.pt.json.gz --out {W}/out/C/e_p{t}.json' for i,t in enumerate(ids)]
open('experiments/E-0044/code/native.jobs','w').write('\n'.join(L)+'\n'); print(len(L))
