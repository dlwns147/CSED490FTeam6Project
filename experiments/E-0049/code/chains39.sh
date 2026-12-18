#!/bin/bash
# inside dlimp on gs09: runs the chains of a list file (lines: TAG ENC KIND) one after another (one board job at a time). usage: chains39.sh <list file> <stamp name>
W=/SSD/dl_imp_vla/work/E-0039; s=$(date +%s); echo "START $s $(hostname) GPUS=0,1"; rc=0
while read tag enc kind; do
  cp $W/code/env_$kind.env $W/$tag.env
  E39_ENC=$enc bash $W/code/board_chain39.sh $tag $W/code/jobs/$tag.jobs || rc=$?
  echo "chain $tag enc $enc rc $? $(date +%s)"
done < $1
echo "EXIT $rc $(date +%s)"
