#!/bin/bash
# E-0059 p8: CPU jobs for part 2. Run from the project root.
E=experiments/E-0059; J=$E/jobs.jsonl; H=$(hostname -s); rev=$(git rev-parse --short HEAD); P=$E/results/probes/p8
sub(){ id=$1; shift; log=$P/logs/$id.log
  echo "{\"run_id\": \"$id\", \"where\": \"slurm cpu-max10\", \"gpus\": 0, \"gpu_ids\": \"\", \"gpu_type\": \"none\", \"log\": \"$log\", \"cmd\": \"$*\", \"code_rev\": \"$rev\", \"status\": \"running\", \"host\": \"$H\", \"eta\": \"$(date -d '+25 min' +%Y-%m-%dT%H:%M)\"}" >> $J
  jid=$(sbatch -p cpu-max10 -q nogpu -c 8 --mem 16G -J pi_E0059-$id --parsable -o $log.slurm --wrap "cd $PWD && bash $E/code/p8_cjob.sh $id $log $* > $log 2>&1")
  echo "{\"run_id\": \"$id\", \"event\": \"submitted\", \"job_id\": \"$jid\"}" >> $J; echo $id $jid; }
for M in 1 2 3; do sub E-0059-p8-s14-$((M*70)) python3 $E/code/p8_part2.py $M 1000 20000 $P/prec/s14_m$M.json; sub E-0059-p8-s280-$((M*70)) python3 $E/code/p8_prec280.py $P/prec/s280_m$M.json $M obs176 observed 2000 20000; done
