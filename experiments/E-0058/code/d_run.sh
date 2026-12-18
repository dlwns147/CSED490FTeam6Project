#!/bin/bash
# Part D: pi0.5 (PI0 arm of E-0043, server on PORT) moving-plate episodes with control kept on 5 s (100 env steps) after the 3 s stay is reached.
# 12 moving (tasks 3,4,5,7 x inits 7,8,9; plate speed 10 cm/s, plate seed 590000+100*task+init) and 6 at rest (v 0). Frames of the 4 first moving episodes go to $O/frames.
# Usage: d_run.sh GPU PORT OUTDIR [QUICK=1: one episode only]
GP=$1; PORT=$2; O=$3; mkdir -p $O/frames; W=/SSD/dl_imp_vla/work/E-0058; E=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043; C=$E/code; . $C/env.sh
export E38_GL=$GP CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$W/code:$C:$PYTHONPATH
export PI_PORT=19912 PI_NAMES=/SSD/dl_imp_vla/rt/g339_names.json PI_HEAD=t2_ours_para_t_pi_full.pt E31_SEED=1 E31_PROF=1 E40_NOISE=1 E31_DET=1; cd /tmp
U=""; for t in 3 4 5 7; do for i in 7 8 9; do U="$U mov:$t:$i"; done; done; for u in 3:30 4:30 5:30 7:30 9:30 9:7; do U="$U s0:$u"; done
[ -n "$QUICK" ] && U="mov:5:7"
n=0; for u in $U; do IFS=: read c t i <<< "$u"; v=10; [ $c = s0 ] && v=0; fr=""; [ $c = mov ] && [ $n -lt 4 ] && fr="--e58_frames $O/frames"
  $PY -W ignore $W/code/rt_eval_e58.py --policy remote --rport $PORT --d 3 --mode async --E 8 --arm PI0 --cond $c --suite libero_spatial --task $t --eps 1 --m_inits $i --seed $((590000+100*t+i)) --init0 $i --nfe 4 --m1 1 --stage 1 --stay 3 --after 100 --m1_ranges $E/results/ranges.json --tau 1 --v $v --wallcap 1320 --trace 1 --mtrace 1 $fr --dev cuda:$GP --out $O/PI0_${c}_t${t}_i${i}.json > $O/PI0_${c}_t${t}_i${i}.log 2>&1 < /dev/null &
  [ $c = mov ] && n=$((n+1)); [ $(jobs -rp | wc -l) -ge 6 ] && wait -n; done; wait; echo "EXIT 0 $(date +%s)"
