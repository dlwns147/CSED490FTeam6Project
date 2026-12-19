#!/bin/bash
# p3 repeatability of the A.3 arms: same configuration run again (tasks 0, 5, 8; inits 0-9; hardware EGL): F1 (release env), R3 (our stack + 2.3.7 + torch 2.3.1 / transformers 4.56), R0 (our stack + 2.3.7), S (our stack 3.8.1).
W=/SSD/dl_imp_vla/work/E-0058; O=$W/ovo; s=$(date +%s); echo "START $s $(hostname)"; n=0
for t in 0 5 8; do
  GL=egl bash $W/code/p3_rel_eval.sh $((4+n%4)) $t 10 p3_rep_F1_t$t bf16 > $W/rel/p3_rep_F1_t$t.out 2>&1 & n=$((n+1)); sleep 2
  XP="$W/mj237:$O/tt" bash $W/code/rel_eval.sh $((4+n%4)) $t 10 p3_rep_R3_t$t bf16 > $W/rel/p3_rep_R3_t$t.out 2>&1 & n=$((n+1)); sleep 2
  XP="$W/mj237" bash $W/code/rel_eval.sh $((4+n%4)) $t 10 p3_rep_R0_t$t bf16 > $W/rel/p3_rep_R0_t$t.out 2>&1 & n=$((n+1)); sleep 2
  bash $W/code/rel_eval.sh $((4+n%4)) $t 10 p3_rep_S_t$t bf16 > $W/rel/p3_rep_S_t$t.out 2>&1 & n=$((n+1)); sleep 2
done; wait; echo "EXIT 0 $(date +%s)"
