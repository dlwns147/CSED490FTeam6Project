#!/bin/bash
GG=$1; O=$2; W=/SSD/dl_imp_vla/work/E-0058; mkdir -p $O; PORT=$((10940+GG)); export OPENPI_DATA_HOME=$W/openpi_data
(cd /tmp; exec $W/openpi_venv/bin/python $W/code/serve_openpi58.py $PORT $GG > $O/srv_smoke.log 2>&1) & SP=$!
for k in $(seq 300); do grep -q ready $O/srv_smoke.log && break; sleep 2; done
CUDA_VISIBLE_DEVICES=$GG $W/openpi_venv/bin/python $W/code/p4_openpi_smoke.py $PORT $O/smoke.json > $O/smoke.log 2>&1; tail -2 $O/smoke.log | cut -c1-600; kill $SP
