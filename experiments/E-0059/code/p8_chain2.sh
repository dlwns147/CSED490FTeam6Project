#!/bin/bash
# E-0059 p8 part 4: the real Pi, used cells only (15 and 95), one job, strictly sequential, in the gs09 container. Pi access only through pi.env (never printed, never written to a file).
# stage 0 preflight (Pi idle, files, state) -> stage 1 ours: chip server up; OLD repo server (own folder, as is) 40 stored requests; NEW p7 server in a NEW folder beside the old files: same 40 requests + host comparison + 2 episodes (cells 15, 95, every picture drawn); down
# -> stage 2 rival: files in, onnx server, part 3 (20 stored inputs vs the host graph), relay, 2 episodes (15, 95, every picture drawn), down; everything this chain put on the Pi is deleted and the listing compared with the one before.
W=/SSD/dl_imp_vla/work/E-0059; O=$W/out2; mkdir -p $O; GPU=${P8_GPU:-4}; CELLS="15 95"
. /NAS/SJ/POSTECH/dl_imp/project/pi.env
K="-o BatchMode=yes -o ConnectTimeout=20 -i $PI_KEY -p $PI_PORT $PI_USER@$PI_HOST"
now(){ date +%s.%N; }
PIRUN(){ ssh $K "$1" < /dev/null; }
mark(){ echo "$1 $(now)" >> $O/marks.txt; }
STATE='cd ~/llm_cost; for c in 0 1 2 3; do echo cpu$c $(cat /sys/devices/system/cpu/cpu$c/cpufreq/scaling_governor) cur $(cat /sys/devices/system/cpu/cpu$c/cpufreq/scaling_cur_freq) min $(cat /sys/devices/system/cpu/cpu$c/cpufreq/scaling_min_freq) max $(cat /sys/devices/system/cpu/cpu$c/cpufreq/scaling_max_freq); done; (vcgencmd get_throttled; vcgencmd measure_clock arm; vcgencmd measure_temp) 2>&1; uptime'
LIST='cd ~/llm_cost; ls -la --time-style=+%s . vla_rt hefs 2>&1 | sed "s#/home/[^/]*/#~/#g"'
TUN=""; REL=""
killpi(){ PIRUN 'for n in pi_policy_server_p7.py pi_policy_server.py pi_turbovla_server.py; do P=$(pgrep -f "hailo-venv/bin/python $n"); [ -n "$P" ] && kill $P; done; sleep 2'; }
cleanup(){ [ -n "$REL" ] && kill $REL 2>/dev/null; [ -n "$TUN" ] && kill $TUN 2>/dev/null
  PIRUN 'for n in pi_policy_server_p7.py pi_policy_server.py npu_server.py pi_turbovla_server.py; do P=$(pgrep -f "hailo-venv/bin/python $n"); [ -n "$P" ] && kill $P; done; sleep 2; rm -rf ~/llm_cost/vla_rt_p8 ~/llm_cost/q_pi9_bc ~/llm_cost/npu_server_p8.log ~/llm_cost/pi_policy_server_p8old.log ~/llm_cost/pi_turbovla_server_p8.log; pgrep -fa "hailo-venv" || echo pi servers stopped' > $O/cleanup.txt 2>&1
  PIRUN "$LIST" > $O/pi_list_after.txt 2>&1; PIRUN "$STATE" > $O/pi_state_after.txt 2>&1; mark chain_end; }
echo "chain start $(date -u) host $(hostname) load $(cut -d' ' -f1-3 /proc/loadavg)"; mark chain_start
PIRUN 'uptime; pgrep -fa "hailo-venv|npu_server|pi_policy|pi_turbovla|python" | grep -v pgrep | cut -c1-120; ls -d ~/llm_cost/vla_rt_p8 ~/llm_cost/q_pi9_bc 2>&1 | head -3; cd ~/llm_cost; sha256sum vla_rt/t2_ours_para_t_pi_full.pt hefs/x4dn3.hef npu_server.py vla_rt/pi_policy_server.py vla_rt/common.py vla_rt/npu_client.py' > $O/pi_preflight2.txt 2>&1
grep -q "^6ff9e84f2926090eedf26a939f3a56e528e6cd9d1ff642206127f549fa8f18ac" $O/pi_preflight2.txt && grep -q "^e68560fc574f8286655c1ac2d9661bd1564d289148b5be5fb5b4d86c3070ec79" $O/pi_preflight2.txt || { echo "PI FILES != EXPECTED"; exit 5; }
if PIRUN 'pgrep -f "hailo-venv/bin/python (npu_server|pi_policy_server|pi_turbovla_server)"' | grep -q .; then echo "A PI SERVER IS ALREADY RUNNING"; exit 6; fi
if PIRUN 'ls -d ~/llm_cost/vla_rt_p8 ~/llm_cost/q_pi9_bc 2>/dev/null' | grep -q .; then echo "A P8 / P5 FOLDER ALREADY EXISTS ON THE PI"; exit 9; fi
PIRUN "$LIST" > $O/pi_list_before.txt 2>&1; PIRUN "$STATE" > $O/pi_state_before.txt 2>&1
trap cleanup EXIT
ss -ltn 2>/dev/null | grep -E ":(9911|9912|9913|9960) " && { echo "PORT BUSY"; exit 7; }
run_ep(){ tag=$1; shift; echo "load $(cut -d' ' -f1-3 /proc/loadavg)" > $O/$tag.load; s=$(now)
  P5_T0=$s P4_NODRAW=0 bash $W/p8_rr2.sh "$@" --out $O/$tag.json > $O/$tag.log 2>&1 < /dev/null; rc=$?; e=$(now); echo "$tag 0 $s $e $rc" >> $O/times.txt; echo "episode $tag rc=$rc $(echo "$e - $s" | bc) s"; }
tunnel(){ ssh -o BatchMode=yes -o ServerAliveInterval=30 -i $PI_KEY -N "$@" -p $PI_PORT $PI_USER@$PI_HOST < /dev/null & TUN=$!; sleep 4; }
# ================= stage 1: ours
mark ours_npu_begin
PIRUN 'cd ~/llm_cost && (NPU_SERVER_HOURS=2 setsid nohup ~/hailo-venv/bin/python npu_server.py x4dn3 > npu_server_p8.log 2>&1 < /dev/null &)'; until PIRUN 'grep -q ready ~/llm_cost/npu_server_p8.log'; do sleep 1; done; mark ours_npu_ready
PIRUN 'mkdir -p ~/llm_cost/vla_rt_p8'
# --- the new folder and its files
PIRUN 'cd ~/llm_cost/vla_rt_p8 && cp ../vla_rt/common.py ../vla_rt/npu_client.py . && ls'
scp -o BatchMode=yes -i $PI_KEY -P $PI_PORT $W/pi_policy_server_p7.py $W/noise_rule.py $W/t2_ours_para_t_pi_full_530.pt $PI_USER@$PI_HOST:llm_cost/vla_rt_p8/ < /dev/null; mark new_files_put
PIRUN 'cd ~/llm_cost/vla_rt_p8 && sha256sum * | sed "s#/home/[^/]*/#~/#g"' > $O/pi_new_hashes.txt 2>&1
PIRUN 'cd ~/llm_cost/vla_rt_p8 && (P7_VLA_DIR=~/llm_cost/vla_rt_p8 P7_LOG=~/llm_cost/vla_rt_p8/srv_p8.jsonl PI_SERVER_HOURS=2 setsid nohup ~/hailo-venv/bin/python pi_policy_server_p7.py t2_ours_para_t_pi_full_530.pt > srv_p8.log 2>&1 < /dev/null &)'; until PIRUN 'grep -q ready ~/llm_cost/vla_rt_p8/srv_p8.log'; do sleep 1; done; mark new_server_ready
tunnel -L 9911:127.0.0.1:9911 -L 9912:127.0.0.1:9912; mark new_tunnel_ready
PIRUN 'for p in $(pgrep -f "hailo-venv/bin/python (npu_server|pi_policy_server_p7)"); do echo PID $p $(tr "\0" " " < /proc/$p/cmdline | sed "s#/home/[^/]*/#~/#g"); ls -l /proc/$p/fd 2>/dev/null | grep -E "\.hef|\.pt|\.onnx|\.npz" | sed "s#/home/[^/]*/#~/#g"; done; cd ~/llm_cost; sha256sum vla_rt_p8/*.pt vla_rt_p8/*.py hefs/x4dn3.hef npu_server.py' > $O/pi_loaded_ours.txt 2>&1
( . /SSD/dl_imp_vla/renv.sh; cd /tmp; CUDA_VISIBLE_DEVICES=$GPU /SSD/dl_imp_vla/env_plus/bin/python -W ignore $W/p8_part4_ours.py new $O/part4_new.json names530.json t2_ours_para_t_pi_full_530.pt > $O/part4_new.log 2>&1 ); echo "part4 new rc=$?"; mark part4_new_done
export PI_NAMES=$W/names530.json PI_HEAD=t2_ours_para_t_pi_full_530.pt
run_ep ours_c15 --policy pi --p7_noise 1 --dauto 1 --suite libero_spatial --v 0 --E 8 --d 2 --mode async --nfe 4 --task 15 --eps 1 --seed 5000 --init0 0 --dev cuda:$GPU --trace 1; PIRUN "$STATE" > $O/pi_state_after_ours_c15.txt 2>&1
mark ours_eps_done
PIRUN 'cat ~/llm_cost/vla_rt_p8/srv_p8.jsonl' > $O/srv_p8.jsonl 2>&1; PIRUN 'cat ~/llm_cost/vla_rt_p8/srv_p8.log' > $O/srv_p8.log 2>&1
kill $TUN; TUN=""; sleep 2; killpi; unset PI_NAMES PI_HEAD
PIRUN 'rm -rf ~/llm_cost/vla_rt_p8 ~/llm_cost/npu_server_p8.log ~/llm_cost/pi_policy_server_p8old.log; ls -d ~/llm_cost/vla_rt_p8 2>&1 | head -1' > $O/ours_removed.txt 2>&1; mark ours_down
# the npu server last
PIRUN 'P=$(pgrep -f "hailo-venv/bin/python npu_server.py"); [ -n "$P" ] && kill $P; sleep 2; rm -f ~/llm_cost/npu_server_p8.log'
echo "chain end $(date -u)"
