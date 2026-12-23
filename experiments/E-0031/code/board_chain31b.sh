#!/bin/bash
# E-0031 round 2 board chain (persistent processes, optional GPU EGL) on gs09; derived from board_chain31.sh (in dlimp): Pi servers up (hashes checked against the frozen deployment), jobs file run one at a time, servers down. Usage: board_chain31.sh TAG JOBSFILE  (env file $W/TAG.env is sourced: E31_* flags)
TAG=$1; JOBS=$2; W=/SSD/dl_imp_vla/work/E-0031; OUT=$W/out/$TAG; mkdir -p $OUT
. /NAS/SJ/POSTECH/dl_imp/project/pi.env
K="-o BatchMode=yes -i $PI_KEY -p $PI_PORT $PI_USER@$PI_HOST"
H=t2_ours_dagger3bcall_q39_pi_full.pt; M=$OUT/manifest.txt
scp -o BatchMode=yes -i $PI_KEY -P $PI_PORT /SSD/dl_imp_vla/handover/part1/$H $PI_USER@$PI_HOST:llm_cost/vla_rt/ < /dev/null
sha256sum /SSD/dl_imp_vla/handover/part1/$H /SSD/dl_imp_vla/handover/part1/x4dn3.hef | awk '{print $1, "local", $2}' > $M
ssh $K "sha256sum ~/llm_cost/vla_rt/$H ~/llm_cost/hefs/x4dn3.hef ~/llm_cost/vla_rt/pi_policy_server31.py" < /dev/null | awk '{print $1, "pi", $2}' | sed 's#/home/[^/]*/#~/#' >> $M
grep -q 8ecc2aec91f776a414f7828246f251192b5093e02c8d828dc9437e872041f1fa $M && grep -q e68560fc574f8286655c1ac2d9661bd1564d289148b5be5fb5b4d86c3070ec79 $M || { echo "HASH != FROZEN" > $OUT/fail; exit 5; }
ssh $K 'cd ~/llm_cost && (NPU_SERVER_HOURS=3 setsid nohup ~/hailo-venv/bin/python npu_server.py x4dn3 > npu_server_e31.log 2>&1 < /dev/null &); sleep 10' < /dev/null
ssh $K "cd ~/llm_cost/vla_rt && (PI_SERVER_HOURS=3 setsid nohup ~/hailo-venv/bin/python ${E31_SERVER:-pi_policy_server31.py} $H > pi_policy_server_e31.log 2>&1 < /dev/null &); sleep 20" < /dev/null
timeout 10800 ssh -o BatchMode=yes -o ServerAliveInterval=30 -i $PI_KEY -N -L 9912:127.0.0.1:9912 -p $PI_PORT $PI_USER@$PI_HOST & TUN=$!; sleep 5
[ -f $W/$TAG.env ] && . $W/$TAG.env
export PI_NAMES=/SSD/dl_imp_vla/rt/g339_names.json PI_HEAD=$H
sed "s#/SSD/dl_imp_vla/rt/g380/#$OUT/#" $JOBS > $OUT/run.jobs
s0=$(date +%s.%N)
# round 2: E31_NPROC persistent processes (rt_multi31.py, one per worker, cells dealt round-robin), each rendering on GPU (E31_GPUS[i % n]) when E31_GLGPU_LIST is set
NP=${E31_NPROC:-8}; read -r -a GL <<< "${E31_GLGPU_LIST:-}"; PIDS=""
for i in $(seq 0 $((NP-1))); do awk -v n=$NP -v i=$i '(NR-1)%n==i' $OUT/run.jobs > $OUT/w$i.jobs; [ -s $OUT/w$i.jobs ] || continue
  G=""; [ ${#GL[@]} -gt 0 ] && G=${GL[$((i % ${#GL[@]}))]}
  E31_GLGPU=$G E31_MULTI=1 bash /SSD/dl_imp_vla/work/E-0031/code/run_plus31b.sh $OUT/w$i.jobs > $OUT/w$i.out 2>&1 & PIDS="$PIDS $!"; done
wait $PIDS
echo "chain_wall $(echo "$(date +%s.%N) - $s0" | bc)" > $OUT/chain_wall.txt
ssh $K 'for n in pi_policy_server31.py pi_policy_server.py npu_server.py; do P=$(pgrep -f "^/home/team6/hailo-venv/bin/python $n"); [ -n "$P" ] && kill $P; done; rm -f ~/llm_cost/npu_server_e31.log ~/llm_cost/vla_rt/pi_policy_server_e31.log ~/llm_cost/vla_rt/t2_ours_dagger3bcall_q39_pi_full.pt; sleep 1; pgrep -fa "^/home/team6/hailo-venv" || echo pi servers stopped' < /dev/null > $OUT/pi_stop.txt 2>&1
kill $TUN; sleep 2; date > $OUT/done
