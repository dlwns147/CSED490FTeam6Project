#!/bin/bash
# extra_job.sh: p2 (a) repeatability: 16 development units x both heads rerun into results/rep_run (compare with dev_run byte for byte); (b) frames for the contact sheets (run_native_frames.py) of 6 units: agreement units plain head, disagreement units both heads. GPUs 4-7, cores 32-63.
W=/SSD/dl_imp_vla/work/E-0057; M=$W/results/dev_manifest.json; s=$(date +%s); echo "START $s $(hostname) GPUS=4,5,6,7"; mkdir -p $W/results/rep_run $W/results/frames_run; rc=0; pids=()
bash $W/code/dev_job.sh $M $W/results/rep_run dev incumbent,plain $W/results/p2_rep_only.json > $W/results/rep_run/job.log 2>&1 & pids+=($!)
. /SSD/dl_imp_vla/work/E-0042/p4work/cc/env.sh; g=4
for spec in "agree plain" "dis incumbent,plain"; do set -- $spec; n=$(python3 -c "import json;print(len(json.load(open('$W/results/p2_frames_$1.json'))))")
  for i in $(seq 0 $((n-1))); do python3 -c "import json;json.dump([json.load(open('$W/results/p2_frames_$1.json'))[$i]], open('/tmp/fr_$1_$i.json','w'))"; (cd /tmp; taskset -c 32-63 $PY -W ignore $W/code/run_native_frames.py --dev cuda:$g --manifest $M --out-dir $W/results/frames_run --tag dev --heads $2 --only /tmp/fr_$1_$i.json > $W/results/frames_run/fr_$1_$i.log 2>&1) & pids+=($!); g=$((4 + (g - 3) % 4)); done; done
for p in "${pids[@]}"; do wait $p || rc=1; done; e=$(date +%s); echo "EXIT $rc $e"; exit $rc
