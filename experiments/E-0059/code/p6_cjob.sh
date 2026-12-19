#!/bin/bash
# E-0059 p6 CPU job wrapper: p6_cjob.sh RUN_ID LOG cmd...   (rule 7 stamps + end line in jobs.jsonl); run from the project root
R=$1; LOG=$2; shift 2; J=$PWD/experiments/E-0059/jobs.jsonl
s=$(date +%s); echo "START $s $(hostname) CPU"; "$@"; rc=$?; e=$(date +%s); echo "EXIT $rc $e"
echo "{\"run_id\": \"$R\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> $J; exit $rc
