#!/bin/bash
# usage (project root): slurm_base_launch.sh TAG OUTDIR_REL [--smoke]   ; submits 12 one-GPU jobs, 4 lanes (job k waits for job k-4) (1 for smoke), records jobs.jsonl
T=$1; OD=$2; R=/login2-data/leesangjun/SJ/POSTECH/dl_imp/project; E=experiments/E-0035
python3 $E/code/slurm_base_gen.py $OD ${3:-} || exit 1
N=12; [ "$3" = --smoke ] && N=1
for k in $(seq 0 $((N-1))); do
  rid=E-0035-base$T-s$k; log=logs/pi_$rid-%j.out
  echo "{\"run_id\": \"$rid\", \"where\": \"slurm RTX3090,RTXA5000\", \"gpus\": 1, \"gpu_type\": \"RTX3090/A5000\", \"log\": \"logs/pi_$rid-<jobid>.out\", \"cmd\": \"code/slurm_base_run.sh $OD/shard$k.jobs\", \"status\": \"running\", \"host\": \"$(hostname -s)\"}" >> $E/jobs.jsonl
  DEP=; [ $k -ge 4 ] && DEP="--dependency=afterany:${ID[$((k-4))]}"
  id=$(sbatch --parsable $DEP --exclude=n40 --mem=48G --cpus-per-task=8 --time=04:00:00 -p RTX3090,RTXA5000 --gres=gpu:1 -J pi_$rid cluster/job.sbatch bash -c "s=\$(date +%s); echo START \$s; bash /NAS/SJ/POSTECH/dl_imp/project/$E/code/slurm_base_run.sh /SSD/dl_imp_vla/work/E-0035/base$T/shard$k.jobs; rc=\$?; e=\$(date +%s); echo EXIT \$rc \$e; echo \"{\\\"run_id\\\": \\\"$rid\\\", \\\"status\\\": \\\"\$([ \$rc = 0 ] && echo done || echo failed)\\\", \\\"rc\\\": \$rc, \\\"start\\\": \$s, \\\"end\\\": \$e}\" >> /NAS/SJ/POSTECH/dl_imp/project/$E/jobs.jsonl; exit \$rc")
  echo "{\"run_id\": \"$rid\", \"event\": \"submitted\", \"job_id\": \"$id\", \"host\": \"$(hostname -s)\"}" >> $E/jobs.jsonl; ID[$k]=$id; echo $rid $id
done
