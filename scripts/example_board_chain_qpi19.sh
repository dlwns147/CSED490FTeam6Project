#!/bin/bash
# Pi connection settings: . <project>/pi.env (untracked; see docs/PI_ACCESS.md)
# Q-Pi19: official LIBERO-Plus on the real Pi 5 + Hailo-8L (hardware-in-the-loop), our per-suite dagger2 heads, 120 tasks (4 suites x 6 non-language categories x 5), serial; own Pi servers / tunnel; starts after Q-Pi18
until [ -f /SSD/dl_imp_vla/rt/g254.done ]; do sleep 60; done; sleep 30
mkdir -p /SSD/dl_imp_vla/rt/g257
K="-o BatchMode=yes -i $PI_KEY -p $PI_PORT $PI_USER@$PI_HOST"
start() { ssh $K "cd ~/llm_cost/vla_rt && (PI_SERVER_HOURS=14 setsid nohup ~/hailo-venv/bin/python pi_policy_server.py $1 > pi_policy_server_qpi19.log 2>&1 < /dev/null &); sleep 20; cat pi_policy_server_qpi19.log" < /dev/null; }
stoppol() { ssh $K 'P=$(pgrep -f "^/home/team6/hailo-venv/bin/python pi_policy_server.py"); [ -n "$P" ] && kill $P; sleep 2' < /dev/null; }
ssh $K 'cd ~/llm_cost && (NPU_SERVER_HOURS=16 setsid nohup ~/hailo-venv/bin/python npu_server.py x4dn3 > npu_server_qpi19.log 2>&1 < /dev/null &); sleep 10; cat npu_server_qpi19.log' < /dev/null
timeout 57600 ssh -o BatchMode=yes -o ServerAliveInterval=30 -i $PI_KEY -N -L 9912:127.0.0.1:9912 -p $PI_PORT $PI_USER@$PI_HOST &
TUN=$!; sleep 5
cd /SSD/dl_imp_vla/rt; export PI_NAMES=/SSD/dl_imp_vla/rt/g257_names.json
RUN='/SSD/dl_imp_vla/rt_run_plus.sh "$@" > "$(echo "$@" | sed "s/.*--out //;s/json$/log/")" 2>&1'
for pair in "t2_ours_dagger2 Sp" "t2_obj_dagger2 Ob" "t2_goal_dagger2 Gl" "t2_l10_dagger2 L10"; do set -- $pair; start ${1}_plus_pi_full.pt; xargs -P 1 -L 1 sh -c "$RUN" _ < g257_$2.jobs; stoppol; done
ssh $K 'P=$(pgrep -f "^/home/team6/hailo-venv/bin/python npu_server.py"); [ -n "$P" ] && kill $P; rm -f ~/llm_cost/npu_server_qpi19.log ~/llm_cost/vla_rt/pi_policy_server_qpi19.log; pgrep -fa "^/home/team6/hailo-venv" || echo pi servers stopped' < /dev/null
kill $TUN; date > g257.done; date -u
