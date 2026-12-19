#!/bin/bash
# Slurm GPU job: LIBERO-PRO suites (rest of the benchmark unchanged) with the target sliding at 10 cm/s, each policy at its Pi decision time. run.sh LANE OUT JOBS NPAR
L=$1; O=$(realpath -m $2); J=$(realpath $3); NP=$4; P=/NAS/SJ/POSTECH/dl_imp/project; mkdir -p $O; PORT=$((22000+(SLURM_JOB_ID%900)*20+L))
run(){ . /SSD/dl_imp_vla/renv.sh; export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs:/SSD/dl_imp_vla/magick/lib TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_pro MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" LP_NUM_THREADS=1 OMP_NUM_THREADS=1; cd /tmp; /SSD/dl_imp_vla/env_pro/bin/python -W ignore $P/rt_gate/rt_eval_exp.py "$@"; }
export -f run; export P
awk -v l=$L '$1==l' $J | cut -d' ' -f2- | sed "s#PORT#$PORT#; s#OUT/#$O/#" > $O/jobs_$L.txt
if grep -q "policy remote" $O/jobs_$L.txt; then (. /SSD/dl_imp_vla/renv.sh; export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs; cd /tmp; exec /SSD/dl_imp_vla/env/bin/python $P/baselines/serve_turbovla2.py $PORT cuda:0 0 > $O/server_$L.log 2>&1) & SV=$!; until grep -q ready $O/server_$L.log 2>/dev/null; do sleep 3; kill -0 $SV || exit 8; done; fi
xargs -P $NP -L 1 bash -c 'for a; do o=$a; done; [ -s $o ] || run "$@" > ${o%json}log 2>&1 < /dev/null; [ -s $o ] && echo "ok $(basename $o)" || echo "FAILED $(basename $o)"' _ < $O/jobs_$L.txt
[ -n "$SV" ] && kill $SV; echo "LANE $L DONE"
