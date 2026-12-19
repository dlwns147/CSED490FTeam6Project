#!/bin/bash
# E-0059 p7: submit one Slurm job with its jobs.jsonl lines (rules 5-7). usage (project root): p7_sub.sh cpu|gpu RUN_ID ETA_MIN cmd...   ; gpu = 1 GPU on RTX3090,RTXA5000 through cluster/job.sbatch (job names pi_*)
E=experiments/E-0059; J=$E/jobs.jsonl; H=$(hostname -s); rev=$(git rev-parse --short HEAD); P=$E/results/probes/p8
K=$1; id=$2; eta=$3; shift 3; log=$P/logs/$id.log
if [ $K = cpu ]; then g=0; gt=none; else g=1; gt="RTX3090|RTXA5000"; fi
echo "{\"run_id\": \"$id\", \"where\": \"slurm $K\", \"gpus\": $g, \"gpu_ids\": \"\", \"gpu_type\": \"$gt\", \"log\": \"$log\", \"cmd\": \"$*\", \"code_rev\": \"$rev\", \"status\": \"running\", \"host\": \"$H\", \"eta\": \"$(date -d "+$eta min" +%Y-%m-%dT%H:%M)\"}" >> $J
if [ $K = cpu ]; then
  jid=$(sbatch -p cpu-max10 -q nogpu -c 8 --mem 16G -t 240 -J pi_E0059-$id --parsable -o $log.slurm --wrap "cd $PWD && bash $E/code/p8_cjob.sh $id $log $* > $log 2>&1")
else
  jid=$(sbatch -p RTX3090,RTXA5000 --gres=gpu:1 -c 8 --mem 32G -t 240 -J pi_E0059-$id --parsable -o $log.slurm cluster/job.sbatch bash $E/code/p8_cjob.sh $id $log "$@")
fi
echo "{\"run_id\": \"$id\", \"event\": \"submitted\", \"job_id\": \"$jid\"}" >> $J; echo $id $jid
