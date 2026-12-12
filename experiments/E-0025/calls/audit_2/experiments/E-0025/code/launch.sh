#!/bin/bash
# Launch the E-0025 board chain on gs09 (NOT run during prep). Run from the project root.
# Needs the gs09 run checkout (/NAS/.../project) to contain rt_gate/rt_eval_exp.py with --reset-seed (the PI pulls it); refuses otherwise.
set -e
E=experiments/E-0025
ssh gs02-gs09 'grep -q "A.reset_seed" /NAS/SJ/POSTECH/dl_imp/project/rt_gate/rt_eval_exp.py' || { echo "gs09 rt_eval_exp.py has no --reset-seed; pull first"; exit 3; }
ssh gs02-gs09 'docker exec dlimp test ! -e /SSD/dl_imp_vla/rt/g380.done -a ! -e /SSD/dl_imp_vla/rt/g380' || { echo "g380 already exists on gs09; refusing"; exit 2; }
tar cf - -C $E/code g380.sh g380.jobs | ssh gs02-gs09 'docker exec -i dlimp tar xf - -C /SSD/dl_imp_vla/rt/'
LAUNCHED=$(date +%Y-%m-%dT%H:%M:%S)
# detached inside the dlimp container; the log is written from inside it
ssh gs02-gs09 'docker exec -d dlimp bash -c "exec bash /SSD/dl_imp_vla/rt/g380.sh > /SSD/dl_imp_vla/rt/g380_launch.log 2>&1 < /dev/null"'
sleep 8
# host pid (docker top lists host-namespace pids); the [g] keeps the pattern from matching this shell
PID=$(ssh gs02-gs09 "docker top dlimp -eo pid,args | awk '/bash \/SSD\/dl_imp_vla\/rt\/[g]380.sh/{print \$1; exit}'")
HOST=$(ssh gs02-gs09 'hostname -s')
[ -n "$PID" ] || { echo "chain not found in docker top after start; check gs09 rt/g380_launch.log"; exit 4; }
python3 - "$PID" "$LAUNCHED" "$HOST" <<'P'
import json,sys
pid,l,host=sys.argv[1:4]
rec={"run_id":"E-0025-board-g380","exp":"E-0025","event":"launch","launched":l,"where":"ssh:gs02-gs09","host":host,"pid":int(pid),"pid_ns":"gs09 host (docker top)","gpus":0,"gpu_ids":"","gpu_type":"Pi5+Hailo-8L (sim on gs09)","log":"gs09:/SSD/sj_dl_imp/dl_imp_vla/rt/g380_launch.log","done_file":"gs09:/SSD/sj_dl_imp/dl_imp_vla/rt/g380.done","results":"gs09:/SSD/sj_dl_imp/dl_imp_vla/rt/g380/","cmd":"docker exec -d dlimp bash -c 'exec bash /SSD/dl_imp_vla/rt/g380.sh'","code_rev":"see experiments/E-0025/code (sha256 in report.md)","status":"running"}
open("experiments/E-0025/jobs.jsonl","a").write(json.dumps(rec)+"\n")
P
