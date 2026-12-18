#!/bin/bash
# E-0039 probe p2 (inside dlimp on gs09): 4 chains of 3 cells, one board job at a time
W=/SSD/dl_imp_vla/work/E-0039; s=$(date +%s); echo "START $s $(hostname) GPUS=0,1"
for c in hef_p1 float_p1 hef_p2 float_p2; do
  cp $W/code/probe_p2/p2c.env $W/p2p_$c.env; E39_ENC=${c%_p*} bash $W/code/board_chain39.sh p2p_$c $W/code/probe_p2/p2p_$c.jobs
done
echo "EXIT $? $(date +%s)"
