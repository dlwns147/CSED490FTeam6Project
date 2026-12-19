#!/bin/bash
# E-0059 p9 part 3: the dev70 screen (S2) and its smoke, one command each (run from the project root on the login node; the heavy work is on Slurm / gs09):
#   bash experiments/E-0059/code/p9_dev70.sh smoke    # 2 used cells (tasks 15, 95; never listed) x 2 arms on ONE Slurm GPU, 4 episodes side by side, then rows -> analyzer (S2 rules, smoke list)
#   bash experiments/E-0059/code/p9_dev70.sh slurm    # 140 episodes: 4 GPU jobs (RTX3090,RTXA5000; names pi_E0059-p9-dev70-laneK, 1 GPU each) + a CPU job after them: rows -> analyzer S2 -> results/dev70_verdict.json
#   bash experiments/E-0059/code/p9_dev70.sh gs09     # the other choice: the same 4 lanes on gs09 GPUs 4-7 (container dlimp); refuses if any of GPUs 4-7 holds more than 500 MiB; copies code+inputs into /SSD/dl_imp_vla/work/E-0059/p9
# env: NPAR (episodes side by side per GPU, default 4), SUF (suffix of run ids, for reruns)
E=experiments/E-0059; C=$E/code; J=$E/jobs.jsonl; H=$(hostname -s); rev=$(git rev-parse --short HEAD); M=$1; NPAR=${NPAR:-4}; SUF=${SUF:-}; P=$E/results/probes/p9; JL=$E/results/probes/p7/dev70_jobs.txt
if [ $M = smoke ]; then
  id=E-0059-p9-smoke$SUF; log=$P/logs/$id.log; mkdir -p $P/logs $P/smoke
  python3 - <<PY || exit 3
import json; c=json.load(open('$E/results/cells_d1.json')); assert not any(x['task'] in (15,95) for k in ('panel210','half140','dev70') for x in c[k]),'a smoke task is a listed cell'; print('tasks 15 and 95 are not in panel210 / half140 / dev70')
PY
  echo "{\"run_id\": \"$id\", \"where\": \"slurm gpu\", \"gpus\": 1, \"gpu_ids\": \"\", \"gpu_type\": \"RTX3090|RTXA5000\", \"log\": \"$log\", \"cmd\": \"p9_lane.sh smoke_jobs.txt 0 smoke $NPAR\", \"code_rev\": \"$rev\", \"status\": \"running\", \"host\": \"$H\", \"eta\": \"$(date -d '+40 min' +%Y-%m-%dT%H:%M)\"}" >> $J
  jid=$(sbatch -p RTX3090,RTXA5000 --gres=gpu:1 -c 8 --mem 48G -t 120 -J pi_E0059-p9-smoke --parsable -o $log.slurm cluster/job.sbatch bash $C/p8_cjob.sh $id $log bash $C/p9_lane.sh $P/smoke_jobs.txt 0 $P/smoke $NPAR $P/smoke_delays_ours.json $P/smoke_delays_rival.json)
  echo "{\"run_id\": \"$id\", \"event\": \"submitted\", \"job_id\": \"$jid\"}" >> $J; echo "$id $jid"
  jc=$(sbatch -p cpu-max10 -q nogpu -c 4 --mem 8G -t 30 --dependency=afterany:$jid -J pi_E0059-p9-smoke-collect --parsable -o $P/logs/$id-collect.log --wrap "cd $PWD && bash $C/p9_collect.sh smoke"); echo "collect $jc"
elif [ $M = slurm ]; then
  mkdir -p $E/results/dev70 $P/logs; ids=""
  for k in 0 1 2 3; do id=E-0059-p9-dev70-lane$k$SUF; log=$P/logs/$id.log
    echo "{\"run_id\": \"$id\", \"where\": \"slurm gpu\", \"gpus\": 1, \"gpu_ids\": \"\", \"gpu_type\": \"RTX3090|RTXA5000\", \"log\": \"$log\", \"cmd\": \"p9_lane.sh dev70_jobs.txt $k results/dev70/lane$k $NPAR\", \"code_rev\": \"$rev\", \"status\": \"running\", \"host\": \"$H\", \"eta\": \"$(date -d '+90 min' +%Y-%m-%dT%H:%M)\"}" >> $J
    jid=$(sbatch -p RTX3090,RTXA5000 --gres=gpu:1 -c 8 --mem 48G -t 360 -J pi_E0059-p9-dev70-lane$k --parsable -o $log.slurm cluster/job.sbatch bash $C/p8_cjob.sh $id $log bash $C/p9_lane.sh $JL $k $E/results/dev70/lane$k $NPAR $E/results/probes/p7/dev70_delays_ours.json $E/results/probes/p7/dev70_delays_rival.json)
    echo "{\"run_id\": \"$id\", \"event\": \"submitted\", \"job_id\": \"$jid\"}" >> $J; ids="$ids:$jid"; echo "$id $jid"; done
  jc=$(sbatch -p cpu-max10 -q nogpu -c 4 --mem 8G -t 60 --dependency=afterany$ids -J pi_E0059-p9-dev70-collect --parsable -o $P/logs/E-0059-p9-dev70-collect$SUF.log --wrap "cd $PWD && bash $C/p9_collect.sh dev70"); echo "collect $jc (afterany$ids)"
elif [ $M = gs09 ]; then
  W=/SSD/dl_imp_vla/work/E-0059/p9; mkdir -p $E/results/dev70
  for g in 4 5 6 7; do u=$(ssh gs02-gs09 "nvidia-smi -i $g --query-gpu=memory.used --format=csv,noheader,nounits"); [ "${u:-99999}" -le 500 ] || { echo "REFUSED: gs09 GPU $g holds $u MiB"; exit 4; }; done
  tar -C $E -cf - code/p9_lane.sh code/p9_rr.sh code/p3_relay.py code/rt_eval_p8v2.py code/noise_rule.py results/cells_d1.json results/probes/p7/dev70_jobs.txt results/probes/p7/dev70_delays_ours.json results/probes/p7/dev70_delays_rival.json | ssh gs02-gs09 "docker exec -i dlimp bash -c 'rm -rf $W && mkdir -p $W && tar -C $W -xf -'"
  source scripts/kit.sh
  for k in 4 5 6 7; do id=E-0059-p9-dev70-gs$k$SUF; log=$P/logs/$id.log; lane=$((k-4))
    echo "{\"run_id\": \"$id\", \"where\": \"gs09 container\", \"gpus\": 1, \"gpu_ids\": \"$k\", \"gpu_type\": \"RTX3090\", \"log\": \"$log\", \"cmd\": \"p9_lane.sh dev70_jobs.txt $lane (gs09 GPU $k)\", \"code_rev\": \"$rev\", \"status\": \"running\", \"host\": \"$H\", \"eta\": \"$(date -d '+90 min' +%Y-%m-%dT%H:%M)\"}" >> $J
    pid=$(spawn $log $log bash -c 's=$(date +%s); echo "START $s gs09 GPUS='$k'"; ssh gs02-gs09 "docker exec -e CUDA_VISIBLE_DEVICES='$k' dlimp bash -c '"'"'CODE='$W'/code bash '$W'/code/p9_lane.sh '$W'/results/probes/p7/dev70_jobs.txt '$lane' '$W'/out/gs_lane'$k' '$NPAR' '$W'/results/probes/p7/dev70_delays_ours.json '$W'/results/probes/p7/dev70_delays_rival.json'"'"'"; rc=$?; mkdir -p '$E'/results/dev70/gs_lane'$k'; ssh gs02-gs09 "docker exec dlimp tar -C '$W'/out/gs_lane'$k' -cf - ." | tar -C '$E'/results/dev70/gs_lane'$k' -xf -; e=$(date +%s); echo "EXIT $rc $e"; echo "{\"run_id\": \"'$id'\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> '$PWD'/'$J'; exit $rc')
    echo "{\"run_id\": \"$id\", \"event\": \"submitted\", \"pid\": $pid}" >> $J; echo "$id $pid"; done
  echo "when all four end: sbatch a CPU job: bash $C/p9_collect.sh dev70 (reads results/dev70/gs_lane4..7; lane files lane0..3 absent are skipped by p9_rows.py)"
else echo "usage: p9_dev70.sh smoke|slurm|gs09"; exit 2; fi
