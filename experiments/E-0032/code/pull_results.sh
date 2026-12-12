#!/bin/bash
# login node: copies the small eval jsons of base, C, R from gs09 to experiments/E-0032/results/eval/<arm>/ (then: python3 code/analyze.py results/eval)
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project/experiments/E-0032; mkdir -p results/eval
for a in base C R; do mkdir -p results/eval/$a; ssh -o ControlPath=none gs02-gs09 "docker exec dlimp bash -c 'cd /SSD/dl_imp_vla/work/E-0032/eval/$a && tar cf - e_*.json'" | tar xf - -C results/eval/$a; done
