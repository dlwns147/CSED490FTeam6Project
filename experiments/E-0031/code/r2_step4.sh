#!/bin/bash
# E-0031 round 2 step 4: waits for step 1 (r2_step1.sh) and the sim check (sim_r2.done), then one 30-cell board pass with GPU EGL + persistent processes (8 workers, GPUs 0-3).
W=/SSD/dl_imp_vla/work/E-0031
while pgrep -f "^bash $W/r2_step1.sh" > /dev/null || [ ! -f $W/sim_r2.done ]; do sleep 20; done
bash $W/code/board_chain31b.sh gpumulti $W/code/panel30.jobs > $W/gpumulti.log 2>&1
