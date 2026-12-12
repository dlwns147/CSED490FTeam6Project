#!/bin/bash
# E-0039 full run launcher. Run from the project root: bash experiments/E-0039/code/launch.sh
# One detached job on gs09 (dlimp, render GPUs 0,1): the 4 chains one after another (order in code/jobs/full.chains: random.Random(20261213) shuffle), 210 scenes each, one board job at a time.
E=experiments/E-0039; W=/SSD/dl_imp_vla/work/E-0039; G="ssh -o ControlPath=none gs02-gs09"
$G nvidia-smi --query-gpu=index,memory.used --format=csv,noheader | sed -n 1,2p
$G "docker exec dlimp mkdir -p $W/code $W/ref"
tar c --exclude=__pycache__ --exclude=probe_p2 -C $E/code . | $G "docker exec -i dlimp tar x -C $W/code"
CH=$(cd $E; find code -type f -not -path '*/__pycache__/*' | sort | xargs sha256sum | sha256sum | cut -c1-16)
echo "{\"run_id\":\"E-0039-full\",\"where\":\"gs09 dlimp\",\"gpus\":2,\"gpu_ids\":\"0,1\",\"gpu_type\":\"gs09\",\"log\":\"gs09 dlimp $W/full_launch.log\",\"cmd\":\"chains39.sh code/jobs/full.chains\",\"code_rev\":\"uncommitted $CH\",\"status\":\"running\"}" >> $E/jobs.jsonl
$G "docker exec -d dlimp bash -c 'bash $W/code/chains39.sh $W/code/jobs/full.chains > $W/full_launch.log 2>&1'"; sleep 20
$G "docker exec dlimp cat $W/full_launch.log"
echo "{\"run_id\":\"E-0039-full\",\"event\":\"submitted\",\"host\":\"gs09-dlimp\",\"pid\":\"docker exec -d dlimp chains39.sh full.chains\"}" >> $E/jobs.jsonl
