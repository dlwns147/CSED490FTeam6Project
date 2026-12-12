#!/bin/bash
# inside the container: train_arm2.sh ARM(C|R) GPU [ITERS] [OUT]  (call 6 fix of train_arm.sh: adds the required --out, --dev, --iters, --seed; init_ckpt with .pt)
W=/SSD/dl_imp_vla/work/E-0032; O=$W/old; X=$W/arms/$1/dagger_E32_$1; IT=${3:-8000}; OUT=${4:-t2_E32_$1.pt}; cd /NAS/SJ/POSTECH/dl_imp/project/baselines
exec /SSD/dl_imp_vla/env/bin/python train_t2.py --feat ours --suite ten --tk_filter 0 --task_text_raw 1 --task_text $O/bcall2_text.json --dagger "$O/dagger_l10_[12]/*.npz,$O/dagger_bcall_L10/*.npz,$X/*.npz" --group_w "*dagger_E32_$1/*:0.5" --early_w 8,0.5 --hist_fix 1 --init_ckpt t2_l10_dagger3bcall.pt --out $OUT --dev cuda:$2 --iters $IT --seed 0
