#!/bin/bash
# Turn the raw gs09 outputs into the complete per_unit.jsonl, metrics.json, verdict_record.json (score41.py), outputs.jsonl; writes results/finalize.done on success. From the project root.
set -e
R=experiments/E-0041; D=/SSD/dl_imp_vla/work/E-0041/out
ssh -o ControlPath=none gs02-gs09 "docker exec dlimp cat $D/full.done" > $R/results/full.done   # rc start end of the detached pool
mkdir -p $R/results/raw; ssh -o ControlPath=none gs02-gs09 "docker exec dlimp tar c -C $D --exclude=srv ." | tar x -C $R/results/raw
read rc s e < $R/results/full.done; echo "{\"run_id\": \"E-0041-full\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e, \"note\": \"added by finalize.sh\"}" >> $R/jobs.jsonl
mkdir -p $R/results/rawjson; mv $R/results/raw/*.json $R/results/rawjson/; 
python $R/code/score41.py --raw $R/results/rawjson --results $R/results --sched registered
python $R/code/build_outputs.py $R/results/rawjson $R/results
echo "E-0041-full E-0041-servers" > $R/results/finalize.done
