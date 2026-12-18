#!/bin/bash
# E-0038 full run (NOT launched by exec_1; the PI launches after the prereg lock). From the project root, inside the dlimp container:
#   bash experiments/E-0038/code/launch.sh
# Job list: M1 (tasks not dropped in results/m1_ranges.json) + M2 (tasks 0-9) x {mov: OURS, N, TV, PI0; s0: OURS, TV} x init 0-9 (10 episodes per job),
# seed 12000+100*task; GPUs 0-7, 2 clients per GPU (16 workers), 16 TurboVLA servers + 8 pi0.5 servers (PI0 jobs on client 1 of each GPU).
E=experiments/E-0038; N=full; RID=E-0038-full; W=/SSD/dl_imp_vla/work/E-0038; mkdir -p $W/out
H=$(cd $E && find code -type f -not -path '*/__pycache__/*' | sort | xargs sha256sum | sha256sum | cut -c1-16)
echo "{\"run_id\": \"$RID\", \"where\": \"gs09 dlimp\", \"gpus\": 8, \"gpu_ids\": \"0,1,2,3,4,5,6,7\", \"gpu_type\": \"RTX 3090\", \"log\": \"$W/out/$N.log\", \"cmd\": \"code/run_stage.sh $N '0 1 2 3 4 5 6 7' 2\", \"code_rev\": \"$H\", \"status\": \"running\", \"start\": $(date +%s)}" >> $E/jobs.jsonl
nohup bash $E/code/run_stage.sh $N "0 1 2 3 4 5 6 7" 2 > $W/out/$N.log 2>&1 &
echo "launched $RID (log $W/out/$N.log; end = EXIT line)"
