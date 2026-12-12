#!/bin/bash
# fetch experiments/E-0020/<sub> (e.g. results/smoke/cap or results/cap) from the gs09 run checkout into the login checkout
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project
ssh gs02-gs09 "docker exec dlimp tar cf - -C /NAS/SJ/POSTECH/dl_imp/project experiments/E-0020/$1" | tar xf -
