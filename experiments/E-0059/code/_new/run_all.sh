#!/bin/bash
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project
bash experiments/E-0059/code/p7_sif.sh python3 -I experiments/E-0059/code/_new/test_analyze_throughput.py > experiments/E-0059/results/s2call1/tests3.log 2>&1; echo "tests rc=$?"
bash experiments/E-0059/code/p7_sif.sh python3 -I experiments/E-0059/code/_new/archive_split.py experiments/E-0059/results/s2call1/archive_split.json > experiments/E-0059/results/s2call1/archive_split.txt 2>&1; echo "split rc=$?"
