#!/bin/bash
# copy this experiment's code/ to the gs09 run checkout (dlimp has no GitHub key; same effect as a pull for E-0024/code)
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project
tar cf - --exclude=__pycache__ experiments/E-0024/code | ssh gs02-gs09 'docker exec -i dlimp tar xf - -C /NAS/SJ/POSTECH/dl_imp/project'
