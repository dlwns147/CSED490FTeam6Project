#!/bin/bash
# Run an experiment's own job list on Slurm GPUs (its code/ is used unchanged). From the project root on the login node:
#   sbatch -J pi_<E>-<NAME> [--gres=gpu:N --cpus-per-task=8N --mem=64G*N] cluster/exp.sbatch <E> <NAME> [gen_jobs.py arguments]
#   e.g. sbatch -J pi_E-0042-sl1 cluster/exp.sbatch E-0042 sl1 --cells 72,817 --inits 10 --seed 7000
# Host half: starts the image and passes the Slurm variables in (--cleanenv drops them). Container half: cluster/exp_run.sh.
# n40 is excluded: CUDA did not start there on 2026-12-12 (E-0032).
# Five minutes before the time limit (USR1) a stop file asks exp_run.sh to stop cleanly; it ends with 75 and the job is requeued (at most
# MAX_RESTARTS times). Finished episodes are kept, so a requeued or resubmitted job goes on where it stopped. Same -J = one at a time (singleton).
#SBATCH --job-name=pi_exp
#SBATCH --partition=RTX3090,RTXA5000
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=1-00:00:00
#SBATCH --output=logs/%x-%j.out
#SBATCH --open-mode=append
#SBATCH --requeue
#SBATCH --signal=B:USR1@300
#SBATCH --dependency=singleton
#SBATCH --exclude=n40
set +e
[ $# -ge 2 ] || { echo "usage: exp.sbatch <E> <NAME> [gen_jobs arguments]"; exit 2; }
SIF=${SIF:-/data-store1/leesangjun/dl_imp_vla/img/actquant_261212.sif}
SSD_HOST=${SSD_HOST:-/data-store1/leesangjun/dl_imp_vla/ssd}
ROOT_IN=/NAS/SJ/POSTECH/dl_imp/project
n=$(echo "$CUDA_VISIBLE_DEVICES" | tr ',' '\n' | grep -c .)
echo "host $(hostname) job $SLURM_JOB_ID restart ${SLURM_RESTART_COUNT:-0} gpus $CUDA_VISIBLE_DEVICES start $(date -Is)"
[ "$n" -ge 1 ] && [ "$n" -le 4 ] || { echo "EXIT 2: $n GPUs (1 to 4 allowed, D-013)"; exit 2; }
T=${NODE_TMP:-/local-data/${USER}_tmp}; mkdir -p "$T" 2>/dev/null || T=/tmp/${USER}_tmp; mkdir -p "$T"
STOP=$SSD_HOST/dl_imp_vla/work/.stop-$SLURM_JOB_ID; mkdir -p "$SSD_HOST/dl_imp_vla/work"; rm -f "$STOP"
export SINGULARITYENV_TMPDIR=$T SINGULARITYENV_CUDA_VISIBLE_DEVICES=$CUDA_VISIBLE_DEVICES SINGULARITYENV_EXP_NODE=$(hostname -s) SINGULARITYENV_EXP_LOG=logs/$SLURM_JOB_NAME-$SLURM_JOB_ID.out
for v in SLURM_JOB_ID SLURM_JOB_PARTITION SLURM_JOB_GPUS SLURM_GPUS_ON_NODE SLURM_CPUS_PER_TASK SLURM_CPUS_ON_NODE SLURM_MEM_PER_NODE SLURM_RESTART_COUNT SLURM_SUBMIT_HOST EXP_K EXP_FORCE; do
  [ -n "${!v}" ] && export "SINGULARITYENV_$v=${!v}"; done
singularity exec --nv --cleanenv \
  -B "$SSD_HOST":/SSD -B "$SLURM_SUBMIT_DIR":"$ROOT_IN" -B "$SLURM_SUBMIT_DIR/cluster/renv_slurm.sh":/SSD/dl_imp_vla/renv.sh -B "$T" \
  --pwd "$ROOT_IN" "$SIF" bash cluster/exp_run.sh "$@" &
P=$!; trap 'echo "time limit near: stop file written $(date -Is)"; touch "$STOP"' USR1
wait $P; rc=$?; while kill -0 $P 2>/dev/null; do wait $P; rc=$?; done   # a trapped signal ends wait early
rm -f "$STOP"; echo "end $(date -Is)"; echo "EXIT $rc $(date +%s)"
if [ $rc = 75 ]; then
  if [ "${SLURM_RESTART_COUNT:-0}" -lt "${MAX_RESTARTS:-5}" ]; then scontrol requeue "$SLURM_JOB_ID" && sleep 60   # requeue ends this script
  else echo "restart limit reached: submit the same command again"; fi
fi
exit $rc
