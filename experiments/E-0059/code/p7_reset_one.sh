#!/bin/bash
# E-0059 p7 part 2: one fresh process = one reset of one cell as one arm's runner does it (the harness's own seeding, env build and env.reset; --reset_only 1 writes the settled start and exits). usage: p7_reset_one.sh OUTDIR TASK INIT ARM
O=$1; T=$2; I=$3; ARM=$4; F=$O/${ARM}_t${T}_i${I}.json; [ -s $F ] && exit 0
if [ $ARM = ours ]; then X="--policy pi --dauto 1 --E 8 --d 2 --mode async --nfe 4"; else X="--policy remote --rport 9960 --E 12 --d 24 --dauto 1 --mode sync"; fi
export XDG_RUNTIME_DIR=$(mktemp -d /tmp/xdg-p7-XXXXXX); s=$(date +%s.%N); bash /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059/code/p7_rr.sh $X --suite libero_spatial --v 0 --task $T --eps 1 --seed 5000 --init0 $I --dev cuda:0 --trace 1 --reset_only 1 --out $F > $O/${ARM}_t${T}_i${I}.log 2>&1; rc=$?
echo "$ARM $T $I rc=$rc $(echo "$(date +%s.%N) - $s" | bc)" >> $O/times.txt
rm -rf $XDG_RUNTIME_DIR
