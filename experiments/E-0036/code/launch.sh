#!/bin/bash
# From the project root: copy code to gs09 and start the full chain detached (own START/EXIT stamps in the gs09 log).
E=experiments/E-0036; RID=E-0036-full
bash $E/code/sync.sh
echo "{\"run_id\": \"$RID\", \"where\": \"gs09 dlimp\", \"gpus\": 4, \"gpu_ids\": \"0,1,2,3\", \"gpu_type\": \"RTX 3090\", \"log\": \"/SSD/dl_imp_vla/work/E-0036/out/full.log (gs09)\", \"cmd\": \"code/run_all.sh\", \"code_rev\": \"$(cd $E && find code -type f | sort | xargs sha256sum | sha256sum | cut -c1-12)\", \"host\": \"gs09\", \"status\": \"running\"}" >> $E/jobs.jsonl
ssh -o ControlPath=none gs02-gs09 "docker exec -d dlimp bash -c 'bash /SSD/dl_imp_vla/work/E-0036/code/run_all.sh > /SSD/dl_imp_vla/work/E-0036/out/full.log 2>&1'" </dev/null
echo "{\"run_id\": \"$RID\", \"event\": \"submitted\", \"host\": \"gs09\", \"note\": \"detached docker exec; end = EXIT line in the log\"}" >> $E/jobs.jsonl
