#!/bin/bash
# E-0059 p6: submit the CPU jobs (stop-if reproduction, parts 2-3 grid). Run from project root.
E=experiments/E-0059; J=$E/jobs.jsonl; H=$(hostname -s); rev=$(git rev-parse --short HEAD); P=$E/results/probes/p6
sub(){ id=$1; shift; log=$P/logs/$id.log
  echo "{\"run_id\": \"$id\", \"where\": \"slurm cpu-max10\", \"gpus\": 0, \"gpu_ids\": \"\", \"gpu_type\": \"none\", \"log\": \"$log\", \"cmd\": \"$*\", \"code_rev\": \"$rev\", \"status\": \"running\", \"host\": \"$H\", \"eta\": \"$(date -d '+25 min' +%Y-%m-%dT%H:%M)\"}" >> $J
  jid=$(sbatch -p cpu-max10 -q nogpu -c 8 --mem 16G -J pi_E0059-$id --parsable -o $log.slurm --wrap "cd $PWD && bash $E/code/p6_cjob.sh $id $log $* > $log 2>&1")
  echo "{\"run_id\": \"$id\", \"event\": \"submitted\", \"job_id\": \"$jid\"}" >> $J; echo $id $jid; }
if [ "$1" = repro ]; then sub E-0059-p6-repro python3 $E/code/p3_precision.py $P/prec/repro_p3.json 1000 2000; exit; fi
for M in 1 2 3; do for SC in obs176 p1noise wide25; do for PAT in observed diffuse; do
  sub E-0059-p6-prec$((M*70))-$SC-$PAT-b python3 $E/code/p6_precision.py $P/prec/m${M}_${SC}_${PAT}.json $M $SC $PAT 2000 20000; done; done; done
