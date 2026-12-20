#!/bin/bash
# gs09 container: LIBERO-PRO Goal (goal_object, goal_lan) with the target sliding at 10 cm/s, ours vs TurboVLA on GPUs with the Pi's decision times (ours 50 ms async, TurboVLA 1.2 s sync), rounds 0-2, as the main table.
# Goal was left out of the main plan (12-19) with no recorded reason; added 2026-12-20 (user asked why it was not measured). Tasks 0 (open the drawer) and 7 (turn on the stove) have no object to slide and are skipped, as in the proposal's Goal run (g210): 8 tasks x 2 kinds x 3 rounds = 48 starts per policy.
# Ours: t2_goal_dagger2.pt, the Goal head of the proposal's board run (78/120); no LIBERO-PRO-trained Goal head like the Object / LIBERO-10 ones exists. usage: run_goal_gpu.sh [smoke]
W=/SSD/dl_imp_vla/work/mainmv; O=$W/goal; mkdir -p $O; cd $W; export W P4_NODRAW=1; N=0; SV=(); trap 'kill "${SV[@]}" 2>/dev/null' EXIT
for i in 0 1 2 3; do (. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; cd /tmp; exec /SSD/dl_imp_vla/env/bin/python /NAS/SJ/POSTECH/dl_imp/project/baselines/serve_turbovla2.py $((9970+i)) cuda:$((4+i)) 0 > $W/tv$i.log 2>&1) & SV+=($!); done
for i in 0 1 2 3; do until grep -q ready $W/tv$i.log; do sleep 2; kill -0 ${SV[$i]} || { echo "STOP: TurboVLA server $i"; exit 8; }; done; python3 $W/mux.py $((9980+i)) $((9970+i)) pickle > $W/mux$i.log 2>&1 & SV+=($!); done; sleep 2
: > goal.jobs; for r in 0 1 2; do for k in object lan; do for t in 1 2 3 4 5 6 8 9; do N=$((N+1)); x=""; [ $k = lan ] && x="--desc_from_bddl 1"; g=$((4+N%4))
 C="--suite libero_goal_$k --belt rand --v 10 --rel 0.03 --grel 0.06 --task $t --eps 1 --seed $((5000+r)) --init0 $r $x --out $O"; n=goal_${k}_t${t}_r$r.json
 echo "--policy sp --ckpt t2_goal_dagger2.pt --dev cuda:$g --E 8 --d 1 --mode async --nfe 4 $C/ours_$n" >> goal.jobs
 echo "--policy remote --rport $((9980+N%4)) --dev cuda:$g --E 12 --d 24 --mode sync $C/turbo_$n" >> goal.jobs; done; done; done
echo "jobs $(wc -l < goal.jobs)"; [ "$1" = smoke ] && { grep -E "_t1_r0.json" goal.jobs > s.jobs; mv s.jobs goal.jobs; cat goal.jobs; }
xargs -P 30 -L 1 bash -c 'for a; do o=$a; done; [ -s $o ] && exit; export XDG_RUNTIME_DIR=$(mktemp -d /tmp/xdg-dl-XXXX); s=$(date +%s); bash $W/fast_run.sh "$@" > ${o%json}log 2>&1 < /dev/null; rm -rf $XDG_RUNTIME_DIR; echo "$(date +%H:%M) $([ -s $o ] && echo ok || echo FAILED) ${o#$W/} $(( $(date +%s)-s ))s"' _ < goal.jobs; echo "GOAL DONE"
