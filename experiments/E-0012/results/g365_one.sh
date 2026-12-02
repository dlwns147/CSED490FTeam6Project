#!/bin/bash
m=$1; shift; out=$(echo "$@" | sed "s/.*--out //;s/json$/log/")
if [ "$m" = none ]; then /SSD/dl_imp_vla/rt_run_exp.sh "$@" > "$out" 2>&1; else FACT_MODE=$m /SSD/dl_imp_vla/rt_run_exp.sh "$@" > "$out" 2>&1; fi
