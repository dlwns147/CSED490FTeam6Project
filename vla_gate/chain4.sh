#!/bin/bash
S=/SSD/dl_imp_vla; G=/NAS/SJ/POSTECH/dl_imp/project/vla_gate; . $S/renv.sh; unset CUDA_VISIBLE_DEVICES; cd /tmp; rm -f $S/chain4.done
$S/env/bin/python -W ignore $G/embed_sp.py > $S/embed_sp.log 2>&1
$S/env/bin/python -W ignore $G/train_sp.py > $S/train_sp.log 2>&1
for su in spatial object; do for t in 0 1 2 3 4 5 6 7 8 9; do
  $S/env/bin/python -W ignore $G/eval_sp.py --suite libero_$su --task $t --out $S/res/${su}_SP_l1_t$t.json > $S/res/${su}_SP_l1_t$t.log 2>&1 &
done; wait; done
date > $S/chain4.done
