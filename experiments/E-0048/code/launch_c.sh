#!/bin/bash
# inside dlimp on gs09: 4 chains one after another (one board job at a time): hef s6201, float s6201, hef s6302, float s6302; 10 cells, fixed dispatch clock
W=/SSD/dl_imp_vla/work/E-0038; cp $W/code/cenv.env $W/cHef.env; cp $W/code/cenv.env $W/cFlt.env; cp $W/code/cenv.env $W/cHef2.env; cp $W/code/cenv.env $W/cFlt2.env
s=$(date +%s); echo "START $s $(hostname) GPUS=0,1"
E38_ENC=hef   bash $W/code/board_chain38.sh cHef  $W/c_s6201.jobs
E38_ENC=float bash $W/code/board_chain38.sh cFlt  $W/c_s6201.jobs
E38_ENC=hef   bash $W/code/board_chain38.sh cHef2 $W/c_s6302.jobs
E38_ENC=float bash $W/code/board_chain38.sh cFlt2 $W/c_s6302.jobs
echo "EXIT $? $(date +%s)"
