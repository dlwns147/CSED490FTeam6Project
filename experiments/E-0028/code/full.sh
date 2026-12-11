#!/bin/bash
# E-0028 full run, inside dlimp on gs09 (GPU 6 = teacher server, GPU 7 = student cells): teacher server up -> 30 cells -> synthetic offset cell -> server down.
. /SSD/dl_imp_vla/renv.sh
P=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0028; cd /tmp
PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site /SSD/dl_imp_vla/env/bin/python $P/code/serve_pi05_seed.py 10461 cuda:6 > $P/results/logs/teacher_server_full.log 2>&1 < /dev/null &
SP=$!
for i in $(seq 1 60); do grep -q '^ready' $P/results/logs/teacher_server_full.log && break; kill -0 $SP 2>/dev/null || { echo 'teacher server died'; exit 3; }; sleep 10; done
grep -q '^ready' $P/results/logs/teacher_server_full.log || { echo 'teacher server not ready'; kill $SP; exit 3; }
cd /NAS/SJ/POSTECH/dl_imp/project
python3 $P/code/run_cells.py --dev cuda:7 --par 3 --tport 10461 --outdir $P/results/cells --logdir $P/results/logs; rc=$?
python3 $P/code/run_cells.py --dev cuda:7 --par 1 --tport 10461 --tasks 271 --synth 1 --outdir $P/results/cells --logdir $P/results/logs; rc2=$?
kill $SP; wait $SP 2>/dev/null
[ $rc = 0 ] && [ $rc2 = 0 ] && touch $P/results/cells.done
exit $((rc + rc2))
