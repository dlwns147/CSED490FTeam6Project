#!/bin/bash
# gs09 container: LIBERO-PRO with the target sliding at 10 cm/s, all three policies computed on GPUs with the Pi's measured decision time as the delay, three rounds (270 starts each).
# ours: fixed 1 tick (50 ms; Pi median 46 ms, 22% of decisions above 50 ms) in gpu/, and fixed 2 ticks (100 ms) in gpu100/. Rule set before any result (2026-12-19 23:45): the 50 ms row is reported if the two agree, else the 100 ms row; TurboVLA 24 ticks (1.2 s); SmolVLA 606 ticks (30.3 s; round 0 from run_smol_gpu.sh).
W=/SSD/dl_imp_vla/work/mainmv; O=$W/gpu; mkdir -p $O $W/gpu100; cd $W; export W P4_NODRAW=1; N=0; SV=()
trap 'kill "${SV[@]}" 2>/dev/null' EXIT
for i in 0 1 2 3; do (. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; cd /tmp; exec /SSD/dl_imp_vla/env/bin/python /NAS/SJ/POSTECH/dl_imp/project/baselines/serve_turbovla2.py $((9970+i)) cuda:$((4+i)) 0 > $W/tv$i.log 2>&1) & SV+=($!); done
for i in 0 1 2 3; do until grep -q ready $W/tv$i.log; do sleep 2; kill -0 ${SV[$i]} || { echo "STOP: TurboVLA server $i"; exit 8; }; done; python3 $W/mux.py $((9980+i)) $((9970+i)) pickle > $W/mux$i.log 2>&1 & SV+=($!); done; sleep 2
: > gpu_a.jobs; : > gpu_b.jobs
for r in 0 1 2; do for s in spatial object 10; do case $s in spatial) c=t2_ours_para_t.pt;; object) c=t2_obj_dagger3bcall.pt;; 10) c=t2_l10_dagger3bcall.pt;; esac
 for k in ${KINDS:-object lan}; do for t in 0 1 2 3 4 5 6 7 8 9; do N=$((N+1)); x=""; [ $k = lan ] && x="--desc_from_bddl 1"; C="--suite libero_${s}_$k --belt rand --v 10 --rel 0.03 --grel 0.06 --task $t --eps 1 --seed $((5000+r)) --init0 $r $x --out $O"; n=${s}_${k}_t${t}_r$r.json
 echo "--policy sp --ckpt $c --dev cuda:$((4+N%4)) --E 8 --d 1 --mode async --nfe 4 $C/ours_$n" >> gpu_a.jobs
 echo "--policy sp --ckpt $c --dev cuda:$((4+N%4)) --E 8 --d 2 --mode async --nfe 4 ${C%gpu}gpu100/ours_$n" >> gpu_a.jobs
 echo "--policy remote --rport $((9980+N%4)) --dev cuda:$((4+N%4)) --E 12 --d 24 --mode sync $C/turbo_$n" >> gpu_a.jobs
 [ $r -gt 0 ] && echo "--policy smolvla --dev cuda:$((4+N%4)) --E 50 --d 606 --wallcap 9000 --mode sync $C/smol_$n" >> gpu_b.jobs; done; done; done; done
lane(){ xargs -P $1 -L 1 bash -c 'for a; do o=$a; done; [ -s $o ] && exit; export XDG_RUNTIME_DIR=$(mktemp -d /tmp/xdg-ag-XXXX); s=$(date +%s); bash $W/fast_run.sh "$@" > ${o%json}log 2>&1 < /dev/null; rm -rf $XDG_RUNTIME_DIR; echo "$(date +%H:%M) $([ -s $o ] && echo ok || echo FAILED) $(basename $o) $(( $(date +%s)-s ))s"' _ < $2; }
(until grep -q DONE smolgpu.log; do sleep 5; done; cp -n smolgpu/smol_*_r0.json $O/; lane 14 gpu_b.jobs) & B=$!
lane 24 gpu_a.jobs; echo "OURS AND TURBO DONE"; wait $B; echo "ALL DONE $(ls $O/*.json | wc -l)"
