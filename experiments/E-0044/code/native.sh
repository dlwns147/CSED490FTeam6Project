#!/bin/bash
# runs inside the dlimp container on gs09: 16 clients on GPUs 0-3
W=/SSD/dl_imp_vla/work/E-0044; mkdir -p $W/out/C; cd $W
s=$(date +%s); echo "START $s $(hostname) GPUS=0,1,2,3"
cat code/native.jobs | xargs -P 16 -I{} bash -c 'o=$(echo "{}" | sed "s/.*--out //"); [ -s "$o" ] && exit 0; bash code/run44.sh {} > ${o%.json}.log 2>&1'
rc=$?; e=$(date +%s); echo "EXIT $rc $e"
