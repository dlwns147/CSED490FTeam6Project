#!/bin/bash
# p5 Part 1: five starts, one after another, same GPU. Usage: p5_part1_starts.sh GPU OUTDIR
GG=$1; O=$2; W=/SSD/dl_imp_vla/work/E-0058; mkdir -p $O
for s in 1 2 3 4 5; do (cd /tmp; $W/openpi_venv/bin/python $W/code/p5_direct.py $GG $O/direct_s$s.npz > $O/direct_s$s.log 2>&1); done
