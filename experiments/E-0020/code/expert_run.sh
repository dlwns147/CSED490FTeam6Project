#!/bin/bash
# ExpertP gate (inside dlimp on gs09): serve pi0.5 on one GPU, query it at every sidecar state, write expert_gate.json, stop the server.
# usage: expert_run.sh <results subdir (cap + out)> <gpu index> <port>
set -u
ROOT=/NAS/SJ/POSTECH/dl_imp/project; SUB=$1; GPU=$2; PORT=${3:-10321}
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; cd $ROOT
CAP=experiments/E-0020/$SUB/cap; OUT=experiments/E-0020/$SUB
PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site /SSD/dl_imp_vla/env/bin/python experiments/E-0020/code/serve_pi05_e20.py $PORT cuda:$GPU > $OUT/logs/serve_pi05.log 2>&1 &
SP=$!
for i in $(seq 1 90); do grep -q '^ready' $OUT/logs/serve_pi05.log && break; kill -0 $SP 2>/dev/null || { echo "server died"; tail -5 $OUT/logs/serve_pi05.log; exit 3; }; sleep 5; done
grep -q '^ready' $OUT/logs/serve_pi05.log || { echo "server not ready"; kill $SP; exit 4; }
/SSD/dl_imp_vla/env/bin/python experiments/E-0020/code/expert_gate.py $CAP $OUT $PORT exp; rc=$?
/SSD/dl_imp_vla/env/bin/python experiments/E-0020/code/expert_gate.py $CAP $OUT $PORT expL; r2=$?; [ $rc = 0 ] && rc=$r2
kill $SP; wait $SP 2>/dev/null; exit $rc
