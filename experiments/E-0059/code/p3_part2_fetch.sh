#!/bin/bash
# copy the finished replay outputs from gs09 to results/probes/p3/part2/ (json + log)
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project/experiments/E-0059/results/probes/p3/part2
ssh gs02-gs09 'docker exec dlimp bash -c "cd /SSD/dl_imp_vla/e59p3/out2 && tar cf - tv_t*.json ours_t*.json 2>/dev/null"' | tar xf -
ls | wc -l
