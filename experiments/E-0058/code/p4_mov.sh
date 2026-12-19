#!/bin/bash
# p4 Part 2: the ten cells, plate moving at 10 cm/s (E-0043's stage runner settings), one Pi arm. Usage: p4_mov.sh GPU ARM(OURS|TVrel|TVbc) OUTDIR [CELLSET]
GG=$1; ARM=$2; O=$3; W=/SSD/dl_imp_vla/work/E-0058; E43=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043; C=$E43/code; mkdir -p $O; . $C/env.sh
export E38_GL=$GG PYTHONNOUSERSITE=1 USE_TORCH=1 USE_TF=0 USE_FLAX=0 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$W/code:$C:$PYTHONPATH
export PI_PORT=19912 PI_NAMES=/SSD/dl_imp_vla/rt/g339_names.json PI_HEAD=t2_ours_para_t_pi_full.pt E31_SEED=1 E31_PROF=1 E40_NOISE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 E31_DET=1 CUBLAS_WORKSPACE_CONFIG=:4096:8
cd /tmp; CH="2:10:10,11 2:27:27 8:10:10 8:2:4 8:47:47 6:10:10,11 9:10:10,11"; SP=""
case $ARM in
 OURS) AA="--policy sp --ckpt t2_ours_para_t.pt --d 2 --mode async --E 8";;
 TVrel|TVbc) ck=${ARM#TV}; PORT=$((10800+GG*2)); [ $ck = bc ] && PORT=$((PORT+1)); DF=tv_pi_ms_rel.json; [ $ck = bc ] && DF=tv_pi_ms.json
   $PY -W ignore $C/serve_tv43.py $ck $PORT cuda:$GG > $O/srv_$ARM.log 2>&1 & SP=$!; for k in $(seq 120); do grep -q ready $O/srv_$ARM.log && break; sleep 2; done
   AA="--policy remote --rport $PORT --rck $ck@gpu --d 24 --dauto 1 --dd_file $E43/results/$DF --mode sync --E 12";;
esac
for c in $CH; do IFS=: read t lo I <<< "$c"; mx=$(echo $I | tr , '\n' | sort -n | tail -1); n=$O/${ARM}_mov_t${t}_i${lo}
  $PY -W ignore $W/code/rt_eval_e58.py $AA --arm $ARM --cond mov --suite libero_spatial --task $t --eps $((mx-lo+1)) --m_inits $I --seed $((43000+100*t+lo)) --init0 $lo --nfe 4 --m1 1 --stage 1 --stay 3 --m1_ranges $W/ranges_p4.json --tau 1 --v 10 --wallcap 1320 --trace 1 --mtrace 1 --dev cuda:$GG --out $n.json > $n.log 2>&1 < /dev/null; done
[ -n "$SP" ] && kill $SP
