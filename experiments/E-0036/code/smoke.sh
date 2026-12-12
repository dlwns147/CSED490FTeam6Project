#!/bin/bash
# inside dlimp on gs09 GPUs 0-3. Sanity (static task 0, inits 0-4: E8, E8 replicate, RC, full action logs) + F3 v10 smoke (task 0, inits 0-1, both arms).
W=/SSD/dl_imp_vla/work/E-0036; O=$W/out/smoke; rm -rf $O; mkdir -p $O
s=$(date +%s); echo "START $s $(hostname) GPUS=0,1,2,3"
POL='--policy sp --suite libero_spatial --ckpt t2_ours_para_t.pt'; AR='--d 2 --dauto 1 --dd_mix 0.07 --mode async --E 8 --nfe 4'
F3='--recbelt 1 --belt rand --v 10 --amp 10 --rel 0.03'
r(){ g=$1; n=$2; shift 2; E36_GL=$g bash $W/code/run_job.sh $POL $AR --trace 1 --dev cuda:$g --out $O/$n.json "$@" > $O/$n.log 2>&1 & }
r 0 san_E8     --task 0 --eps 5 --seed 8000 --init0 0 --rc 0 --wallcap 220 --actlog 1
r 1 san_E8rep  --task 0 --eps 5 --seed 8000 --init0 0 --rc 0 --wallcap 220 --actlog 1
r 2 san_RC     --task 0 --eps 5 --seed 8000 --init0 0 --rc 1 --wallcap 220 --actlog 1
r 3 f3_E8      --task 0 --eps 2 --seed 8000 --init0 0 --rc 0 --wallcap 1200 $F3
r 3 f3_RC      --task 0 --eps 2 --seed 8000 --init0 0 --rc 1 --wallcap 1200 $F3
wait; ls $O/*.json | wc -l
echo "EXIT 0 $(date +%s)"
