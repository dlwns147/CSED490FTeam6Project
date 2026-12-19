#!/bin/bash
# gs09 container, after run_all_gpu.sh: the same LIBERO-PRO scenes (object, lan) with the target still, at 5 and at 15 cm/s (10 cm/s is gpu/), each policy at its Pi decision time.
# ours (50 ms) and TurboVLA (1.2 s): rounds 0-1, 120 starts per speed; SmolVLA (30.3 s): round 0, 60 starts per speed. Question: does the gap grow with the speed, i.e. is it the reaction time?
W=/SSD/dl_imp_vla/work/mainmv; cd $W; export W P4_NODRAW=1; SV=(); trap 'kill "${SV[@]}" 2>/dev/null' EXIT; until grep -q "ALL DONE" gpu.log; do sleep 5; done; sleep 5
for i in 0 1 2 3; do (. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; cd /tmp; exec /SSD/dl_imp_vla/env/bin/python /NAS/SJ/POSTECH/dl_imp/project/baselines/serve_turbovla2.py $((9970+i)) cuda:$((4+i)) 0 > $W/tv$i.log 2>&1) & SV+=($!); done; sleep 5
for i in 0 1 2 3; do until grep -q ready $W/tv$i.log; do sleep 2; kill -0 ${SV[$i]} || { echo "STOP: TurboVLA server $i"; exit 8; }; done; python3 $W/mux.py $((9980+i)) $((9970+i)) pickle > $W/mux$i.log 2>&1 & SV+=($!); done; sleep 2
for v in 0 5 15; do mkdir -p $W/v$v; done
for r in 0 1; do for v in 0 5 15; do (grep -E "_(object|lan)_t._r$r.json" gpu_a.jobs | grep -v gpu100; [ $r = 0 ] && sed -n 's#smolgpu/#gpu/#p' smolgpu.jobs | grep -E "_(object|lan)_t._r0.json") | sed "s#--v 10 #--v $v #; s#$W/gpu/#$W/v$v/#"; done; done > speed.jobs
xargs -P 34 -L 1 bash -c 'for a; do o=$a; done; [ -s $o ] && exit; export XDG_RUNTIME_DIR=$(mktemp -d /tmp/xdg-sp-XXXX); s=$(date +%s); bash $W/fast_run.sh "$@" > ${o%json}log 2>&1 < /dev/null; rm -rf $XDG_RUNTIME_DIR; echo "$(date +%H:%M) $([ -s $o ] && echo ok || echo FAILED) ${o#$W/} $(( $(date +%s)-s ))s"' _ < speed.jobs; echo "SPEED DONE"
