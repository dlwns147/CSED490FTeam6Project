#!/bin/bash
# p4 Part 3: official openpi server (our protocol) on GPU $1, then p4_timing.py (200 decisions end to end, 5 of 10 executed). Usage: p4_openpi_timing.sh GPU OUTDIR
GG=$1; O=$2; W=/SSD/dl_imp_vla/work/E-0058; mkdir -p $O; PORT=$((10900+GG)); uptime > $O/load_before.txt; nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv >> $O/load_before.txt
(export OPENPI_DATA_HOME=$W/openpi_data; cd /tmp; exec $W/openpi_venv/bin/python $W/code/serve_openpi58.py $PORT $GG > $O/srv.log 2>&1) & SP=$!
for k in $(seq 300); do grep -q ready $O/srv.log && break; sleep 2; done; tail -2 $O/srv.log | cut -c1-200
. /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code/env.sh; export E38_GL=$((GG)) PYTHONNOUSERSITE=1 TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1; cd /tmp
$PY -W ignore $W/code/p4_timing.py $PORT $O/timing.json 5 > $O/timing.log 2>&1; uptime > $O/load_after.txt; kill $SP
