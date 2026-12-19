#!/bin/bash
# E-0059 S2 call 1 (project root, inside the image): fixtures of the amended analyzer, split on the 210 archived pairs, dev70 read.
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project; R=experiments/E-0059/results; C=experiments/E-0059/code
python3 -I $C/test_analyze_throughput.py > $R/s2call1/fixtures_final.log 2>&1; echo "fixtures rc=$?"; tail -1 $R/s2call1/fixtures_final.log
python3 -I $C/archive_split.py $R/s2call1/archive_split.json > $R/s2call1/archive_split.txt 2>&1; echo "split rc=$?"
python3 -I $C/dev70_read.py > $R/s2call1/dev70_read.log 2>&1; echo "dev70 rc=$?"; tail -2 $R/s2call1/dev70_read.log
