#!/bin/bash
# Part C: one server start = server + fixed-input repeat test + 20 moving episodes (PI0: tasks 1,3,6,7 x inits 10-14, E-0043 panel units) or 10 (TV: tasks 1,6 x inits 10-14).
# Usage: c_start.sh GPU TAG ARM(PI0|TV) PORT [COMPILE=1] [MODE=reduce-overhead]; outputs in $W/c/TAG
GP=$1; TAG=$2; ARM=$3; PORT=$4; export PI05_COMPILE=${5:-1} PI05_MODE=${6:-reduce-overhead}; W=/SSD/dl_imp_vla/work/E-0058; O=$W/c/$TAG; mkdir -p $O; s=$(date +%s); echo "START $s $TAG"
E=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043; C=$E/code; . $C/env.sh; export CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 E38_GL=$GP; cd /tmp
if [ $ARM = PI0 ]; then PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site:$C setsid $PY -W ignore $W/code/serve_pi05_58.py $PORT cuda:$GP > $O/srv.log 2>&1 < /dev/null & SP=$!; K=pi0; T="1,3,6,7"
else setsid $PY -W ignore $C/serve_tv43.py rel $PORT cuda:$GP > $O/srv.log 2>&1 < /dev/null & SP=$!; K=rel; T="1,6"; fi
trap 'kill $SP 2>/dev/null' EXIT
for i in $(seq 100); do grep -q '^ready' $O/srv.log && break; sleep 5; done; grep -q '^ready' $O/srv.log || { echo "server not ready"; exit 1; }; echo "ready $(( $(date +%s) - s )) s"
$PY -W ignore $W/code/c_repeat.py $PORT $W/b/timing_a_obs20.npz $O/repeat.npz
mkdir -p $O/g; python3 $E/code/gen_jobs.py $O/g --tasks $T --arms $ARM --conds mov > /dev/null; grep -- '--m_inits 10,11,12,13,14' $O/g.jobs | sed "s#^J ##; s#PORT_$K#$PORT#; s#--dev cuda:GPU#--dev cuda:$GP#; s#$O/g/#$O/#g" > $O/jobs.txt
while read -r l; do bash $C/run_job.sh $l > ${l##*--out }.log 2>&1 < /dev/null & done < $O/jobs.txt; wait
echo "EXIT 0 $(date +%s)"
