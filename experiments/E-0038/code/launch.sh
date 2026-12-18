#!/bin/bash
# E-0038 full run (NOT launched by the executor; the PI launches after the prereg lock). From the project root, inside the dlimp container:
#   bash experiments/E-0038/code/launch.sh
# Panel (gen_jobs.py): M1 tasks 0-7, 9 x init 0-9; M2 tasks 0, 1, 2, 6, 8 x init 0-19; {mov: OURS, N, TV, PI0; s0: OURS, TV}; seed 12000+100*task+init;
# GPUs 0-7, 2 clients per GPU (16 workers), 16 TurboVLA + 8 pi0.5 servers (PI0 jobs on client 1 of each GPU).
# Resume = the same command: finished jsons are kept, the rest is run. It refuses while a run is alive or if the code changed since the first
# launch (then set out/full aside, or E38_FORCE=1 if the change cannot affect results).
E=experiments/E-0038; N=full; W=/SSD/dl_imp_vla/work/E-0038; mkdir -p $W/out/$N
[ -f $W/out/$N.pid ] && grep -qa run_stage.sh /proc/$(cat $W/out/$N.pid)/cmdline 2>/dev/null && { echo "already running (pid $(cat $W/out/$N.pid))"; exit 1; }
bash $E/code/gpu_ok.sh 0 || { echo "GPU lost: restart the container first"; exit 4; }
H=$(cd $E && find code -type f -not -path '*/__pycache__/*' | sort | xargs sha256sum | sha256sum | cut -c1-16)
[ -f $W/out/$N/CODE_REV ] && [ "$(cat $W/out/$N/CODE_REV)" != "$H" ] && [ -z "$E38_FORCE" ] && { echo "code changed since the first launch ($(cat $W/out/$N/CODE_REV) -> $H)"; exit 1; }
[ -f $W/out/$N/CODE_REV ] || echo $H > $W/out/$N/CODE_REV
A=$(( $(grep -c '"run_id": "E-0038-full[^"]*", "where"' $E/jobs.jsonl) + 1 )); RID=E-0038-full; [ $A -gt 1 ] && RID=E-0038-full-r$A
[ -f $W/out/$N.log ] && mv $W/out/$N.log $W/out/$N.log.$((A-1))
echo "{\"run_id\": \"$RID\", \"where\": \"gs09 dlimp\", \"gpus\": 8, \"gpu_ids\": \"0,1,2,3,4,5,6,7\", \"gpu_type\": \"RTX 3090\", \"log\": \"$W/out/$N.log\", \"cmd\": \"code/run_stage.sh $N '0 1 2 3 4 5 6 7' 2\", \"code_rev\": \"$H\", \"status\": \"running\", \"start\": $(date +%s)}" >> $E/jobs.jsonl
LOG=$W/out/$N.log bash $E/code/bg.sh bash $PWD/$E/code/run_stage.sh $N "0 1 2 3 4 5 6 7" 2  # detached: survives a session end, not a container restart (then: run this again); $W/out/$N.end at exit
echo "launched $RID (log $W/out/$N.log; end = EXIT line and $W/out/$N.end; EXIT 4 = GPU lost -> restart the container, run launch.sh again)"
