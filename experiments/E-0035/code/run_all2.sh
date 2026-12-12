#!/bin/bash
# E-0035 chain (prereg revision 1), inside dlimp on gs09 GPUs 4-7, detached. States in $O/state, failure in $O/FAILED.
# collect (student rollouts F2 d8t / F3 v10, init 20-39, labels at decision points, 400 episodes) -> dagger_dyn35 -> train N (8000 it) -> eval N: F3 v10 init 0-19, F2 d8t init 5-14, static init 0-9
W=/SSD/dl_imp_vla/work/E-0035; O=$W/out; L=/SSD/dl_imp_vla/turbo_ft; PY=/SSD/dl_imp_vla/env/bin/python; mkdir -p $O/collect $O/evalN; rm -f $O/FAILED
st(){ echo "$(date +%s) $1" >> $O/state; echo "[$(date +%H:%M:%S)] $1"; }
fail(){ st "FAILED $1"; echo "$1" > $O/FAILED; bash $W/code/servers.sh stop; echo "EXIT 1 $(date +%s)"; exit 1; }
s=$(date +%s); echo "START $s $(hostname) GPUS=4,5,6,7"
st collect_start
bash $W/code/servers.sh start || fail "teacher servers not ready"
python3 $W/code/gen_jobs2.py collect $O/collect.jobs --out-dir $O/collect
bash $W/code/pool2.sh $O/collect.jobs; bash $W/code/pool2.sh $O/collect.jobs   # second pass re-runs only missing outputs
bash $W/code/servers.sh stop; sleep 5
n=$(ls $O/collect/*.npz 2>/dev/null | wc -l); echo "collect npz $n of 80"; [ $n -ge 76 ] || fail "collection: only $n of 80 npz"
rm -rf $L/dagger_dyn35; mkdir -p $L/dagger_dyn35; cp $O/collect/*.npz $L/dagger_dyn35/
$PY $W/code/collect_stats.py $L/dagger_dyn35 $O/collect_stats > $O/collect_stats.out 2>&1
(cd $L/dagger_dyn35 && sha256sum *.npz | sha256sum | cut -c1-16) > $O/dyn_manifest.sha; st collect_done
st train_start
bash $W/code/train_N2.sh t2_ours_E35_N.pt cuda:4 8000 "$L/dagger_dyn35/*.npz" > $O/train.log 2>&1 || fail "training rc $?"
[ -s /SSD/dl_imp_vla/ckpt/t2_ours_E35_N.pt ] || fail "no N checkpoint"; sha256sum /SSD/dl_imp_vla/ckpt/t2_ours_E35_N.pt | cut -c1-16 > $O/N_ckpt.sha; st train_done
python3 $W/code/gen_jobs2.py eval $O/eval.jobs --out-dir $O/evalN; python3 $W/code/gen_jobs2.py reg $O/reg.jobs --out-dir $O/evalN
cat $O/eval.jobs $O/reg.jobs > $O/evalreg.jobs
st eval_start
bash $W/code/pool2.sh $O/evalreg.jobs; bash $W/code/pool2.sh $O/evalreg.jobs   # a missing cell is re-run once
nj=$(ls $O/evalN/*.json | wc -l); echo "NJSON $nj of 30"; [ $nj -ge 28 ] || fail "eval: only $nj of 30 jsons"
st eval_done; e=$(date +%s); echo "EXIT 0 $e"
