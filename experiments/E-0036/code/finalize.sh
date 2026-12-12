#!/bin/bash
# From the project root, after the chain's EXIT line: pull raw run jsons, build per_unit / outputs / breakdown, write verdict_record.json, then results/finalize.done.
E=experiments/E-0036; R=$E/results
ssh -o ControlPath=none gs02-gs09 "docker exec dlimp bash -c 'tail -2 /SSD/dl_imp_vla/work/E-0036/out/full.log'" </dev/null | grep -q '^EXIT' || { echo "chain not finished"; exit 2; }
mkdir -p $R/raw; ssh -o ControlPath=none gs02-gs09 "docker exec dlimp tar -C /SSD/dl_imp_vla/work/E-0036/out/full -cf - --wildcards '*.json'" </dev/null | tar -C $R/raw -xf -
n=$(ls $R/raw/*.json | wc -l); [ $n -eq 160 ] || { echo "only $n of 160 run files"; exit 3; }
python3 $E/code/analyze.py build $R/raw $R || exit 4
python3 $E/code/analyze.py verdict $R $R/verdict_record.json || exit 5
echo "E-0036-full ($n run files)" > $R/finalize.done
