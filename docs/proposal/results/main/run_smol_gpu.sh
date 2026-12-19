#!/bin/bash
# gs09 container: quick look at SmolVLA on the same round-0 starts as run_pro_board.sh. Computed on a GPU, delay fixed at the Pi's measured 30.3 s per decision (606 ticks). Not board evidence: the Pi run replaces it.
W=/SSD/dl_imp_vla/work/mainmv; O=$W/smolgpu; mkdir -p $O; cd $W; N=0
sed 's#^exec .*#exec /SSD/dl_imp_vla/env_pro/bin/python -W ignore /SSD/dl_imp_vla/work/E-0059b/experiments/E-0059/code/rt_eval_p4.py "$@"#' /SSD/dl_imp_vla/rt_run_pro.sh > $W/fast_run.sh; export W P4_NODRAW=1
for s in spatial object 10; do for k in ${KINDS:-object lan}; do for t in 0 1 2 3 4 5 6 7 8 9; do N=$((N+1)); x=""; [ $k = lan ] && x="--desc_from_bddl 1"
 echo "--policy smolvla --dev cuda:$((4+N%4)) --E 50 --d 606 --wallcap 9000 --mode sync --suite libero_${s}_$k --belt rand --v 10 --rel 0.03 --grel 0.06 --task $t --eps 1 --seed 5000 --init0 0 $x --out $O/smol_${s}_${k}_t${t}_r0.json"; done; done; done > smolgpu.jobs
xargs -P 14 -L 1 bash -c 'for a; do o=$a; done; [ -s $o ] && exit; export XDG_RUNTIME_DIR=$(mktemp -d /tmp/xdg-sg-XXXX); s=$(date +%s); bash $W/fast_run.sh "$@" > ${o%json}log 2>&1 < /dev/null; rm -rf $XDG_RUNTIME_DIR; echo "$(date +%H:%M) $([ -s $o ] && echo ok || echo FAILED) $(basename $o) $(( $(date +%s)-s ))s"' _ < smolgpu.jobs
echo "DONE $(ls $O/*.json | wc -l)"
