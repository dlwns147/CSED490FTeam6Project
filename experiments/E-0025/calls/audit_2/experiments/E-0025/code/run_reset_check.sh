#!/bin/bash
# runs on the login node: ships reset_check.py to gs09 (dlimp) and runs it there, no GPU policy, no Pi
cd "$(dirname "$0")/.."
tar cf - -C code reset_check.py | ssh gs02-gs09 'docker exec -i dlimp tar xf - -C /SSD/dl_imp_vla/work/E-0025/code'
ssh gs02-gs09 'docker exec dlimp bash -lc "bash /SSD/dl_imp_vla/work/E-0025/code/inner.sh"'
ssh gs02-gs09 'docker exec dlimp cat /SSD/dl_imp_vla/work/E-0025/code/reset_check.txt' > results/sanity/reset_check.txt
