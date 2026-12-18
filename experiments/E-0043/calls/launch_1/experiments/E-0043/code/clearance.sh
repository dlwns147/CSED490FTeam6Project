#!/bin/bash
# Clearance of every (task, init), no policy: inits 2-19 (panel candidates) and 30-41 (off-panel: pilot, sanity, dry run). One process per task, GPUs 1-3, <= 5 at a time (2 threads each).
cd "$(dirname "$0")"; O=/SSD/dl_imp_vla/work/E-0043/out/clear; mkdir -p $O; I=$(seq -s, 2 19),$(seq -s, 30 41)
for t in 0 1 2 3 4 5 6 7 8 9; do [ -s $O/t$t.done ] && continue; while [ $(jobs -rp | wc -l) -ge 5 ]; do sleep 1; done
  (E38_GL=$((1+t%3)) bash run_py.sh clearance.py $O/t$t.json $t $I > $O/t$t.log 2>&1 && echo ok > $O/t$t.done) & done; wait; echo "EXIT $(ls $O/*.done | wc -l) of 10"
