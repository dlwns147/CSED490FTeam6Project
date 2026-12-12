#!/bin/bash
# E-0033 first-setting screen: F1 15 cm/s, F2 5-10 cm displacement, F3 10 cm/s receptacle belt, F4 one switch; arms L0 L1 L2 SAT; 10 tasks x 5 episodes = 50 per family x arm (160 jobs of 5 episodes).
# From the project root. Detached on gs09 GPUs 4-7, 2 clients per GPU (8 in all). SET=second launches the second settings (F1 25, F3 20) instead.
SET=${1:-first}; E=experiments/E-0033; N=full_$SET; RID=E-0033-screen-$SET
bash $E/code/sync.sh
echo "{\"run_id\": \"$RID\", \"where\": \"gs09 dlimp\", \"gpus\": 4, \"gpu_ids\": \"4,5,6,7\", \"gpu_type\": \"RTX 3090\", \"log\": \"/SSD/dl_imp_vla/work/E-0033/out/$N.log (gs09)\", \"cmd\": \"code/run_screen.sh $N $SET\", \"code_rev\": \"$(cd $E && find code -type f | sort | xargs sha256sum | sha256sum | cut -c1-16)\", \"status\": \"running\", \"host\": \"gs09\"}" >> $E/jobs.jsonl
ssh -o ControlPath=none gs02-gs09 "docker exec -d dlimp bash -c 'bash /SSD/dl_imp_vla/work/E-0033/code/run_screen.sh $N $SET > /SSD/dl_imp_vla/work/E-0033/out/$N.log 2>&1'"
sleep 20
ssh -o ControlPath=none gs02-gs09 "docker exec dlimp bash -c 'cat /SSD/dl_imp_vla/work/E-0033/out/$N.log | head -3; ls /SSD/dl_imp_vla/work/E-0033/out/$N 2>/dev/null | wc -l; ps aux | grep -c \"[r]t_eval_e33\"'"
echo "{\"run_id\": \"$RID\", \"event\": \"submitted\", \"host\": \"gs09\", \"note\": \"detached docker exec in dlimp; pid not recorded, end = EXIT line in the log\"}" >> $E/jobs.jsonl
