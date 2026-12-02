#!/bin/bash
# one E-0011 job: first word = sw (XSWAP_STEP=16) or ns (no swap)
c=$1; shift; out=$(echo "$@" | sed "s/.*--out //;s/json$/log/")
if [ "$c" = sw ]; then XSWAP_STEP=16 /SSD/dl_imp_vla/rt_run_exp.sh "$@" > "$out" 2>&1; else /SSD/dl_imp_vla/rt_run_exp.sh "$@" > "$out" 2>&1; fi
