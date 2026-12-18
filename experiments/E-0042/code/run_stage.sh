#!/bin/bash
# Detached part of launch.sh: run_stage.sh NAME RID "GPUS" K gen_jobs-args...   Writes the end line to jobs.jsonl.
# The clients are pinned to 32 CPU threads (32-63). EXIT 0 = every episode json present; 4 = GPU lost; 5 = jobs failed with the GPUs fine (OUT/FAILED_JOBS); 6 = episodes missing.
N=$1; RID=$2; GP=$3; K=$4; shift 4; W=/SSD/dl_imp_vla/work/E-0042; X=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0042; O=$W/out/$N; mkdir -p $O; echo $$ > $W/out/$N.pid
echo "START $(date +%s) $(hostname) GPUS=$GP K=$K"
fin() { rm -f $W/out/$N.pid; M=$(ls $O/*.json 2>/dev/null | wc -l); echo "NJSON $M"; echo "{\"run_id\": \"$RID\", \"event\": \"end\", \"rc\": $1, \"end\": $(date +%s), \"status\": \"EXIT $1, $M episodes\"}" >> $X/jobs.jsonl; echo "EXIT $1 $(date +%s)"; exit $1; }
python3 $X/code/gen_jobs.py $W/out/$N.jobs --out-dir $O "$@" || fin 2
taskset -c 32-63 python3 $X/code/pool.py $W/out/$N.jobs $(echo $GP | tr ' ' ',') $K; rc=$?
if [ $rc = 0 ]; then NE=$(python3 -c "
import sys
n=0
for l in open('$W/out/$N.jobs'):
    w=l.split(); n+=len(w[w.index('--inits')+1].split(','))*len(w[w.index('--arms')+1].split(','))
print(n)"); [ "$(ls $O/*.json | wc -l)" -ge $NE ] || rc=6; fi
fin $rc
