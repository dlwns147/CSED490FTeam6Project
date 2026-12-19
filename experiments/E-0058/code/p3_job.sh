#!/bin/bash
# Usage: p3_job.sh RUN_ID LOG cmd... ; writes the end line to work/E-0058/<run_id>_end.json (gs09 cannot write the project's jobs.jsonl; copied there by the call)
W=/SSD/dl_imp_vla/work/E-0058; id=$1; log=$2; shift 2; s=$(date +%s); echo "START $s $(hostname)" > $log; "$@" >> $log 2>&1; rc=$?; e=$(date +%s); echo "EXIT $rc $e" >> $log
echo "{\"run_id\": \"$id\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" > $W/${id}_end.json
