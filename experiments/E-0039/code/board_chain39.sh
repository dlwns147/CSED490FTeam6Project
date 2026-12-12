#!/bin/bash
# E-0039 p1 board chain on gs09 (in dlimp), derived from E-0031 board_chain31b.sh. Usage: board_chain38.sh TAG JOBSFILE ; env: E39_ENC=hef|float, E39_DUMPF=<file on Pi> (optional), $W/TAG.env sourced for E31_* flags.
TAG=$1; JOBS=$2; W=/SSD/dl_imp_vla/work/E-0039; OUT=$W/out/$TAG; mkdir -p $OUT
. /NAS/SJ/POSTECH/dl_imp/project/pi.env
K="-o BatchMode=yes -i $PI_KEY -p $PI_PORT $PI_USER@$PI_HOST"
H=t2_ours_para_t_pi_full.pt; M=$OUT/manifest.txt; ENC=${E39_ENC:-hef}
scp -o BatchMode=yes -i $PI_KEY -P $PI_PORT /SSD/dl_imp_vla/handover/part1/$H $PI_USER@$PI_HOST:llm_cost/vla_rt/ < /dev/null
ssh $K "mkdir -p ~/llm_cost/e39" < /dev/null; scp -o BatchMode=yes -i $PI_KEY -P $PI_PORT /SSD/dl_imp_vla/handover/part1/x4dn3_raw.onnx $PI_USER@$PI_HOST:llm_cost/e39/ < /dev/null
scp -o BatchMode=yes -i $PI_KEY -P $PI_PORT $W/code/pi_policy_server39.py $PI_USER@$PI_HOST:llm_cost/vla_rt/ < /dev/null
sha256sum /SSD/dl_imp_vla/handover/part1/$H /SSD/dl_imp_vla/handover/part1/x4dn3.hef $W/code/pi_policy_server39.py | awk '{print $1, "local", $2}' > $M
ssh $K "sha256sum ~/llm_cost/vla_rt/$H ~/llm_cost/hefs/x4dn3.hef ~/llm_cost/vla_rt/pi_policy_server39.py ~/llm_cost/e39/x4dn3_raw.onnx" < /dev/null | awk '{print $1, "pi", $2}' | sed 's#/home/[^/]*/#~/#' >> $M
grep -q e68560fc574f8286655c1ac2d9661bd1564d289148b5be5fb5b4d86c3070ec79 $M || { echo "HEF HASH != FROZEN" > $OUT/fail; exit 5; }
echo "enc $ENC" >> $M
if [ "$ENC" = hef ]; then ssh $K 'cd ~/llm_cost && (NPU_SERVER_HOURS=3 setsid nohup ~/hailo-venv/bin/python npu_server.py x4dn3 > npu_server_e39.log 2>&1 < /dev/null &); sleep 10' < /dev/null; fi
ssh $K "cd ~/llm_cost/vla_rt && (E39_ENC=$ENC ${E39_DUMPF:+E39_DUMP=$E39_DUMPF} PI_SERVER_HOURS=3 setsid nohup ~/hailo-venv/bin/python pi_policy_server39.py $H > pi_policy_server_e39.log 2>&1 < /dev/null &); sleep 25; cat pi_policy_server_e39.log" < /dev/null > $OUT/pi_start.txt 2>&1
timeout 10800 ssh -o BatchMode=yes -o ServerAliveInterval=30 -i $PI_KEY -N -L 9912:127.0.0.1:9912 -p $PI_PORT $PI_USER@$PI_HOST & TUN=$!; sleep 5
[ -f $W/$TAG.env ] && . $W/$TAG.env
export PI_NAMES=/SSD/dl_imp_vla/rt/g339_names.json PI_HEAD=$H
sed "s#OUT/#$OUT/#" $JOBS > $OUT/run.jobs
s0=$(date +%s.%N)
NP=${E31_NPROC:-6}; read -r -a GL <<< "${E31_GLGPU_LIST:-}"; PIDS=""
for i in $(seq 0 $((NP-1))); do awk -v n=$NP -v i=$i '(NR-1)%n==i' $OUT/run.jobs > $OUT/w$i.jobs; [ -s $OUT/w$i.jobs ] || continue
  G=""; [ ${#GL[@]} -gt 0 ] && G=${GL[$((i % ${#GL[@]}))]}
  E31_GLGPU=$G E31_MULTI=1 bash $W/code/run_plus39.sh $OUT/w$i.jobs > $OUT/w$i.out 2>&1 & PIDS="$PIDS $!"; done
wait $PIDS
echo "chain_wall $(echo "$(date +%s.%N) - $s0" | bc)" > $OUT/chain_wall.txt
ssh $K 'for n in pi_policy_server39.py npu_server.py; do P=$(pgrep -f "^/home/team6/hailo-venv/bin/python $n"); [ -n "$P" ] && kill $P; done; rm -f ~/llm_cost/npu_server_e39.log; sleep 1; pgrep -fa "^/home/team6/hailo-venv" || echo pi servers stopped' < /dev/null > $OUT/pi_stop.txt 2>&1
ssh $K 'cp ~/llm_cost/vla_rt/pi_policy_server_e39.log /dev/null' < /dev/null; ssh $K 'cat ~/llm_cost/vla_rt/pi_policy_server_e39.log; rm -f ~/llm_cost/vla_rt/pi_policy_server_e39.log' < /dev/null > $OUT/pi_server_log.txt 2>&1
kill $TUN; sleep 2; date > $OUT/done
