#!/bin/bash
# E-0058 p10: demo runs of task 8 init 15 (p8's start): FAST/SLOW x pass/rest, one episode each, with --vid frames. Run inside cluster/job.sbatch. Usage: p10_run.sh OUTDIR [arms...]
O=$1; shift; mkdir -p $O; E43=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043; P=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0058/results/probes/p8_data/paths.json
CM="--policy sp --ckpt t2_ours_para_t.pt --E 8 --suite libero_spatial --nfe 4 --m1 1 --stage 1 --stay 3 --m1_ranges $E43/results/ranges.json --tau 1 --wallcap 1320 --trace 1 --mtrace 1 --pas $P"
declare -A AR=([FAST]="--mode sync --d 2" [SLOW]="--mode sync --dauto 1 --d 2 --dd_file $E43/results/tv_pi_ms.json")
declare -A VV=([pass]=10 [rest]=0)
for k in "${@:-FAST_pass FAST_rest SLOW_pass SLOW_rest}"; do for j in $k; do arm=${j%_*}; c=${j#*_}
 E38_GL=0 bash /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0058/code/p10_run_job.sh $CM ${AR[$arm]} --arm $arm --cond $c --task 8 --eps 1 --m_inits 15 --seed 43815 --init0 15 --v ${VV[$c]} --dev cuda:0 --vid $O/VID_${j} --out $O/${j}.json > $O/${j}.log 2>&1 &
done; done; wait; ls $O
