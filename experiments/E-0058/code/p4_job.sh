#!/bin/bash
# p4_job.sh RUN_ID LOG CMD...: stamps + end line (gs09 work dir; the end json is copied back to jobs.jsonl by the caller)
R=$1; L=$2; shift 2; s=$(date +%s); echo "START $s $(hostname) GPUS=$CUDA_VISIBLE_DEVICES" > $L; "$@" >> $L 2>&1; rc=$?; e=$(date +%s); echo "EXIT $rc $e" >> $L
echo "{\"run_id\": \"$R\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" > /SSD/dl_imp_vla/work/E-0058/${R}_end.json; exit $rc
