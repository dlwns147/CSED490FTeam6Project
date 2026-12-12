#!/bin/bash
# Pulls the screen's per-job jsons from gs09 and builds results/per_unit.jsonl, outputs.jsonl, selection.*, mechanism.md. From the project root. Usage: finalize.sh [first|second ...]
E=experiments/E-0033; R=$E/results; SETS=${@:-first}; mkdir -p $R/full_raw; rm -f $R/finalize.done
for s in $SETS; do N=full_$s
  grep -q "^EXIT 0" <(ssh -o ControlPath=none gs02-gs09 "docker exec dlimp cat /SSD/dl_imp_vla/work/E-0033/out/$N.log") || { echo "run $N not finished with EXIT 0"; exit 1; }
  ssh -o ControlPath=none gs02-gs09 "docker exec dlimp tar -C /SSD/dl_imp_vla/work/E-0033/out/$N -cf - ." | tar -C $R/full_raw -xf -
done
python3 $E/code/analyze.py $R/full_raw $R ${PI05:+--pi05 $PI05} > $R/analyze.out || exit 1
IDS=$(for s in $SETS; do printf '"E-0033-screen-%s",' $s; done); IDS=${IDS%,}
n=$(wc -l < $R/per_unit.jsonl); echo "{\"run_ids\": [$IDS], \"units\": $n}" > $R/finalize.done; echo "units $n"
