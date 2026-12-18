#!/bin/bash
# inside dlimp, one GPU lane: p2_lane.sh GPU TAG "task1 task2 ..." EPS INIT0 [P2MAX]; each task one process; stamps per rule 6
g=$1; tag=$2; tasks=$3; eps=$4; i0=$5; mx=${6:-2}; W=/SSD/dl_imp_vla/work/E-0042; mkdir -p $W/out
for t in $tasks; do
  o=$W/out/${tag}_t${t}.json; [ -s $o ] && continue
  s=$(date +%s); echo "START $s $(hostname) GPU=$g task=$t"
  E42_GL=$g bash $W/code/run_job42.sh --policy sp --suite libero_spatial --ckpt t2_ours_E35_N.pt --task $t --eps $eps --seed $((8000+100*t)) --init0 $i0 --E 8 --nfe 4 --d 2 --dauto 1 --dd_mix 0.07 --mode async --recbelt 1 --belt rand --v 10 --amp 10 --rel 0.03 --wallcap 1200 --arms RAB --trace 1 --p2 1 --p2_max $mx --dev cuda:$g --out $o > ${o%.json}.log 2>&1
  rc=$?; e=$(date +%s); echo "EXIT $rc $e task=$t"
done
