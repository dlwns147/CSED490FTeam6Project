#!/bin/bash
# Detached inside the dlimp container on gs09. Usage: run_stage.sh NAME [--smoke]   (servers up, jobs, servers down; own start/end stamps)
N=$1; W=/SSD/dl_imp_vla/work/E-0034; O=$W/out/$N; mkdir -p $O
s=$(date +%s); echo "START $s $(hostname) GPUS=4,5,6,7"
bash $W/code/servers.sh start || { bash $W/code/servers.sh stop; echo "EXIT 3 $(date +%s)"; exit 3; }
python3 $W/code/gen_jobs.py $W/out/$N.jobs --out-dir $O $2
bash $W/code/pool.sh $W/out/$N.jobs; rc=$?
bash $W/code/servers.sh stop
e=$(date +%s); echo "EXIT $rc $e"; echo "NJSON $(ls $O/*.json 2>/dev/null | wc -l)"; exit $rc
