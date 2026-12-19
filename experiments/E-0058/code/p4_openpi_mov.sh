#!/bin/bash
# p4 Part 3: one server start of the official openpi (our protocol), the ten moving cells (plate 10 cm/s, stage runner, E = 5, async, delay D steps). Usage: p4_openpi_mov.sh GPU TAG D OUTDIR
GG=$1; TAG=$2; D=$3; O=$4; W=/SSD/dl_imp_vla/work/E-0058; E43=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043; mkdir -p $O; PORT=$((10920+GG))
(export OPENPI_DATA_HOME=$W/openpi_data; cd /tmp; exec $W/openpi_venv/bin/python $W/code/serve_openpi58.py $PORT $GG > $O/srv_$TAG.log 2>&1) & SP=$!
for k in $(seq 300); do grep -q ready $O/srv_$TAG.log && break; sleep 2; done
. $E43/code/env.sh; export E38_GL=$GG PYTHONNOUSERSITE=1 USE_TORCH=1 USE_TF=0 USE_FLAX=0 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$W/code:$E43/code:$PYTHONPATH OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /tmp; for c in 2:10:10,11 2:27:27 8:10:10 8:2:4 8:47:47 6:10:10,11 9:10:10,11; do IFS=: read t lo I <<< "$c"; mx=$(echo $I | tr , '\n' | sort -n | tail -1); n=$O/OPENPI_${TAG}_t${t}_i${lo}
  $PY -W ignore $W/code/rt_eval_e58.py --policy remote --rport $PORT --rck openpi@gpu --d $D --mode async --E 5 --arm OPENPI --cond mov --suite libero_spatial --task $t --eps $((mx-lo+1)) --m_inits $I --seed $((43000+100*t+lo)) --init0 $lo --nfe 4 --m1 1 --stage 1 --stay 3 --m1_ranges $W/ranges_p4.json --tau 1 --v 10 --wallcap 1320 --trace 1 --mtrace 1 --dev cuda:$GG --out $n.json > $n.log 2>&1 < /dev/null; done
kill $SP
