#!/bin/bash
# rg.sh [GPU] script.py args...: from the login node, sync code/ and run code/script.py on gs09 in the dlimp container (env_plus, cores 32-63). GPU via env G09_GPU.
bash "$(dirname "$0")/sync.sh"; a=$(printf '%q ' "$@")
ssh gs02-gs09 docker exec -e G09_GPU=$G09_GPU dlimp bash -lc "'taskset -c 32-63 bash /SSD/dl_imp_vla/work/E-0057/code/g09.sh $a'"
