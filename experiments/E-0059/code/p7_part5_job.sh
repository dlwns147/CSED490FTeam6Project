#!/bin/bash
# E-0059 p7 part 5 (inside the image, one GPU): fixture tests with the stub policy on a used cell (task 15, init 0; never a panel cell), and one end-to-end simulation episode per arm on the same used cell. usage: p7_part5_job.sh OUTDIR
O=$(realpath -m $1); mkdir -p $O; E=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059; C=$E/code; export P7_HARNESS=rt_eval_p7v2.py; GPU=${CUDA_VISIBLE_DEVICES:-0}
python3 - <<PY || exit 3
import json; c=json.load(open('$E/results/cells_d1.json')); assert not any(x['task']==15 for k in ('panel210','half140','dev70') for x in c[k]),'task 15 is a listed cell'; print('task 15 is not in panel210 / half140 / dev70')
PY
CELL="--suite libero_spatial --v 0 --task 15 --eps 1 --seed 5000 --init0 0 --dev cuda:0 --trace 1"
{ for F in 279 280 281 0; do
  echo "$O/fx_async_$F.log P4_FORCE_ACT=$F STUB_MS=60 --policy stub --dauto 1 --E 8 --d 2 --mode async --nfe 4 $CELL --out $O/fx_async_$F.json"
  echo "$O/fx_sync_$F.log P4_FORCE_ACT=$F STUB_MS=1200 --policy stub --dauto 1 --E 12 --d 24 --mode sync $CELL --out $O/fx_sync_$F.json"
done; } > $O/fx_list.txt
cat $O/fx_list.txt | xargs -P 4 -L 1 bash -c 'bash '$C'/p7_run1.sh $0 $1 "${@:2}"'
echo "fixtures done $(date +%s)"
# end to end, ours: host head (sp), the rule's noise, the recorded delays of this cell
bash $C/p7_run1.sh $O/e2e_ours.log "DD_REPLAY=$E/results/probes/p3/dd_ours.json" --policy sp --ckpt t2_ours_para_t.pt --p7_noise 1 --dauto 1 --E 8 --d 2 --mode async --nfe 4 $CELL --out $O/e2e_ours.json &
# end to end, rival: the relay (recovered checkpoint, cuda graph) and the remote-policy client
( . /SSD/dl_imp_vla/renv.sh; export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs; cd /tmp; exec env CUDA_VISIBLE_DEVICES=$GPU /SSD/dl_imp_vla/env/bin/python -W ignore $C/p3_relay.py 19960 > $O/relay.log 2>&1 ) & REL=$!
until grep -q ready $O/relay.log; do sleep 3; kill -0 $REL 2>/dev/null || { cat $O/relay.log; break; }; done
bash $C/p7_run1.sh $O/e2e_rival.log "DD_REPLAY=$E/results/probes/p3/dd_tv.json" --policy remote --rport 19960 --dauto 1 --E 12 --d 24 --mode sync $CELL --out $O/e2e_rival.json
wait %1 2>/dev/null; kill $REL 2>/dev/null
# client test: the real Pi client class (--policy pi, per-episode seed, longer message) against the server copy on this host; the chip is replaced by a stub that returns pseudo-features (protocol and logging only, no policy quality)
SCR=/tmp/p7_srv_$$; mkdir -p $SCR; ln -s /SSD/dl_imp_vla/handover/part1/common.py $SCR/common.py; ln -s /SSD/dl_imp_vla/handover/part1/t2_ours_para_t_pi_full.pt $SCR/t2_ours_para_t_pi_full.pt
cat > $SCR/npu_client.py <<'PY'
import numpy as np,hashlib
class NPU:
    def __init__(s,port=9911,n=4096): pass
    def embed(s,a): h=hashlib.sha256(np.ascontiguousarray(a).tobytes()).digest(); return (np.random.default_rng(int.from_bytes(h[:8],'little')).standard_normal(49*64)*0.5).astype(np.float32)
PY
( . /SSD/dl_imp_vla/renv.sh; export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs; cd /tmp; exec env P7_VLA_DIR=$SCR P7_PORT=9912 P7_LOG=$O/srv_client_test.jsonl PI_SERVER_HOURS=0.5 /SSD/dl_imp_vla/env_plus/bin/python -W ignore $C/pi_policy_server_p7.py t2_ours_para_t_pi_full.pt > $O/srv_client_test.log 2>&1 ) & SRV=$!
until grep -q ready $O/srv_client_test.log; do sleep 2; kill -0 $SRV 2>/dev/null || { cat $O/srv_client_test.log; break; }; done
bash $C/p7_run1.sh $O/client_test.log "PI_NAMES=/SSD/dl_imp_vla/rt/g339_names.json PI_HEAD=t2_ours_para_t_pi_full.pt" --policy pi --p7_noise 1 --dauto 1 --E 8 --d 2 --mode async --nfe 4 $CELL --out $O/client_test.json
kill $SRV 2>/dev/null; rm -rf $SCR; echo "part5 done $(date +%s)"
