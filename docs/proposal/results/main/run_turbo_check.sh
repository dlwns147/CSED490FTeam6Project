#!/bin/bash
# gs09 container: why does TurboVLA succeed less on the real Pi (81 of 180) than on the GPU at 1.2 s (92; only Pi 8, only GPU 21)? Same 180 starts (object, lan; rounds 0-2; 10 cm/s).
# rep: the GPU run again, unchanged (run-to-run spread). d25: GPU with delay 25 (the Pi applied 24 in 57% and 25 in 43% of decisions). cpu: the policy in torch fp32 on the CPU, delay 24 (the Pi path: CPU pre-processing + ONNX, which matches torch fp32 to 1e-6).
# Written before any result (2026-12-20): delay as the cause -> d25 well below rep; numerics / device as the cause -> cpu near 81 and rep near 92; neither -> all three near 92 and the Pi drop stays unexplained. usage: run_turbo_check.sh [smoke]
W=/SSD/dl_imp_vla/work/mainmv; cd $W; export W P4_NODRAW=1; SV=(); trap 'kill "${SV[@]}" 2>/dev/null' EXIT
for i in 0 1 2 3; do (. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; cd /tmp; exec /SSD/dl_imp_vla/env/bin/python /NAS/SJ/POSTECH/dl_imp/project/baselines/serve_turbovla2.py $((9970+i)) cuda:$((4+i)) 0 > $W/tv$i.log 2>&1) & SV+=($!)
 (. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export OMP_NUM_THREADS=8 MKL_NUM_THREADS=8; cd /tmp; exec /SSD/dl_imp_vla/env/bin/python /NAS/SJ/POSTECH/dl_imp/project/baselines/serve_turbovla2.py $((9950+i)) cpu 0 > $W/tc$i.log 2>&1) & SV+=($!); done; sleep 5
for i in 0 1 2 3; do until grep -q ready $W/tv$i.log && grep -q ready $W/tc$i.log; do sleep 2; kill -0 ${SV[$((2*i))]} ${SV[$((2*i+1))]} || { echo "STOP: TurboVLA server $i"; exit 8; }; done
 python3 $W/mux.py $((9980+i)) $((9970+i)) pickle > $W/mux$i.log 2>&1 & SV+=($!); python3 $W/mux.py $((9940+i)) $((9950+i)) pickle > $W/muxc$i.log 2>&1 & SV+=($!); done; sleep 2
mkdir -p $W/tchk; J=$(grep "/turbo_" gpu_a.jobs | grep -v gpu100 | grep -v _swap_ | sed "s#$W/gpu/turbo_#$W/tchk/X_#")
{ sed "s#/X_#/rep_#" <<< "$J"; sed "s#--d 24 #--d 25 #; s#/X_#/d25_#" <<< "$J"; sed -E "s#--rport 998([0-3])#--rport 994\1#; s#/X_#/cpu_#" <<< "$J"; } > tchk.jobs
echo "jobs $(wc -l < tchk.jobs)"; [ "$1" = smoke ] && { grep -E "_spatial_object_t0_r0.json" tchk.jobs > s.jobs; mv s.jobs tchk.jobs; cat tchk.jobs; }
xargs -P 30 -L 1 bash -c 'for a; do o=$a; done; [ -s $o ] && exit; export XDG_RUNTIME_DIR=$(mktemp -d /tmp/xdg-dl-XXXX); s=$(date +%s); bash $W/fast_run.sh "$@" > ${o%json}log 2>&1 < /dev/null; rm -rf $XDG_RUNTIME_DIR; echo "$(date +%H:%M) $([ -s $o ] && echo ok || echo FAILED) ${o#$W/} $(( $(date +%s)-s ))s"' _ < tchk.jobs; echo "TCHK DONE"
