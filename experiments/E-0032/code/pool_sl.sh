#!/bin/bash
# E-0032 pool (runs INSIDE the dlimp container on gs09): pool.sh JOBS GPUS PORT0 TEACH(0|1) PAR
# TEACH=1 starts one pi0.5 teacher server per listed GPU (port PORT0+index), waits until ready, runs the jobs, stops the servers by pid.
JOBS=$1; GPUS=$2; PORT0=$3; TEACH=$4; PAR=$5
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs; P=/NAS/SJ/POSTECH/dl_imp/project; cd $P; . /SSD/dl_imp_vla/renv.sh; export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs; unset CUDA_VISIBLE_DEVICES; export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs TRITON_LIBCUDA_PATH=/.singularity.d/libs TRITON_CACHE_DIR=/tmp/triton_$$; mkdir -p $TRITON_CACHE_DIR
nvidia-smi -L; free -g | sed -n 2p
rm -f /SSD/dl_imp_vla/work/E-0032/serve_*.log
PIDS=""; i=0; N=0
if [ "$TEACH" = 1 ]; then
  for g in ${GPUS//,/ }; do
    PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site /SSD/dl_imp_vla/env/bin/python baselines/serve_pi05.py $((PORT0+i)) cuda:$g > /SSD/dl_imp_vla/work/E-0032/serve_$((PORT0+i)).log 2>&1 < /dev/null &
    PIDS="$PIDS $!"; i=$((i+1)); N=$i
  done
  timeout 900 bash -c "until [ \$(grep -l '^ready' /SSD/dl_imp_vla/work/E-0032/serve_*.log 2>/dev/null | wc -l) -ge $N ]; do sleep 10; done" || { echo "teachers not ready"; tail -n 5 /SSD/dl_imp_vla/work/E-0032/serve_*.log; kill $PIDS; exit 3; }
  sleep 5
fi
RP='/SSD/dl_imp_vla/work/E-0032/rt_run_plus_sl.sh "$@" > "$(echo "$@" | sed "s/.*--out //;s/json$/log/")" 2>&1'
for o in $(sed 's/.*--out //' $JOBS); do mkdir -p $(dirname $o); done
xargs -P $PAR -L 1 sh -c "$RP" _ < $JOBS; rc=$?
[ -n "$PIDS" ] && kill $PIDS
exit $rc
