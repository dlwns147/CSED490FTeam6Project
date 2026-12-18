#!/bin/bash
# p5 step 3 (inside the dlimp container on gs09): for HEAD ($1): copy its Pi export to the Pi, start the board's encoder server and policy server (as board_chain31b.sh), tunnel 9912, run pi_client.py, stop both, delete the head file and the logs on the Pi. Access values only from pi.env.
HEAD=$1; OUT=$2; N=$3; W=/SSD/dl_imp_vla/work/E-0042/p5work; . /NAS/SJ/POSTECH/dl_imp/project/pi.env; H=${HEAD}_pi_full.pt
K="-o BatchMode=yes -i $PI_KEY -p $PI_PORT $PI_USER@$PI_HOST"
echo "START $(date +%s) $(hostname) head $HEAD"
scp -o BatchMode=yes -i $PI_KEY -P $PI_PORT $W/export/$H $PI_USER@$PI_HOST:llm_cost/vla_rt/ < /dev/null; sha256sum $W/export/$H | awk '{print "local", $1}'
ssh $K "sha256sum ~/llm_cost/vla_rt/$H | awk '{print \"pi\", \$1}'; sha256sum ~/llm_cost/hefs/x4dn3.hef ~/llm_cost/vla_rt/pi_policy_server31.py | awk '{print \$1}'" < /dev/null
ssh $K 'pgrep -f "^/home/team6/hailo-venv/bin/python (npu|pi_policy)" && exit 7; cd ~/llm_cost && (NPU_SERVER_HOURS=1 setsid nohup ~/hailo-venv/bin/python npu_server.py x4dn3 > npu_server_p5.log 2>&1 < /dev/null &); sleep 10' < /dev/null
ssh $K "cd ~/llm_cost/vla_rt && (PI_SERVER_HOURS=1 setsid nohup ~/hailo-venv/bin/python pi_policy_server31.py $H > pi_policy_server_p5.log 2>&1 < /dev/null &); sleep 20; cat pi_policy_server_p5.log" < /dev/null
timeout 3000 ssh -o BatchMode=yes -o ServerAliveInterval=30 -i $PI_KEY -N -L 9912:127.0.0.1:9912 -p $PI_PORT $PI_USER@$PI_HOST & TUN=$!; sleep 4
ssh $K 'uptime; vcgencmd measure_temp; vcgencmd get_throttled' < /dev/null 2>&1 | head -3
( . /SSD/dl_imp_vla/work/E-0042/p4work/code/env.sh; export CUDA_VISIBLE_DEVICES=; $PY -W ignore $W/p5/pi_client.py $HEAD $OUT $N ); rc=$?
ssh $K 'vcgencmd measure_temp; vcgencmd get_throttled' < /dev/null 2>&1 | head -2
ssh $K "for n in pi_policy_server31.py npu_server.py; do P=\$(pgrep -f \"^/home/team6/hailo-venv/bin/python \$n\"); [ -n \"\$P\" ] && kill \$P; done; rm -f ~/llm_cost/npu_server_p5.log ~/llm_cost/vla_rt/pi_policy_server_p5.log ~/llm_cost/vla_rt/$H; sleep 1; pgrep -fa '^/home/team6/hailo-venv' || echo pi servers stopped" < /dev/null
kill $TUN; echo "EXIT $rc $(date +%s)"; exit $rc
