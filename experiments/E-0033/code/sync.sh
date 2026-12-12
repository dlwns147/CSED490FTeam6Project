#!/bin/bash
# copy code to gs09 (host path) ; run from project root
tar -C experiments/E-0033/code -cf - . | ssh -o ControlPath=none gs02-gs09 docker exec -i dlimp tar -C /SSD/dl_imp_vla/work/E-0033/code -xf -
