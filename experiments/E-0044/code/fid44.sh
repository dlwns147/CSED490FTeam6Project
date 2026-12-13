#!/bin/bash
# replay fidelity: re-run the cells listed in code/fid.cells (cell ids) exactly as native, into out/R; 8 clients on GPUs 0-1; each job's wall time is in its log (START/EXIT)
W=/SSD/dl_imp_vla/work/E-0044; mkdir -p $W/out/R; cd $W
s=$(date +%s); echo "START $s $(hostname) GPUS=0,1"
i=0; for t in $(cat code/fid.cells); do g=$((i%2)); i=$((i+1))
 ( a=$(date +%s); bash code/run44.sh --policy sp --ckpt t2_E32_C.pt --suite libero_10 --v 0 --E 8 --d 2 --mode async --nfe 4 --task $t --eps 1 --seed 5000 --init0 0 --dev cuda:$g --trace 1 --ptrace $W/out/R/e_p$t.pt.json.gz --out $W/out/R/e_p$t.json > $W/out/R/e_p$t.log 2>&1; echo "JOB $t $a $(date +%s)" >> $W/out/R/times.txt ) &
done; wait
rc=$?; e=$(date +%s); echo "EXIT $rc $e"
