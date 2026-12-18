#!/bin/bash
# E-0040 board servers (Hailo encoder + policy head) and the tunnel. Usage: board.sh check | start [HOURS] | status | stop
# check: exit 0 only if no other board job runs and >= 2 GB are free. start: check, verify the deployed hashes, start both servers (nothing is copied to
# the board: head, HEF and server are already there), open local ports 19912 (policy) and 19911 (encoder alone, for the feature parity test).
# stop: ends only the pids written by start, removes the board folder ~/llm_cost/e40 (logs, pids). Access values come from pi.env and are masked in all output.
P=/NAS/SJ/POSTECH/dl_imp/project; W=/SSD/dl_imp_vla/work/E-0040/out; mkdir -p $W; . $P/pi.env
KEY=$(eval echo $PI_KEY); O="-o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=15 -o ServerAliveCountMax=4 -o ControlMaster=no -o ControlPath=none"
san() { sed -e "s/$PI_HOST/<host>/g" -e "s#/home/$PI_USER#~#g" -e "s/$PI_USER/<user>/g" -e "s#$(basename $KEY)#<key>#g"; }
pi() { ssh $O -i $KEY -p $PI_PORT $PI_USER@$PI_HOST "$@" < /dev/null 2>&1 | san; return ${PIPESTATUS[0]}; }
tun_alive() { [ -f $W/tunnel.pid ] && grep -qa 19912 /proc/$(cat $W/tunnel.pid)/cmdline 2>/dev/null; }
case "$1" in
check)
  pi 'o=$(pgrep -af "npu_server|pi_policy|pi_sp_e2e|pi_x4d|hailortcli|llama|smolvla|ollama run" | grep -v pgrep | grep -v "bash -c"); l=$(ss -ltn | grep -E ":(9911|9912) "); f=$(df --output=avail -BM / | tail -1 | tr -dc 0-9); u=$(cut -d" " -f1 /proc/loadavg)
      echo "free ${f} MB, load $u, $(vcgencmd measure_temp)"; [ -n "$o$l" ] && { echo "BUSY: $o $l" | cut -c1-200; exit 3; }; awk "BEGIN{exit !($u>1.0)}" && { echo "BUSY: load $u"; exit 3; }; [ $f -ge 2048 ] || { echo "LOW SPACE"; exit 4; }; echo idle' ;;
start)
  tun_alive && { echo "already up"; exit 0; }
  bash $0 check || exit 3
  pi 'sha256sum ~/llm_cost/vla_rt/t2_ours_para_t_pi_full.pt ~/llm_cost/hefs/x4dn3.hef ~/llm_cost/vla_rt/pi_policy_server31.py ~/llm_cost/npu_server.py' | tee $W/board_manifest.txt
  for h in 6ff9e84f2926090eedf26a939f3a56e528e6cd9d1ff642206127f549fa8f18ac e68560fc574f8286655c1ac2d9661bd1564d289148b5be5fb5b4d86c3070ec79 19ac2424e91881b305eac5bc363a9bccc4f793a8e67f70d75bf324fd38ebccac; do grep -q $h $W/board_manifest.txt || { echo "HASH MISMATCH"; exit 5; }; done
  pi "mkdir -p ~/llm_cost/e40 && cd ~/llm_cost/e40 && export PYTHONDONTWRITEBYTECODE=1 NPU_SERVER_HOURS=${2:-4} PI_SERVER_HOURS=${2:-4}
      (setsid nohup ~/hailo-venv/bin/python ~/llm_cost/npu_server.py x4dn3 > npu.log 2>&1 < /dev/null & echo \$! > npu.pid)
      for i in \$(seq 60); do grep -q ^ready npu.log && break; sleep 1; done; grep -q ^ready npu.log || { echo 'npu server not ready'; tail -3 npu.log; exit 6; }
      (setsid nohup ~/hailo-venv/bin/python ~/llm_cost/vla_rt/pi_policy_server31.py t2_ours_para_t_pi_full.pt > policy.log 2>&1 < /dev/null & echo \$! > policy.pid)
      for i in \$(seq 90); do grep -q ^ready policy.log && break; sleep 1; done; grep -q ^ready policy.log || { echo 'policy server not ready'; tail -3 policy.log; exit 6; }; echo 'servers ready'" || { bash $0 stop; exit 6; }
  setsid nohup ssh $O -o ExitOnForwardFailure=yes -i $KEY -N -L 19912:127.0.0.1:9912 -L 19911:127.0.0.1:9911 -p $PI_PORT $PI_USER@$PI_HOST > /dev/null 2>&1 < /dev/null & echo $! > $W/tunnel.pid
  for i in $(seq 20); do (exec 3<>/dev/tcp/127.0.0.1/19912) 2>/dev/null && { echo "tunnel up"; exit 0; }; sleep 1; done; echo "tunnel failed"; bash $0 stop; exit 7 ;;
status)
  tun_alive && echo "tunnel up" || echo "tunnel down"
  pi 'cd ~/llm_cost/e40 2>/dev/null || { echo "no servers"; exit 1; }; for n in npu policy; do kill -0 $(cat $n.pid) && echo "$n up" || { echo "$n down"; tail -2 $n.log; }; done; vcgencmd measure_temp; vcgencmd get_throttled; df -h / | tail -1' ;;
stop)
  tun_alive && kill $(cat $W/tunnel.pid); rm -f $W/tunnel.pid
  pi 'cd ~/llm_cost/e40 2>/dev/null || { echo "nothing to stop"; exit 0; }; for n in policy npu; do p=$(cat $n.pid 2>/dev/null); [ -n "$p" ] && grep -qaE "pi_policy_server31|npu_server" /proc/$p/cmdline 2>/dev/null && kill $p; done; sleep 2
      cd ~ && rm -f ~/llm_cost/e40/{npu.log,npu.pid,policy.log,policy.pid,hailort.log} && rmdir ~/llm_cost/e40; pgrep -af "npu_server|pi_policy" | grep -v -e pgrep -e "bash -c" || echo "servers stopped"; df --output=avail -BM / | tail -1' ;;
*) echo "usage: board.sh check|start|status|stop"; exit 1 ;;
esac
