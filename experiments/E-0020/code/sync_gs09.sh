#!/bin/bash
# copy E-0020 code/ to the gs09 run checkout
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project
tar cf - --exclude=__pycache__ experiments/E-0020/code | ssh gs02-gs09 'docker exec -i dlimp tar xf - -C /NAS/SJ/POSTECH/dl_imp/project'
