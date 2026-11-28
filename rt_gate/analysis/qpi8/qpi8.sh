#!/bin/bash
# Pi connection settings come from the untracked pi.env at the project root (see docs/PI_ACCESS.md)
. "$(dirname "$0")/../../../pi.env"
D=/tmp/claude-0/-NAS-SJ/c84a52fb-5b5b-4328-a900-85a1a6b308c6/scratchpad
K="-o BatchMode=yes -i $PI_KEY -p $PI_PORT $PI_USER@$PI_HOST"
scp -q -P $PI_PORT -i $PI_KEY $D/pmic_log.sh $PI_USER@$PI_HOST:/tmp/pmic_log.sh
ssh $K 'cd ~/llm_cost && (NPU_SERVER_HOURS=1 setsid nohup ~/hailo-venv/bin/python npu_server.py x4dn3 > npu_server_qpi8.log 2>&1 < /dev/null &); sleep 10' < /dev/null
timeout 1h ssh -o BatchMode=yes -o ServerAliveInterval=30 -i $PI_KEY -N -L 9912:127.0.0.1:9912 -p $PI_PORT $PI_USER@$PI_HOST & TUN=$!; sleep 3
echo IDLE; ssh $K 'bash /tmp/pmic_log.sh 180' < /dev/null > $D/qpi8_idle.txt
for ck in t2_ours_dagger2_w512_pi_full.pt t2_ours_dagger2_pi_full.pt; do
  ssh $K "cd ~/llm_cost/vla_rt && (PI_SERVER_HOURS=1 setsid nohup ~/hailo-venv/bin/python pi_policy_server_w.py $ck > pi_policy_server_qpi8.log 2>&1 < /dev/null &); sleep 20" < /dev/null
  (ssh $K 'bash /tmp/pmic_log.sh 200' < /dev/null > $D/qpi8_$ck.txt) & L=$!; sleep 10
  python3 $D/energy_client.py 180 > $D/qpi8_${ck}_client.txt; wait $L
  ssh $K 'P=$(pgrep -f "^/home/team6/hailo-venv/bin/python pi_policy_server_w.py"); [ -n "$P" ] && kill $P; sleep 3' < /dev/null
done
ssh $K 'P=$(pgrep -f "^/home/team6/hailo-venv/bin/python npu_server.py"); [ -n "$P" ] && kill $P; rm -f /tmp/pmic_log.sh; pgrep -fa "^/home/team6/hailo-venv" || echo pi servers stopped' < /dev/null
kill $TUN; date -u > /SSD/dl_imp_vla/rt/qpi8.done
