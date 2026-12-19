#!/bin/bash
# E-0059 p4: start one worker in the gs09 container as a detached job with its jobs.jsonl lines. usage: p4_job.sh RUNID GPU PORT ITEMSFILE(in container work dir) ETA(local ISO)
RID=$1; GPU=$2; PORT=$3; IT=$4; ETA=$5; E=/login2-data/leesangjun/SJ/POSTECH/dl_imp/project/experiments/E-0059; LOG=$E/results/probes/p4/$RID.log; R=$(cd $E/../..; git rev-parse --short HEAD)
echo "{\"run_id\": \"$RID\", \"where\": \"gs09 container\", \"gpus\": 1, \"gpu_ids\": \"$GPU\", \"gpu_type\": \"RTX3090\", \"log\": \"$LOG\", \"cmd\": \"p4_worker2.sh $RID $GPU $PORT $IT\", \"code_rev\": \"$R+p4\", \"status\": \"running\", \"host\": \"$(hostname -s)\", \"eta\": \"$ETA\"}" >> $E/jobs.jsonl
source /login2-data/leesangjun/SJ/POSTECH/dl_imp/project/scripts/kit.sh
P=$(spawn $LOG $LOG bash -c 's=$(date +%s); echo "START $s $(hostname) GPUS='"$GPU"'"; ssh gs02-gs09 "docker exec dlimp bash -lc \"bash /SSD/dl_imp_vla/work/E-0059/p4_worker2.sh '"$RID $GPU $PORT $IT"'\""; rc=$?; e=$(date +%s); echo "EXIT $rc $e"; echo "{\"run_id\": \"'$RID'\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> '$E'/jobs.jsonl; exit $rc')
echo "{\"run_id\": \"$RID\", \"event\": \"submitted\", \"pid\": $P}" >> $E/jobs.jsonl; echo $P
