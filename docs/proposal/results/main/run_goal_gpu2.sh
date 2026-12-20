#!/bin/bash
# gs09 container: completes LIBERO-PRO Goal on GPUs as the main table (user 2026-12-20 "GPU 에서 Goal 다 재봐"): SmolVLA at its Pi time (606 ticks = 30.3 s, 50-step chunks, wallcap 9000) and ours at 100 ms (the main table's check row), same 48 starts as run_goal_gpu.sh (tasks 1-6, 8, 9; object, lan; rounds 0-2). GPUs 0-7 (all free at launch).
W=/SSD/dl_imp_vla/work/mainmv; O=$W/goal; cd $W; export W P4_NODRAW=1; N=0; : > goal2.jobs
for r in 0 1 2; do for k in object lan; do for t in 1 2 3 4 5 6 8 9; do N=$((N+1)); x=""; [ $k = lan ] && x="--desc_from_bddl 1"
 C="--suite libero_goal_$k --belt rand --v 10 --rel 0.03 --grel 0.06 --task $t --eps 1 --seed $((5000+r)) --init0 $r $x --out $O"; n=goal_${k}_t${t}_r$r.json
 echo "--policy smolvla --dev cuda:$((N%8)) --E 50 --d 606 --wallcap 9000 --mode sync $C/smol_$n" >> goal2.jobs
 echo "--policy sp --ckpt t2_goal_dagger2.pt --dev cuda:$((N%8)) --E 8 --d 2 --mode async --nfe 4 $C/ours100_$n" >> goal2.jobs; done; done; done
echo "jobs $(wc -l < goal2.jobs)"
xargs -P 48 -L 1 bash -c 'for a; do o=$a; done; [ -s $o ] && exit; export XDG_RUNTIME_DIR=$(mktemp -d /tmp/xdg-dl-XXXX); s=$(date +%s); bash $W/fast_run.sh "$@" > ${o%json}log 2>&1 < /dev/null; rm -rf $XDG_RUNTIME_DIR; echo "$(date +%H:%M) $([ -s $o ] && echo ok || echo FAILED) ${o#$W/} $(( $(date +%s)-s ))s"' _ < goal2.jobs; echo "GOAL2 DONE"
