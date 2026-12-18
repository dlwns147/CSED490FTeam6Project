#!/bin/bash
# Detached inside the dlimp container. Usage: run_stage.sh NAME "GPUS" K [gen_jobs extra args...]   (servers up, jobs, servers down; own stamps)
# A stage needs no servers if its job list has no TV / PI0 lines.
N=$1; GP=$2; K=$3; shift 3; W=/SSD/dl_imp_vla/work/E-0038; C=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/code; O=$W/out/$N; mkdir -p $O
s=$(date +%s); echo "START $s $(hostname) GPUS=$GP K=$K"
python3 $C/gen_jobs.py $W/out/$N.jobs --out-dir $O --gpus $(echo $GP | tr ' ' ',') --k $K "$@" || exit 2
NT=$(grep -c -- "--policy remote" $W/out/$N.jobs); NP=$(grep -c -- "--rport 104" $W/out/$N.jobs)
if [ $NT -gt 0 ]; then PG=""; [ $NP -gt 0 ] && PG="$GP"; bash $C/servers.sh start "$GP" $K "$PG" || { bash $C/servers.sh stop; echo "EXIT 3 $(date +%s)"; exit 3; }; fi
bash $C/pool.sh $W/out/$N.jobs; rc=$?
[ $NT -gt 0 ] && bash $C/servers.sh stop
e=$(date +%s); echo "EXIT $rc $e"; echo "NJSON $(ls $O/*.json 2>/dev/null | wc -l) of $(wc -l < $W/out/$N.jobs)"; exit $rc
