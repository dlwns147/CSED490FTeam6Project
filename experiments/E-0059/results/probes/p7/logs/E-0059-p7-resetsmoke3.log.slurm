slurmstepd-n58: error: Unable to create TMPDIR [/login-scratch]: Permission denied
slurmstepd-n58: error: Setting TMPDIR to /tmp
host n58 gpus 0 start 2026-12-19T15:41:15+09:00
START 1797662475 n58 CPU
4 experiments/E-0059/results/probes/p7/smoke_reset/items_0.txt
experiments/E-0059/code/p7_reset_one.sh: line 5: 2405065 Segmentation fault      (core dumped) bash /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/code/p7_rr.sh $X --suite libero_spatial --v 0 --task $T --eps 1 --seed 5000 --init0 $I --dev cuda:0 --trace 1 --reset_only 1 --out $F > $O/${ARM}_t${T}_i${I}.log 2>&1
experiments/E-0059/code/p7_reset_one.sh: line 5: 2405066 Segmentation fault      (core dumped) bash /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/code/p7_rr.sh $X --suite libero_spatial --v 0 --task $T --eps 1 --seed 5000 --init0 $I --dev cuda:0 --trace 1 --reset_only 1 --out $F > $O/${ARM}_t${T}_i${I}.log 2>&1
ls: cannot access 'experiments/E-0059/results/probes/p7/smoke_reset/*.json': No such file or directory
done 0 files
EXIT 0 1797662594
end 2026-12-19T15:43:14+09:00
EXIT 0 1797662594
