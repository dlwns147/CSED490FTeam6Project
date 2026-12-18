#!/bin/bash
# inside dlimp: one sequential lane per GPU 4-7 over jobs_p1.txt lines "g args"; skips finished outputs. Usage: pool.sh JOBS
J=/SSD/dl_imp_vla/work/E-0040/code/$1; cd /SSD/dl_imp_vla/work/E-0040
for g in 4 5 6 7; do
  ( grep "^$g " $J | cut -d' ' -f2- | while read -r line; do
      o=${line##*--out }; [ -s "$o" ] && continue
      E40_GL=$g bash code/run_job.sh $line > "${o%.json}.log" 2>&1
    done; echo "LANE $g EXIT $(date +%s)" >> out/lanes.log ) &
done; wait
