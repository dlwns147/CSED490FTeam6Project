#!/bin/bash
# Call-2 full run (80 jobs x 5 episodes): F1 v15 TV/PI0, F1 v25 L0/SAT/TV/PI0, F2 (t*=26) L0/SAT. From the project root. Detached on gs09 GPUs 4-7.
E=experiments/E-0033; N=full_c2; RID=E-0033-screen-c2
bash $E/code/sync.sh
echo "{\"run_id\": \"$RID\", \"where\": \"gs09 dlimp\", \"gpus\": 4, \"gpu_ids\": \"4,5,6,7\", \"gpu_type\": \"RTX 3090\", \"log\": \"/SSD/dl_imp_vla/work/E-0033/out/$N.log (gs09)\", \"cmd\": \"code/run_screen2.sh $N 26\", \"code_rev\": \"$(cd $E && find code -type f | sort | xargs sha256sum | sha256sum | cut -c1-16)\", \"status\": \"running\", \"host\": \"gs09\"}" >> $E/jobs.jsonl
ssh -o ControlPath=none gs02-gs09 "docker exec -d dlimp bash -c 'bash /SSD/dl_imp_vla/work/E-0033/code/run_screen2.sh $N 26 > /SSD/dl_imp_vla/work/E-0033/out/$N.log 2>&1'"
echo "{\"run_id\": \"$RID\", \"event\": \"submitted\", \"host\": \"gs09\", \"note\": \"detached docker exec; end = EXIT line in the log\"}" >> $E/jobs.jsonl
