#!/bin/bash
# copy code to gs09 work dir; run from project root
ssh -o ControlPath=none gs02-gs09 "docker exec dlimp mkdir -p /SSD/dl_imp_vla/work/E-0036/code /SSD/dl_imp_vla/work/E-0036/out" </dev/null
tar -C experiments/E-0036/code -cf - --exclude=__pycache__ . | ssh -o ControlPath=none gs02-gs09 docker exec -i dlimp tar -C /SSD/dl_imp_vla/work/E-0036/code -xf -
