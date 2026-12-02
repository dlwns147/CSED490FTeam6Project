#!/bin/bash
# P-PHASE (QUEUE 2026-12-02 02:5x, Codex round 24): pre-close loss only from the decorrelated (UNP) vs. slot-consistent (rho=1) expert stream,
# post-close only from BCall's pool (demos + original DAgger); P-MIX dose (group_w 0.5 of the DAgger half, early_w 8,0.5); 8,000 updates
P=/NAS/SJ/POSTECH/dl_imp/project; L=/SSD/dl_imp_vla/turbo_ft; cd $P/baselines
for d in r1x2:r1 unp2:unp; do s=${d%%:*}; o=${d#*:}
  /SSD/dl_imp_vla/env/bin/python train_t2.py --feat ours --suite object --task_text_raw 1 --task_text $L/bcall2_text.json --dagger "$L/dagger_obj[12]/*.npz,$L/dagger_bcall_Ob/*.npz,$L/dagger_obj_$s/*.npz" --group_w "*dagger_obj_$s/*:0.5" --early_w 8,0.5 --phase_src "*dagger_obj_$s/*" --init_ckpt t2_obj_dagger3bcall.pt --iters 8000 --seed 0 --out t2_obj_phase_$o.pt --dev cuda:$([ $o = r1 ] && echo 2 || echo 3) > $L/t2_obj_phase_$o.log 2>&1 &
done; wait
cd /tmp; /SSD/dl_imp_vla/env/bin/python $P/rt_gate/analysis/p_reach.py /SSD/dl_imp_vla/rt/g345 t2_obj_dagger3bcall.pt,t2_obj_phase_r1.pt,t2_obj_phase_unp.pt /SSD/dl_imp_vla/rt/g353 > /SSD/dl_imp_vla/rt/g361_reach.txt 2>&1
cd /SSD/dl_imp_vla/rt; mkdir -p g361 g361d; RP='/SSD/dl_imp_vla/rt_run_exp.sh "$@" > "$(echo "$@" | sed "s/.*--out //;s/json$/log/")" 2>&1'
xargs -P 10 -L 1 sh -c "$RP" _ < /SSD/dl_imp_vla/rt/g361d.jobs
xargs -P 10 -L 1 sh -c "$RP" _ < /SSD/dl_imp_vla/rt/g361.jobs
date > /SSD/dl_imp_vla/rt/g361.done
