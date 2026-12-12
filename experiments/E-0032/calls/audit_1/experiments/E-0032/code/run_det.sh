#!/bin/bash
# inside the container: run_det.sh RUNID cmd...  -> work/E-0032/RUNID.log, RUNID.end (json line for jobs.jsonl); prints pid
W=/SSD/dl_imp_vla/work/E-0032; R=$1; shift
nohup bash -c 's=$(date +%s); echo START $s $(hostname); "$@"; rc=$?; e=$(date +%s); echo EXIT $rc $e; echo "{\"run_id\": \"'$R'\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" > '$W'/'$R'.end' _ "$@" > $W/$R.log 2>&1 < /dev/null &
echo $!
