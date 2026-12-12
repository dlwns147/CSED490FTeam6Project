#!/bin/bash
# Runs inside the dlimp container on gs09 (detached by launch.sh). Usage: run_screen.sh NAME SET   (SET = first | second)
# Own start / end stamps (gs09 cannot see the project folder, so the PI adds the end line to jobs.jsonl from the log).
N=$1; SET=$2; W=/SSD/dl_imp_vla/work/E-0033; O=$W/out/$N; mkdir -p $O
s=$(date +%s); echo "START $s $(hostname) GPUS=4,5,6,7"
python3 $W/code/gen_jobs.py $W/out/$N.jobs --out-dir $O --set $SET --eps 5 --gpus 4,5,6,7
bash $W/code/pool.sh $W/out/$N.jobs "4 5 6 7" 2; rc=$?
e=$(date +%s); echo "EXIT $rc $e"; n=$(ls $O/*.json 2>/dev/null | wc -l); echo "NJSON $n"; exit $rc
