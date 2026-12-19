#!/bin/bash
# gs09 container: is it the decision time? Same LIBERO-PRO starts (object, lan; rounds 0-1; 120 per cell) at 0, 5, 10, 15 cm/s, execution identical for both policies (12 actions, then wait for the next decision), only the delay changes.
# oslow: ours at TurboVLA's 1.2 s; ofast: ours at 50 ms; tfast: TurboVLA at 50 ms. The fourth cell, TurboVLA at 1.2 s, is turbo_* in v0, v5, gpu, v15.
# Written before any result (2026-12-20): if reaction time matters, both policies lose more from 50 ms to 1.2 s when the target moves (mean of 5, 10, 15) than when it is still. usage: run_delay_gpu.sh [smoke]
W=/SSD/dl_imp_vla/work/mainmv; cd $W; export W P4_NODRAW=1; SV=(); trap 'kill "${SV[@]}" 2>/dev/null' EXIT
for i in 0 1 2 3; do (. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; cd /tmp; exec /SSD/dl_imp_vla/env/bin/python /NAS/SJ/POSTECH/dl_imp/project/baselines/serve_turbovla2.py $((9970+i)) cuda:$((4+i)) 0 > $W/tv$i.log 2>&1) & SV+=($!); done; sleep 5
for i in 0 1 2 3; do until grep -q ready $W/tv$i.log; do sleep 2; kill -0 ${SV[$i]} || { echo "STOP: TurboVLA server $i"; exit 8; }; done; python3 $W/mux.py $((9980+i)) $((9970+i)) pickle > $W/mux$i.log 2>&1 & SV+=($!); done; sleep 2
for v in 0 5 10 15; do mkdir -p $W/d$v; done
for r in 0 1; do for v in 0 15 5 10; do J=$(grep -E "_(object|lan)_t._r$r.json" gpu_a.jobs | grep -v gpu100 | sed "s#--v 10 #--v $v #; s#$W/gpu/#$W/d$v/#")
 grep "/ours_" <<< "$J" | sed "s#--E 8 --d 1 --mode async#--E 12 --d 24 --mode sync#; s#/ours_#/oslow_#"
 grep "/ours_" <<< "$J" | sed "s#--E 8 --d 1 --mode async#--E 12 --d 1 --mode sync#; s#/ours_#/ofast_#"
 grep "/turbo_" <<< "$J" | sed "s#--d 24 #--d 1 #; s#/turbo_#/tfast_#"; done; done > delay.jobs
echo "jobs $(wc -l < delay.jobs)"; [ "$1" = smoke ] && { grep -E "/d15/(oslow|ofast|tfast)_object_object_t[01]_r0.json" delay.jobs > delay_smoke.jobs; mv delay_smoke.jobs delay.jobs; cat delay.jobs; }
xargs -P 34 -L 1 bash -c 'for a; do o=$a; done; [ -s $o ] && exit; export XDG_RUNTIME_DIR=$(mktemp -d /tmp/xdg-dl-XXXX); s=$(date +%s); bash $W/fast_run.sh "$@" > ${o%json}log 2>&1 < /dev/null; rm -rf $XDG_RUNTIME_DIR; echo "$(date +%H:%M) $([ -s $o ] && echo ok || echo FAILED) ${o#$W/} $(( $(date +%s)-s ))s"' _ < delay.jobs; echo "DELAY DONE"
