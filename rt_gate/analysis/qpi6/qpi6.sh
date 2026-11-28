#!/bin/bash
# Pi connection settings come from the untracked pi.env at the project root (see docs/PI_ACCESS.md)
. "$(dirname "$0")/../../../pi.env"
# Q-Pi6: sustained deployment test on the board; starts and stops its own Pi servers, logger and tunnel
D=/tmp/claude-0/-NAS-SJ/c84a52fb-5b5b-4328-a900-85a1a6b308c6/scratchpad
K="-o BatchMode=yes -i $PI_KEY -p $PI_PORT $PI_USER@$PI_HOST"
ssh $K 'cd ~/llm_cost && (NPU_SERVER_HOURS=2 setsid nohup ~/hailo-venv/bin/python npu_server.py x4dn3 > npu_server_qpi6.log 2>&1 < /dev/null &); sleep 10; cd vla_rt && (PI_SERVER_HOURS=2 setsid nohup ~/hailo-venv/bin/python pi_policy_server.py t2_ours_dagger2_pi_full.pt > pi_policy_server_qpi6.log 2>&1 < /dev/null &); sleep 20; cat pi_policy_server_qpi6.log | tail -1' < /dev/null
ssh $K '(setsid nohup timeout 40m bash -c "while true; do echo \$(date +%s) \$(vcgencmd measure_temp) \$(vcgencmd measure_clock arm) \$(vcgencmd get_throttled) fan=\$(cat /sys/class/hwmon/hwmon*/fan1_input 2>/dev/null | head -1); sleep 5; done" > /tmp/qpi6_thermal.log 2>&1 < /dev/null &)' < /dev/null
timeout 2h ssh -o BatchMode=yes -o ServerAliveInterval=30 -i $PI_KEY -N -L 9912:127.0.0.1:9912 -p $PI_PORT $PI_USER@$PI_HOST & TUN=$!; sleep 5
python3 $D/sustain_client.py 900 0.4 $D/qpi6_A.npy
python3 $D/sustain_client.py 900 0 $D/qpi6_B.npy
scp -q -P $PI_PORT -i $PI_KEY $PI_USER@$PI_HOST:/tmp/qpi6_thermal.log $D/qpi6_thermal.log
ssh $K 'P=$(pgrep -f "^/home/team6/hailo-venv/bin/python (npu_server|pi_policy_server).py"); [ -n "$P" ] && kill $P; P2=$(pgrep -f "[t]imeout 40m bash -c while"); [ -n "$P2" ] && kill $P2; rm -f /tmp/qpi6_thermal.log; pgrep -fa "^/home/team6/hailo-venv" || echo pi servers stopped' < /dev/null
kill $TUN; date -u > /SSD/dl_imp_vla/rt/qpi6.done
