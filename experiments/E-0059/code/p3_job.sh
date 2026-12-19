#!/bin/bash
# E-0059 p3 helper (probe jobs, CPU or GPU in the gs09 container; script copied to /SSD/dl_imp_vla/e59p3, log stays on the login side).
# usage: p3_job.sh RUNID LOG "ENV=1 ..." GPUIDS script.py args...    (GPUIDS "" for CPU only)
RID=$1; LOG=$2; ENVP=$3; GP=$4; shift 4; E=/login2-data/leesangjun/SJ/POSTECH/dl_imp/project/experiments/E-0059; SC=$1
ssh gs02-gs09 "docker exec -i dlimp bash -c 'mkdir -p /SSD/dl_imp_vla/e59p3 && cat > /SSD/dl_imp_vla/e59p3/$(basename $SC)'" < $E/code/$SC
NG=0; [ -n "$GP" ] && NG=$(echo $GP | tr ',' '\n' | wc -l)
echo "{\"run_id\": \"$RID\", \"where\": \"gs09 container\", \"gpus\": $NG, \"gpu_ids\": \"$GP\", \"gpu_type\": \"RTX3090\", \"log\": \"$LOG\", \"cmd\": \"$*\", \"code_rev\": \"p3\", \"status\": \"running\", \"host\": \"$(hostname -s)\", \"eta\": \"2026-12-19T08:30\"}" >> $E/jobs.jsonl
source /login2-data/leesangjun/SJ/POSTECH/dl_imp/project/scripts/kit.sh
P=$(spawn $LOG $LOG bash -c 's=$(date +%s); echo "START $s $(hostname) GPUS='"$GP"'"; ssh gs02-gs09 "docker exec dlimp bash -lc \"cd /SSD/dl_imp_vla/e59p3 && CUDA_VISIBLE_DEVICES='"$GP"' '"$ENVP"' /SSD/dl_imp_vla/env/bin/python -W ignore '"$*"'\""; rc=$?; e=$(date +%s); echo "EXIT $rc $e"; echo "{\"run_id\": \"'$RID'\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> '$E'/jobs.jsonl; exit $rc')
echo "{\"run_id\": \"$RID\", \"event\": \"submitted\", \"pid\": $P}" >> $E/jobs.jsonl; echo $P
