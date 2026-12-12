#!/bin/bash
# From the project root, after the gs09 log shows EXIT 0 and NJSON 60: pull the per-job jsons, run analyze.py, write results/finalize.done.
E=experiments/E-0034; N=full; B=/SSD/dl_imp_vla/work/E-0034/out
L=$(ssh -o ControlPath=none gs02-gs09 "docker exec dlimp tail -3 $B/$N.log")
echo "$L" | grep -q '^EXIT 0' && echo "$L" | grep -q 'NJSON 60' || { echo "run not finished or incomplete:"; echo "$L"; exit 1; }
mkdir -p $E/results/raw; ssh -o ControlPath=none gs02-gs09 "docker exec dlimp tar -C $B/$N -cf - ." | tar -C $E/results/raw -xf - || exit 2
python $E/code/analyze.py $E/results/raw $E/results > $E/results/analyze.out || exit 3
echo "E-0034-stageS $(date +%s)" > $E/results/finalize.done; echo finalized
