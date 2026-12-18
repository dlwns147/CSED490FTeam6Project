#!/bin/bash
# E-0043 board: our policy (Hailo encoder + head) and TurboVLA (CPU) as two servers, and the tunnel. Usage: board.sh check | put rel|bc | start rel|bc [HOURS] | status | logs DIR | stop | clean
# put: copies the two servers, tv_io.py, the text / statistics file and the ONNX graph (427 MB) to ~/llm_cost/e43 and checks the hashes. start: check, verify all hashes, start the servers, open local ports 19911 (encoder), 19912 (ours), 19913 (TurboVLA).
# stop: fetches the board's own logs FIRST (to out/boardlogs/<time>), then ends only the pids written by start; files stay. clean: stop and remove ~/llm_cost/e43. Access values come from pi.env only and are masked in all output and in fetched logs.
P=/NAS/SJ/POSTECH/dl_imp/project; W=/SSD/dl_imp_vla/work/E-0043/out; C=$P/experiments/E-0043/code; mkdir -p $W/boardlogs; . $P/pi.env
KEY=$(eval echo $PI_KEY); O="-o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=15 -o ServerAliveCountMax=4 -o ControlMaster=no -o ControlPath=none"
san() { sed -e "s/$PI_HOST/<host>/g" -e "s#/home/$PI_USER#~#g" -e "s/$PI_USER/<user>/g" -e "s#$(basename $KEY)#<key>#g"; }
pi() { ssh $O -i $KEY -p $PI_PORT $PI_USER@$PI_HOST "$@" < /dev/null 2>&1 | san; return ${PIPESTATUS[0]}; }
send() { ssh $O -i $KEY -p $PI_PORT $PI_USER@$PI_HOST "cat > ~/llm_cost/e43/$2" < $1 2>&1 | san; return ${PIPESTATUS[0]}; }
tun_alive() { [ -f $W/tunnel.pid ] && grep -qa 19912 /proc/$(cat $W/tunnel.pid)/cmdline 2>/dev/null; }
onnx() { [ $1 = bc ] && echo /SSD/dl_imp_vla/q_pi9_bc/turbovla_decision_text.onnx || echo /SSD/dl_imp_vla/q_pi9/turbovla_decision_text.onnx; }
files() { echo "$C/pi_policy_server43.py pi_policy_server43.py"; echo "$C/pi_tv_server43.py pi_tv_server43.py"; echo "$C/tv_io.py tv_io.py"; echo "/SSD/dl_imp_vla/work/E-0043/tv/aux_$1.npz aux_$1.npz"; echo "$(onnx $1) tv_$1.onnx"; }
case "$1" in
check)
  pi 'o=$(pgrep -af "npu_server|pi_policy|pi_tv_|pi_turbovla|pi_sp_e2e|pi_x4d|hailortcli|llama|smolvla|ollama run" | grep -v pgrep | grep -v "bash -c"); l=$(ss -ltn | grep -E ":(9911|9912|9913) "); f=$(df --output=avail -BM / | tail -1 | tr -dc 0-9); u=$(cut -d" " -f1 /proc/loadavg)
      echo "free ${f} MB, load $u, $(vcgencmd measure_temp), $(vcgencmd get_throttled)"; [ -n "$o$l" ] && { echo "BUSY: $o $l" | cut -c1-200; exit 3; }; awk "BEGIN{exit !($u>1.0)}" && { echo "BUSY: load $u"; exit 3; }; [ $f -ge 1536 ] || { echo "LOW SPACE"; exit 4; }; echo idle' ;;
put)
  pi 'mkdir -p ~/llm_cost/e43'; files $2 | while read -r a b; do h=$(sha256sum < $a | cut -c1-64); pi "echo '$h  '\$HOME/llm_cost/e43/$b | sha256sum -c --status 2>/dev/null" > /dev/null || send $a $b < $a || exit 8; pi "echo '$h  '\$HOME/llm_cost/e43/$b | sha256sum -c --status" > /dev/null || { echo "HASH MISMATCH $b"; exit 5; }; done || exit 5; pi 'cd ~/llm_cost/e43; ls -la | tail -n +4 | tr -s " " | cut -d" " -f5,9; df --output=avail -BM / | tail -1' ;;
start)
  CK=${2:?rel or bc}; HR=${3:-12}; tun_alive && { echo "already up"; exit 0; }
  bash $0 check || exit 3; [ -n "$(pi 'ls ~/llm_cost/e43/*.jsonl 2>/dev/null')" ] && { bash $0 logs $W/boardlogs/$(date +%s)_left || exit 5; }  # logs left by a run that ended without stop
  bash $0 put $CK > /dev/null || { echo "files on the board are wrong"; exit 5; }
  pi "cd ~/llm_cost/e43; sha256sum ~/llm_cost/vla_rt/t2_ours_para_t_pi_full.pt ~/llm_cost/hefs/x4dn3.hef ~/llm_cost/npu_server.py pi_policy_server43.py pi_tv_server43.py tv_io.py aux_$CK.npz tv_$CK.onnx" | tee $W/board_manifest.txt
  for h in 6ff9e84f2926090eedf26a939f3a56e528e6cd9d1ff642206127f549fa8f18ac e68560fc574f8286655c1ac2d9661bd1564d289148b5be5fb5b4d86c3070ec79 $(sha256sum < $(onnx $CK) | cut -c1-64); do grep -q $h $W/board_manifest.txt || { echo "HASH MISMATCH"; exit 5; }; done
  pi "cd ~/llm_cost/e43 && export PYTHONDONTWRITEBYTECODE=1 NPU_SERVER_HOURS=$HR PI_SERVER_HOURS=$HR; rm -f *.log *.jsonl *.pid
      (setsid nohup ~/hailo-venv/bin/python ~/llm_cost/npu_server.py x4dn3 > npu.log 2>&1 < /dev/null & echo \$! > npu.pid)
      for i in \$(seq 60); do grep -q ^ready npu.log && break; sleep 1; done; grep -q ^ready npu.log || { echo 'npu server not ready'; tail -n 3 npu.log; exit 6; }
      (E43_LOG=\$PWD/ours.jsonl setsid nohup ~/hailo-venv/bin/python pi_policy_server43.py t2_ours_para_t_pi_full.pt > ours.log 2>&1 < /dev/null & echo \$! > ours.pid)
      (E43_LOG=\$PWD/tv.jsonl setsid nohup ~/hailo-venv/bin/python pi_tv_server43.py $CK tv_$CK.onnx aux_$CK.npz > tv.log 2>&1 < /dev/null & echo \$! > tv.pid)
      for n in ours tv; do for i in \$(seq 90); do grep -q ^ready \$n.log && break; sleep 1; done; grep -q ^ready \$n.log || { echo \"\$n server not ready\"; tail -n 3 \$n.log; exit 6; }; done; echo 'servers ready'" || { bash $0 stop; exit 6; }
  setsid nohup ssh $O -o ExitOnForwardFailure=yes -i $KEY -N -L 19912:127.0.0.1:9912 -L 19911:127.0.0.1:9911 -L 19913:127.0.0.1:9913 -p $PI_PORT $PI_USER@$PI_HOST > /dev/null 2>&1 < /dev/null & echo $! > $W/tunnel.pid
  for i in $(seq 20); do (exec 3<>/dev/tcp/127.0.0.1/19913) 2>/dev/null && { echo "tunnel up"; exit 0; }; sleep 1; done; echo "tunnel failed"; bash $0 stop; exit 7 ;;
status)
  tun_alive && echo "tunnel up" || echo "tunnel down"
  pi 'cd ~/llm_cost/e43 2>/dev/null || { echo "no servers"; exit 1; }; for n in npu ours tv; do kill -0 $(cat $n.pid 2>/dev/null) 2>/dev/null && echo "$n up" || echo "$n down"; done; wc -l *.jsonl 2>/dev/null; vcgencmd measure_temp; vcgencmd get_throttled; free -m | sed -n 2p; df -h / | tail -1' ;;
logs)
  D=${2:?dir}; mkdir -p $D; r=0; for f in ours.jsonl tv.jsonl npu.log ours.log tv.log; do n=$(pi "wc -c < ~/llm_cost/e43/$f 2>/dev/null" | tr -dc 0-9); [ -n "$n" ] || continue; ssh $O -i $KEY -p $PI_PORT $PI_USER@$PI_HOST "head -c $n ~/llm_cost/e43/$f" < /dev/null > $D/$f.raw 2>/dev/null; [ $(wc -c < $D/$f.raw) = $n ] || { echo "log $f incomplete"; r=1; }; san < $D/$f.raw > $D/$f; rm -f $D/$f.raw; done
  pi 'echo "{\"throttled\": \"$(vcgencmd get_throttled)\", \"temp\": \"$(vcgencmd measure_temp)\", \"uptime_s\": $(cut -d" " -f1 /proc/uptime), \"t\": $(date +%s)}"' > $D/board_state.json; echo "logs -> $D ($(cat $D/*.jsonl 2>/dev/null | wc -l) decisions)"; exit $r ;;
stop)
  D=$W/boardlogs/$(date +%s); k=ok; [ -n "$(pi 'ls ~/llm_cost/e43/*.pid 2>/dev/null')" ] && { for i in 1 2 3; do bash $0 logs $D && { k=ok; break; } || k=bad; sleep 5; done; }
  tun_alive && kill $(cat $W/tunnel.pid); rm -f $W/tunnel.pid
  pi "cd ~/llm_cost/e43 2>/dev/null || { echo 'nothing to stop'; exit 0; };"' for n in tv ours npu; do p=$(cat $n.pid 2>/dev/null); [ -n "$p" ] && grep -qaE "pi_policy_server43|pi_tv_server43|npu_server" /proc/$p/cmdline 2>/dev/null && kill $p; done; sleep 2; rm -f *.pid hailort.log; [ '$k' = ok ] && rm -f *.jsonl *.log; pgrep -af "npu_server|pi_policy|pi_tv_" | grep -v -e pgrep -e "bash -c" || echo "servers stopped"; df --output=avail -BM / | tail -1'; [ $k = ok ] ;;
clean) bash $0 stop; pi 'rm -rf ~/llm_cost/e43; ls -d ~/llm_cost/e43 2>/dev/null || echo "removed ~/llm_cost/e43"; df --output=avail -BM / | tail -1' ;;
*) echo "usage: board.sh check|put|start|status|logs|stop|clean"; exit 1 ;;
esac
