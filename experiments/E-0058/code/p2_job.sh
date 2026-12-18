#!/bin/bash
# generic wrapper (rule 7): p2_job.sh RUN_ID LOG CMD... ; inside dlimp
id=$1; log=$2; shift 2; J=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0058/jobs.jsonl
( s=$(date +%s); echo "START $s $(hostname)"; "$@"; rc=$?; e=$(date +%s); echo "EXIT $rc $e"
  echo "{\"run_id\": \"$id\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> $J ) > $log 2>&1
