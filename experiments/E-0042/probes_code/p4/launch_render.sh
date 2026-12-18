#!/bin/bash
# p4: render + features for the frozen split on gs09 (inside the dlimp container): 28 train shards + 4 held-out (gate) shards, one core each (32-63), GPUs 4-7. Log has START / EXIT stamps. Resume = same command (finished episodes are kept).
W=/SSD/dl_imp_vla/work/E-0042/p4work; mkdir -p $W/feats/train $W/feats/gate $W/logs
echo "START $(date +%s) $(hostname) GPUS=4,5,6,7"
for sh in $(seq 0 27); do g=$((4 + sh % 4)); P4DEV=cuda:$g taskset -c $((32 + sh)) bash $W/p4/runs.sh render_feats.py $W/data/p4_split.json train $sh 28 $W/feats/train $W/data > $W/logs/render_train_$sh.log 2>&1 & done
for sh in 0 1 2 3; do P4DEV=cuda:$((4 + sh)) taskset -c $((60 + sh)) bash $W/p4/runs.sh render_feats.py $W/data/p4_split.json heldout $sh 4 $W/feats/gate $W/data > $W/logs/render_gate_$sh.log 2>&1 & done
wait; N=$(ls $W/feats/train/*.npz 2>/dev/null | wc -l); M=$(ls $W/feats/gate/*.npz 2>/dev/null | wc -l); echo "NFILES train $N gate $M"; echo "EXIT 0 $(date +%s)"
