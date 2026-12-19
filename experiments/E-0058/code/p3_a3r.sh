#!/bin/bash
# p3 A.3 reverse arms (our py3.11 stack + MuJoCo 2.3.7 overlay + hardware EGL, released evaluator unchanged), one release-version group put back at a time. Tasks 0, 5, 8; inits 0-9; GPUs 4-7.
W=/SSD/dl_imp_vla/work/E-0058; O=$W/ovo; M=$W/mj237; s=$(date +%s); echo "START $s $(hostname)"; n=0
declare -A X=( [r0]="$M" [r1]="$M:$O/pil" [r2]="$M:$O/np:$O/cv:$O/scipy" [r3]="$M:$O/tt" [r4]="$M:$O/np:$O/cv:$O/scipy:$O/pil:$O/tt" )
for a in r0 r1 r2 r3 r4; do for t in 0 5 8; do
  XP="${X[$a]}" bash $W/code/rel_eval.sh $((4+n%4)) $t 10 p3_a3r_${a}_t$t bf16 > $W/rel/p3_a3r_${a}_t$t.out 2>&1 & n=$((n+1)); sleep 3
done; done
wait; e=$(date +%s); echo "EXIT 0 $e"
