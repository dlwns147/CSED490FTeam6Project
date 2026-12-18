#!/bin/bash
# p5 (inside the dlimp container on gs09): start the Hailo encoder server of the board chain on the Pi (x4dn3 HEF, hash-checked against the frozen deployment), tunnel it to 127.0.0.1:9911, run hef_embed.py ARGS, stop the server and delete the server log on the Pi. Access values only from pi.env.
W=/SSD/dl_imp_vla/work/E-0042/p5work; . /NAS/SJ/POSTECH/dl_imp/project/pi.env
K="-o BatchMode=yes -i $PI_KEY -p $PI_PORT $PI_USER@$PI_HOST"
echo "START $(date +%s) $(hostname)"
ssh $K 'sha256sum ~/llm_cost/hefs/x4dn3.hef' < /dev/null | awk '{print $1}' | grep -q e68560fc574f8286655c1ac2d9661bd1564d289148b5be5fb5b4d86c3070ec79 || { echo "HEF HASH != FROZEN"; exit 5; }
ssh $K 'pgrep -f "^/home/team6/hailo-venv/bin/python npu_server" && exit 7; cd ~/llm_cost && (NPU_SERVER_HOURS=1 setsid nohup ~/hailo-venv/bin/python npu_server.py x4dn3 > npu_server_p5.log 2>&1 < /dev/null &); sleep 12; cat npu_server_p5.log' < /dev/null
timeout 3000 ssh -o BatchMode=yes -o ServerAliveInterval=30 -i $PI_KEY -N -L 9911:127.0.0.1:9911 -p $PI_PORT $PI_USER@$PI_HOST & TUN=$!; sleep 4
/opt/conda/bin/python $W/p5/hef_embed.py "$@"; rc=$?
ssh $K 'P=$(pgrep -f "^/home/team6/hailo-venv/bin/python npu_server"); [ -n "$P" ] && kill $P; rm -f ~/llm_cost/npu_server_p5.log; sleep 1; pgrep -fa "^/home/team6/hailo-venv" || echo pi servers stopped' < /dev/null
kill $TUN; echo "EXIT $rc $(date +%s)"; exit $rc
