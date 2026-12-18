#!/bin/bash
# E-0038 smoke through the full-run path (run_stage.sh): task 1, 2 episodes per family x condition x arm, init 45-46, seed 15000+100*task+init
# (outside the registered panel: inits 0-19, seeds 12000-12919). Usage: run_smoke.sh "4 5 6 7" 2
exec bash $(dirname $0)/run_stage.sh smoke "$1" $2 --tasks 1 --eps 2 --init0 45 --seed-base 15000
