#!/bin/bash
# E-0031 A1 (+ lazy-render equivalence) in simulation, inside dlimp. Fake-NPU server, seeded head, 20 cells per variant.
W=/SSD/dl_imp_vla/work/E-0031; N=${1:-20}; PAR=${2:-10}; export E31_SIMPORT=9931
cd $W/code; . /SSD/dl_imp_vla/renv.sh
E31_FAKE_NPU=1 E31_PORT=$E31_SIMPORT E31_LIB=$W/code/lib E31_CKPT_DIR=/SSD/dl_imp_vla/handover/part1 PI_SERVER_HOURS=2 setsid nohup /opt/conda/bin/python pi_policy_server31.py t2_ours_dagger3bcall_q39_pi_full.pt > $W/sim_server.log 2>&1 < /dev/null & SP=$!
sleep 25; grep -q ready $W/sim_server.log || { echo "server failed" > $W/sim_a1.fail; cat $W/sim_server.log >> $W/sim_a1.fail; kill $SP; exit 1; }
B="E31_SEED=1 E31_DET=1 E31_ACTS=1 E31_PROF=1"
bash sim_variant.sh lazy_poison_b 5101 $N $PAR "$B E31_LAZY=poison"
bash sim_variant.sh lazy1 5101 $N $PAR "$B E31_LAZY=1"
kill $SP; date > $W/sim_lazy.done
