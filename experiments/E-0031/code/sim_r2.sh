#!/bin/bash
# E-0031 round 2 (2)+(3) in simulation, inside dlimp: fake-NPU server on port 9932; 10 cells per variant; cpu_sep = reference (lazy, one process per cell, software EGL), gpu_sep = EGL on GPU $E31_GPU, gpu_multi = same in one process.
W=/SSD/dl_imp_vla/work/E-0031; N=${1:-10}; PAR=${2:-2}; export E31_SIMPORT=9932; GPU=${E31_GPU:-0}
cd $W/code; . /SSD/dl_imp_vla/renv.sh
E31_FAKE_NPU=1 E31_PORT=$E31_SIMPORT E31_LIB=$W/code/lib E31_CKPT_DIR=/SSD/dl_imp_vla/handover/part1 PI_SERVER_HOURS=2 setsid nohup /opt/conda/bin/python pi_policy_server31.py t2_ours_dagger3bcall_q39_pi_full.pt > $W/sim_server2.log 2>&1 < /dev/null & SP=$!
echo $SP > $W/sim_r2.pid
sleep 30; grep -q ready $W/sim_server2.log || { echo "server failed" > $W/sim_r2.fail; cat $W/sim_server2.log >> $W/sim_r2.fail; kill $SP; exit 1; }
B="E31_SEED=1 E31_DET=1 E31_ACTS=1 E31_PROF=1 E31_LAZY=1"
bash sim_variant2.sh cpu_sep 5101 $N $PAR "$B"
bash sim_variant2.sh gpu_sep 5101 $N $PAR "$B E31_GLGPU=$GPU"
bash sim_variant2.sh gpu_multi 5101 $N 1 "$B E31_GLGPU=$GPU" multi
kill $SP; date > $W/sim_r2.done
