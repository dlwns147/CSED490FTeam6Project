#!/bin/bash
# inside dlimp on gs09: one board job at a time. repro test (HEF), 4 main chains in the randomized order of p2_order.json, then single-client timing (3 episodes per arm)
W=/SSD/dl_imp_vla/work/E-0038; s=$(date +%s); echo "START $s $(hostname) GPUS=0,1"
/opt/conda/bin/python $W/code/sel_p2.py > $W/sel_p2.out; /opt/conda/bin/python $W/code/gen_p2b.py >> $W/sel_p2.out
echo 'export E31_PROF=1 E31_SEED=1 E31_DET=1 E31_LAZY=1 E31_ACTS=1 E31_NPROC=5 E31_GLGPU_LIST="0 1"' > $W/p2c.env
echo 'export E31_PROF=1 E31_SEED=1 E31_DET=1 E31_LAZY=1 E31_ACTS=1 E31_NPROC=1 E31_GLGPU_LIST="0"' > $W/p2s.env
cp $W/p2c.env $W/p2repro.env
E38_ENC=hef bash $W/code/board_chain38.sh p2repro $W/p2_repro.jobs
for c in $(/opt/conda/bin/python -c "import json;print(' '.join(a+'_p'+str(r) for a,r in json.load(open('$W/p2_order.json'))))"); do
  cp $W/p2c.env $W/p2m_$c.env; E38_ENC=${c%_p*} bash $W/code/board_chain38.sh p2m_$c $W/p2_$c.jobs
done
for a in hef float; do cp $W/p2s.env $W/p2s_$a.env; E38_ENC=$a bash $W/code/board_chain38.sh p2s_$a $W/p2_single_$a.jobs; done
echo "EXIT $? $(date +%s)"
