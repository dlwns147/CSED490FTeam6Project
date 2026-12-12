#!/bin/bash
# copy code to gs09 (inside dlimp) ; run from project root
ssh -o ControlPath=none gs02-gs09 "docker exec dlimp mkdir -p /SSD/dl_imp_vla/work/E-0034/code /SSD/dl_imp_vla/work/E-0034/out"
tar -C experiments/E-0034/code -cf - --exclude=__pycache__ . | ssh -o ControlPath=none gs02-gs09 docker exec -i dlimp tar -C /SSD/dl_imp_vla/work/E-0034/code -xf -
