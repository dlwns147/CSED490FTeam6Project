#!/bin/bash
# From the project root, after the gs09 chain log shows EXIT 0 and the base arm (call 3, Slurm) is complete: pull N results, analyze (analyze2.py), score.py, write results/finalize.done.
E=experiments/E-0035; B=/SSD/dl_imp_vla/work/E-0035/out; BASE=${BASE_RAW:-/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/work/E-0035/basefull}
L=$(ssh -o ControlPath=none gs02-gs09 "docker exec dlimp tail -3 $B/chain2.log" </dev/null)
echo "$L" | grep -q '^EXIT 0' || { echo "N chain not finished or failed:"; echo "$L"; exit 1; }
bash $E/code/gs09_base_pull.sh || exit 4
[ $(ls $BASE/*_base_t*.json 2>/dev/null | wc -l) -ge 30 ] || { echo "base arm incomplete: $(ls $BASE/*_base_t*.json 2>/dev/null | wc -l) of 30 jsons in $BASE"; exit 5; }
mkdir -p $E/results/rawN $E/results/rawbase $E/results/logs
ssh -o ControlPath=none gs02-gs09 "docker exec dlimp tar -C $B/evalN -cf - ." </dev/null | tar -C $E/results/rawN -xf - || exit 2
cp $BASE/*_base_t*.json $E/results/rawbase/ || exit 2
ssh -o ControlPath=none gs02-gs09 "docker exec dlimp bash -c 'cd $B; tar -cf - state train.log collect.jobs evalreg.jobs chain2.log collect_stats.md collect_stats.json dyn_manifest.sha N_ckpt.sha collect/*.json collect/*.log'" </dev/null | tar -C $E/results/logs -xf - || exit 2
python3 $E/code/analyze2.py $E/results/rawbase $E/results/rawN $E/results > $E/results/analyze.out || exit 3
cp $E/results/logs/collect_stats.md $E/results/collect_stats.md
python3 $E/code/breakdown2.py $E/results/rawbase $E/results/rawN $E/results/breakdown.md > /dev/null || exit 3
python scripts/score.py $E --out $E/verdict.json > $E/results/score.out 2>&1
echo "E-0035-chain2 $(date +%s)" > $E/results/finalize.done; echo finalized
