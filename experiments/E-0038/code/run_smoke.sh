#!/bin/bash
# E-0038 smoke + TV parity, detached inside the dlimp container: servers on GPUS (TV K per GPU, pi0.5 one per GPU), smoke job list
# (gen_jobs.py --tasks 1 --eps 2: every family / condition / arm) + 50 clean LIBERO-Spatial TurboVLA episodes (tasks 0-9 x init 40-44,
# zero added delay, its 12-action chunk, standard 280-step cap), then servers down. Usage: run_smoke.sh "4 5 6 7" 2
GP=$1; K=$2; W=/SSD/dl_imp_vla/work/E-0038; C=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/code; O=$W/out/smoke; mkdir -p $O $W/out/parity
echo "START $(date +%s) GPUS=$GP K=$K"
python3 $C/gen_jobs.py $W/out/smoke.jobs --out-dir $O --gpus $(echo $GP | tr ' ' ',') --k $K --tasks 1 --eps 2 || exit 2
i=0; for t in 0 1 2 3 4 5 6 7 8 9; do for g in $GP; do :; done; done
G=($GP); for t in 0 1 2 3 4 5 6 7 8 9; do g=${G[$((i % ${#G[@]}))]}; k=$(( (i / ${#G[@]}) % K + 1 )); i=$((i+1))
  echo "W $g $k --policy remote --suite libero_spatial --task $t --eps 5 --seed 14000 --init0 40 --E 12 --d 0 --mode sync --rport $((9900+10*g+k)) --wallcap 280 --dev cuda:$g --out $W/out/parity/TVclean_t$t.json" >> $W/out/smoke.jobs; done
bash $C/servers.sh start "$GP" $K "$GP" || { bash $C/servers.sh stop; echo "EXIT 3 $(date +%s)"; exit 3; }
bash $C/pool.sh $W/out/smoke.jobs; rc=$?
bash $C/servers.sh stop
echo "EXIT $rc $(date +%s)"; echo "NJSON $(ls $O/*.json $W/out/parity/*.json 2>/dev/null | wc -l) of $(wc -l < $W/out/smoke.jobs)"
