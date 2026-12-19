#!/bin/bash
# E-0059 p7 part 2: one Slurm job, NP parallel fresh processes. usage (project root, inside the image): p7_reset_batch.sh OUTDIR K N NP  (K-th of N shards of the 420 resets)
O=$(realpath -m $1); mkdir -p $O; python3 experiments/E-0059/code/p7_items.py $2 $3 > $O/items_$2.txt; wc -l $O/items_$2.txt
cat $O/items_$2.txt | xargs -P $4 -L 1 bash -c 'bash experiments/E-0059/code/p7_reset_one.sh '$O' $0 $1 $2'
echo "done $(ls $O/*.json | wc -l) files"
