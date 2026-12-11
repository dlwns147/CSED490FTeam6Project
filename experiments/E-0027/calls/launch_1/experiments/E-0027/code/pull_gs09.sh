#!/bin/bash
# fetch results/<sub> (smoke/rollouts/logs) from the gs09 run checkout
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project
ssh gs02-gs09 "docker exec dlimp tar cf - -C /NAS/SJ/POSTECH/dl_imp/project experiments/E-0027/results/$1" | tar xf -
