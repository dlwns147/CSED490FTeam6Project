#!/bin/bash
# runs inside dlimp on gs09: HEF arm over the 42 development episodes, Pi server dumps every request to ~/llm_cost/e38/dump_A.bin
W=/SSD/dl_imp_vla/work/E-0038; cp $W/code/dumpA.env $W/dumpA.env; mkdir -p $W/out
s=$(date +%s); echo "START $s $(hostname) GPUS=0,1"
E38_ENC=hef E38_DUMPF=/home/team6/llm_cost/e38/dump_A.bin bash $W/code/board_chain38.sh dumpA $W/dev.jobs
rc=$?; echo "EXIT $rc $(date +%s)"
