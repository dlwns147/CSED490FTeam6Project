#!/bin/bash
# E-0009 (2026-12-02): P-DOSE heads refit with --hist_fix 1; P-REACH
P=/NAS/SJ/POSTECH/dl_imp/project; L=/SSD/dl_imp_vla/turbo_ft; cd $P/baselines
tr(){ /SSD/dl_imp_vla/env/bin/python train_t2.py --feat ours --suite object --tk_filter 0 --task_text_raw 1 --task_text $L/bcall2_text.json --no_demo 1 --init_ckpt t2_obj_dagger3bcall.pt --file_balance 1 --early_w 8,0.5 --hist_fix 1 --iters 4000 --seed $2 --dagger "$L/dagger_obj_$1/*.npz" --out t2_obj_hf_$3.pt --dev cuda:$4 > $L/t2_obj_hf_$3.log 2>&1; }
tr r1x2 0 r1_s0 0 & tr r1x2 1 r1_s1 1 & tr r1x2 2 r1_s2 2 & tr unp2 0 unp_s0 3 & wait
tr unp2 1 unp_s1 0 & tr unp2 2 unp_s2 1 & tr ncon2 0 ncon_s0 2 & wait
cd /tmp; for s in 0 1 2; do /SSD/dl_imp_vla/env/bin/python $P/rt_gate/analysis/p_reach.py /SSD/dl_imp_vla/rt/g345 t2_obj_dagger3bcall.pt,t2_obj_hf_r1_s$s.pt,t2_obj_hf_unp_s$s.pt /SSD/dl_imp_vla/rt/g353 > /SSD/dl_imp_vla/rt/g362_reach_s$s.txt 2>&1; done
/SSD/dl_imp_vla/env/bin/python $P/rt_gate/analysis/p_reach.py /SSD/dl_imp_vla/rt/g345 t2_obj_dagger3bcall.pt,t2_obj_hf_unp_s0.pt,t2_obj_hf_ncon_s0.pt /SSD/dl_imp_vla/rt/g353 > /SSD/dl_imp_vla/rt/g362_reach_ncon.txt 2>&1
date > /SSD/dl_imp_vla/rt/g362.done
