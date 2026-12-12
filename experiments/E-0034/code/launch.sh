#!/bin/bash
# Stage-S full run (60 jobs x 10 episodes = 600 episodes: F2 d8t / F3 v10 x OURS / TV / PI0 x 10 tasks x 10 inits). From the project root. Detached on gs09 GPUs 4-7.
E=experiments/E-0034; N=full; RID=E-0034-stageS
bash $E/code/sync.sh
echo "{\"run_id\": \"$RID\", \"where\": \"gs09 dlimp\", \"gpus\": 4, \"gpu_ids\": \"4,5,6,7\", \"gpu_type\": \"RTX 3090\", \"log\": \"/SSD/dl_imp_vla/work/E-0034/out/$N.log (gs09)\", \"cmd\": \"code/run_stage.sh $N\", \"code_rev\": \"$(cd $E && find code -type f | sort | xargs sha256sum | sha256sum | cut -c1-16)\", \"status\": \"running\", \"host\": \"gs09\"}" >> $E/jobs.jsonl
ssh -o ControlPath=none gs02-gs09 "docker exec -d dlimp bash -c 'bash /SSD/dl_imp_vla/work/E-0034/code/run_stage.sh $N > /SSD/dl_imp_vla/work/E-0034/out/$N.log 2>&1'"
echo "{\"run_id\": \"$RID\", \"event\": \"submitted\", \"host\": \"gs09\", \"note\": \"detached docker exec; end = EXIT line in the log\"}" >> $E/jobs.jsonl
