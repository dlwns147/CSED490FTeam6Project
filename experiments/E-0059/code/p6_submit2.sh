#!/bin/bash
# E-0059 p6: submit one CPU job: p6_submit2.sh RUN_ID cmd...   (run from project root)
E=experiments/E-0059; J=$E/jobs.jsonl; H=$(hostname -s); rev=$(git rev-parse --short HEAD); P=$E/results/probes/p6; id=$1; shift; log=$P/logs/$id.log
echo "{\"run_id\": \"$id\", \"where\": \"slurm cpu-max10\", \"gpus\": 0, \"gpu_ids\": \"\", \"gpu_type\": \"none\", \"log\": \"$log\", \"cmd\": \"$*\", \"code_rev\": \"$rev\", \"status\": \"running\", \"host\": \"$H\", \"eta\": \"$(date -d '+10 min' +%Y-%m-%dT%H:%M)\"}" >> $J
jid=$(sbatch -p cpu-max10 -q nogpu -c 8 --mem 16G -J pi_E0059-$id --parsable -o $log.slurm --wrap "cd $PWD && bash $E/code/p6_cjob.sh $id $log $* > $log 2>&1")
echo "{\"run_id\": \"$id\", \"event\": \"submitted\", \"job_id\": \"$jid\"}" >> $J; echo $id $jid
