#!/bin/bash
# inside dlimp: fine-tune N from t2_ours_para_t. Usage: train_N2.sh OUTNAME DEV ITERS DYNGLOB
# g377 recipe (/SSD/dl_imp_vla/rt/g377.sh): old mix dagger_r[12] + dagger_bcall_Sp + dagger_sp_para (g377 gave dagger_sp_para weight 0.5; here
# the single --group_w group is the dynamic set, weight 0.5, and every other DAgger frame shares 0.5 as in BCall's per-frame sampling), init t2_ours_para_t.pt, 8000 iters, seed 0, hist_fix 1.
# train_t2_e35.py = train_t2.py + per-row label mask (rows without a teacher label stay for the history frame, are never sampled).
L=/SSD/dl_imp_vla/turbo_ft; OUT=$1; DEV=$2; IT=$3; DYN=$4
cd /NAS/SJ/POSTECH/dl_imp/project/baselines
exec /SSD/dl_imp_vla/env/bin/python /SSD/dl_imp_vla/work/E-0035/code/train_t2_e35.py --feat ours --task_text_raw 1 --task_text $L/bcall_text_para.json --dagger "$L/dagger_r[12]/*.npz,$L/dagger_bcall_Sp/*.npz,$L/dagger_sp_para/*.npz,$DYN" --group_w "$DYN:0.5" --hist_fix 1 --init_ckpt t2_ours_para_t.pt --iters $IT --seed 0 --out $OUT --dev $DEV
