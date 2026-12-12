#!/bin/bash
# Launch the E-0025 board chain on gs09 (NOT run during prep). Run from the project root.
set -e
E=experiments/E-0025
R=gs02-gs09:/SSD/sj_dl_imp/dl_imp_vla/rt
ssh gs02-gs09 'test ! -e /SSD/sj_dl_imp/dl_imp_vla/rt/g380.done -a ! -e /SSD/sj_dl_imp/dl_imp_vla/rt/g380' || { echo "g380 already exists on gs09; refusing"; exit 2; }
rsync -a $E/code/g380.sh $E/code/g380.jobs $R/
LAUNCHED=$(date +%Y-%m-%dT%H:%M:%S)
PID=$(ssh gs02-gs09 'docker exec -d dlimp true; cd /SSD/sj_dl_imp/dl_imp_vla/rt && setsid nohup docker exec dlimp bash -c "echo \$\$ > /SSD/dl_imp_vla/rt/g380.pid; exec bash /SSD/dl_imp_vla/rt/g380.sh" > g380_launch.log 2>&1 < /dev/null & sleep 5; cat /SSD/sj_dl_imp/dl_imp_vla/rt/g380.pid')
python3 - "$PID" "$LAUNCHED" <<'P'
import json,sys
pid,l=sys.argv[1:3]
rec={"run_id":"E-0025-board-g380","exp":"E-0025","event":"launch","launched":l,"where":"ssh:gs02-gs09","host":"gs09-dlimp","pid":int(pid),"gpus":0,"gpu_ids":"","gpu_type":"Pi5+Hailo-8L (sim on gs09)","log":"gs09:/SSD/sj_dl_imp/dl_imp_vla/rt/g380_launch.log","done_file":"gs09:/SSD/sj_dl_imp/dl_imp_vla/rt/g380.done","results":"gs09:/SSD/sj_dl_imp/dl_imp_vla/rt/g380/","cmd":"docker exec dlimp setsid nohup bash /SSD/dl_imp_vla/rt/g380.sh","code_rev":"see experiments/E-0025/code (sha256 in report.md)","status":"running"}
open("experiments/E-0025/jobs.jsonl","a").write(json.dumps(rec)+"\n")
P
