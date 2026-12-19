#!/bin/bash
# E-0059 p8: start a shell command in the gs09 container as a detached job with its jobs.jsonl lines. usage: p4_cjob.sh RUNID GPUIDS("" for CPU) ETA "command" (written to work/E-0059/cmd_RUNID.sh and run by bash in the container)
RID=$1; GP=$2; ETA=$3; CMD=$4; E=/login2-data/leesangjun/SJ/POSTECH/dl_imp/project/experiments/E-0059; LOG=$E/results/probes/p8/$RID.log; R=$(cd $E/../..; git rev-parse --short HEAD)
NG=0; [ -n "$GP" ] && NG=$(echo $GP | tr ',' '\n' | wc -l)
printf '%s\n' "$CMD" | ssh gs02-gs09 "docker exec -i dlimp bash -c 'cat > /SSD/dl_imp_vla/work/E-0059/cmd_$RID.sh'"
python3 - "$RID" "$GP" "$NG" "$LOG" "$CMD" "$R" "$ETA" "$(hostname -s)" "$E" <<'PY'
import sys,json
rid,gp,ng,log,cmd,rev,eta,host,E=sys.argv[1:]
open(E+'/jobs.jsonl','a').write(json.dumps(dict(run_id=rid,where='gs09 container',gpus=int(ng),gpu_ids=gp,gpu_type='RTX3090',log=log,cmd=cmd,code_rev=rev+'+p8',status='running',host=host,eta=eta))+'\n')
PY
source /login2-data/leesangjun/SJ/POSTECH/dl_imp/project/scripts/kit.sh
P=$(spawn $LOG $LOG bash -c 's=$(date +%s); echo "START $s $(hostname) GPUS='"$GP"'"; ssh gs02-gs09 "docker exec dlimp bash /SSD/dl_imp_vla/work/E-0059/cmd_'$RID'.sh"; rc=$?; ssh gs02-gs09 "docker exec dlimp tar -C /SSD/dl_imp_vla/work/E-0059 -cf - out2" | tar -C '$E'/results/probes/p8 -xf -; e=$(date +%s); echo "EXIT $rc $e"; echo "{\"run_id\": \"'$RID'\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> '$E'/jobs.jsonl; exit $rc')
echo "{\"run_id\": \"$RID\", \"event\": \"submitted\", \"pid\": $P}" >> $E/jobs.jsonl; echo $P
