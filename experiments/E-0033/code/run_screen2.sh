#!/bin/bash
# Detached inside the dlimp container on gs09. Usage: run_screen2.sh NAME TSTAR   (servers up, jobs, servers down; own start/end stamps)
N=$1; TS=$2; W=/SSD/dl_imp_vla/work/E-0033; O=$W/out/$N; mkdir -p $O
s=$(date +%s); echo "START $s $(hostname) GPUS=4,5,6,7"
bash $W/code/servers.sh start || { bash $W/code/servers.sh stop; echo "EXIT 3 $(date +%s)"; exit 3; }
python3 $W/code/gen_jobs2.py $W/out/$N.jobs --out-dir $O --tstar $TS $3
bash $W/code/pool2.sh $W/out/$N.jobs; rc=$?
bash $W/code/servers.sh stop
e=$(date +%s); echo "EXIT $rc $e"; echo "NJSON $(ls $O/*.json 2>/dev/null | wc -l)"; exit $rc
