#!/bin/bash
# E-0059 p5 board session, one job, strictly sequential, runs in the gs09 container: ours (Pi servers up, part 3, 8 episodes, down), then the rival (files in, server up, part 3, relay, 8 episodes, down, files removed). Pi access only through pi.env (never printed).
W=/SSD/dl_imp_vla/work/E-0059; O=$W/out; mkdir -p $O; GPU=${P5_GPU:-0}; CELLS="15 1397 113 95"
. /NAS/SJ/POSTECH/dl_imp/project/pi.env
K="-o BatchMode=yes -o ConnectTimeout=20 -i $PI_KEY -p $PI_PORT $PI_USER@$PI_HOST"
now(){ date +%s.%N; }
PIRUN(){ ssh $K "$1" < /dev/null; }
mark(){ echo "$1 $(now)" >> $O/marks.txt; }
TUN=""; REL=""
cleanup(){ [ -n "$REL" ] && kill $REL 2>/dev/null; [ -n "$TUN" ] && kill $TUN 2>/dev/null
  PIRUN 'for n in pi_policy_server.py npu_server.py pi_turbovla_server.py; do P=$(pgrep -f "hailo-venv/bin/python $n"); [ -n "$P" ] && kill $P; done; sleep 2; rm -rf ~/llm_cost/q_pi9_bc ~/llm_cost/npu_server_p5.log ~/llm_cost/vla_rt/pi_policy_server_p5.log ~/llm_cost/pi_turbovla_server_p5.log; pgrep -fa "hailo-venv" || echo pi servers stopped' > $O/cleanup.txt 2>&1; mark cleanup_done; }
echo "chain start $(date -u) host $(hostname) load $(cut -d' ' -f1-3 /proc/loadavg)"; mark chain_start
# ---- preflight: the board is ours, idle, files are the ones named
PIRUN 'uptime; pgrep -fa "hailo-venv|npu_server|pi_policy|pi_turbovla|python" | grep -v pgrep | cut -c1-120; ls ~/llm_cost/q_pi9_bc 2>&1 | head -2; cd ~/llm_cost; sha256sum vla_rt/t2_ours_para_t_pi_full.pt hefs/x4dn3.hef npu_server.py vla_rt/pi_policy_server.py vla_rt/common.py vla_rt/npu_client.py' > $O/pi_preflight.txt 2>&1
grep -q "^6ff9e84f2926090eedf26a939f3a56e528e6cd9d1ff642206127f549fa8f18ac" $O/pi_preflight.txt && grep -q "^e68560fc574f8286655c1ac2d9661bd1564d289148b5be5fb5b4d86c3070ec79" $O/pi_preflight.txt || { echo "PI FILES != EXPECTED"; exit 5; }
if PIRUN 'pgrep -f "hailo-venv/bin/python (npu_server|pi_policy_server|pi_turbovla_server)"' | grep -q .; then echo "A PI SERVER IS ALREADY RUNNING"; exit 6; fi
trap cleanup EXIT   # armed only after the checks: a server that is not ours is never touched
ss -ltn 2>/dev/null | grep -E ":(9911|9912|9913|9960) " && { echo "PORT BUSY"; exit 7; }
run_ep(){  # tag nodraw args...
  tag=$1; nd=$2; shift 2; echo "load $(cut -d' ' -f1-3 /proc/loadavg)" > $O/$tag.load; s=$(now)
  P5_T0=$s P4_NODRAW=$nd bash $W/p5_rr.sh "$@" --out $O/$tag.json > $O/$tag.log 2>&1 < /dev/null; rc=$?; e=$(now); echo "$tag $nd $s $e $rc" >> $O/times.txt; echo "episode $tag nodraw=$nd rc=$rc $(echo "$e - $s" | bc) s"
}
order(){ i=0; for c in $CELLS; do if [ $((i%2)) = 0 ]; then echo "$c 0"; echo "$c 1"; else echo "$c 1"; echo "$c 0"; fi; i=$((i+1)); done; }
# ================= stage 1: ours
mark ours_up_begin
PIRUN 'cd ~/llm_cost && (NPU_SERVER_HOURS=2 setsid nohup ~/hailo-venv/bin/python npu_server.py x4dn3 > npu_server_p5.log 2>&1 < /dev/null &)'; until PIRUN 'grep -q ready ~/llm_cost/npu_server_p5.log'; do sleep 1; done; mark ours_npu_ready
PIRUN 'cd ~/llm_cost/vla_rt && (PI_SERVER_HOURS=2 setsid nohup ~/hailo-venv/bin/python pi_policy_server.py t2_ours_para_t_pi_full.pt > pi_policy_server_p5.log 2>&1 < /dev/null &)'; until PIRUN 'grep -q ready ~/llm_cost/vla_rt/pi_policy_server_p5.log'; do sleep 1; done; mark ours_server_ready
ssh -o BatchMode=yes -o ServerAliveInterval=30 -i $PI_KEY -N -L 9911:127.0.0.1:9911 -L 9912:127.0.0.1:9912 -p $PI_PORT $PI_USER@$PI_HOST < /dev/null & TUN=$!; sleep 4; mark ours_tunnel_ready
PIRUN 'for p in $(pgrep -f "hailo-venv/bin/python (npu_server|pi_policy_server)"); do echo PID $p $(tr "\0" " " < /proc/$p/cmdline | sed "s#/home/[^/]*/#~/#g"); ls -l /proc/$p/fd 2>/dev/null | grep -E "\.hef|\.pt|\.onnx|\.npz" | sed "s#/home/[^/]*/#~/#g"; done; cd ~/llm_cost; sha256sum vla_rt/t2_ours_para_t_pi_full.pt hefs/x4dn3.hef npu_server.py vla_rt/pi_policy_server.py vla_rt/common.py vla_rt/npu_client.py' > $O/pi_loaded_ours.txt 2>&1
( . /SSD/dl_imp_vla/renv.sh; cd /tmp; CUDA_VISIBLE_DEVICES=$GPU /SSD/dl_imp_vla/env_plus/bin/python -W ignore $W/p5_part3.py ours $O/part3_ours.json > $O/part3_ours.log 2>&1 ); echo "part3 ours rc=$?"; mark part3_ours_done
export PI_NAMES=/SSD/dl_imp_vla/rt/g339_names.json PI_HEAD=t2_ours_para_t_pi_full.pt
order | while read c nd; do run_ep ours_c${c}_nd${nd} $nd --policy pi --dauto 1 --suite libero_spatial --v 0 --E 8 --d 2 --mode async --nfe 4 --task $c --eps 1 --seed 5000 --init0 0 --dev cuda:$GPU --trace 1; done
mark ours_eps_done
kill $TUN; TUN=""; sleep 2; mark ours_down_begin
PIRUN 'for n in pi_policy_server.py npu_server.py; do P=$(pgrep -f "hailo-venv/bin/python $n"); [ -n "$P" ] && kill $P; done; for i in 1 2 3 4 5 6 7 8 9 10; do pgrep -f "hailo-venv/bin/python (npu_server|pi_policy_server)" >/dev/null || break; sleep 1; done; rm -f ~/llm_cost/npu_server_p5.log ~/llm_cost/vla_rt/pi_policy_server_p5.log'; mark ours_down_end
unset PI_NAMES PI_HEAD
# ================= stage 2: the rival
mark riv_files_begin
PIRUN 'mkdir -p ~/llm_cost/q_pi9_bc'
scp -o BatchMode=yes -i $PI_KEY -P $PI_PORT /SSD/dl_imp_vla/q_pi9_bc/turbovla_decision_text.onnx /SSD/dl_imp_vla/q_pi9_bc/pi_turbovla_server.py $PI_USER@$PI_HOST:llm_cost/q_pi9_bc/ < /dev/null; mark riv_files_done
PIRUN 'cd ~/llm_cost/q_pi9_bc && (PI_SERVER_HOURS=2 setsid nohup ~/hailo-venv/bin/python pi_turbovla_server.py > ../pi_turbovla_server_p5.log 2>&1 < /dev/null &)'; until PIRUN 'grep -q ready ~/llm_cost/pi_turbovla_server_p5.log'; do sleep 1; done; mark riv_server_ready
ssh -o BatchMode=yes -o ServerAliveInterval=30 -i $PI_KEY -N -L 9913:127.0.0.1:9913 -p $PI_PORT $PI_USER@$PI_HOST < /dev/null & TUN=$!; sleep 4; mark riv_tunnel_ready
PIRUN 'for p in $(pgrep -f "hailo-venv/bin/python pi_turbovla_server"); do echo PID $p $(tr "\0" " " < /proc/$p/cmdline | sed "s#/home/[^/]*/#~/#g"); ls -l /proc/$p/fd 2>/dev/null | grep -E "\.onnx" | sed "s#/home/[^/]*/#~/#g"; done; cd ~/llm_cost/q_pi9_bc; sha256sum turbovla_decision_text.onnx pi_turbovla_server.py' > $O/pi_loaded_rival.txt 2>&1
( . /SSD/dl_imp_vla/renv.sh; cd /tmp; CUDA_VISIBLE_DEVICES=$GPU /SSD/dl_imp_vla/env_plus/bin/python -W ignore $W/p5_part3.py rival $O/part3_rival.json > $O/part3_rival.log 2>&1 ); echo "part3 rival rc=$?"; mark part3_rival_done
( cd /tmp; CUDA_VISIBLE_DEVICES=$GPU TV_CK=/SSD/dl_imp_vla/turbo_ft/turbo_bcall.pth exec /SSD/dl_imp_vla/env/bin/python /NAS/SJ/POSTECH/dl_imp/project/baselines/serve_turbovla_pi.py 9960 > $O/relay.log 2>&1 ) & REL=$!
until grep -q ready $O/relay.log; do sleep 3; kill -0 $REL 2>/dev/null || { echo "RELAY DIED"; exit 8; }; done; mark riv_relay_ready
order | while read c nd; do run_ep riv_c${c}_nd${nd} $nd --policy remote --rport 9960 --suite libero_spatial --v 0 --E 12 --d 24 --dauto 1 --mode sync --task $c --eps 1 --seed 5000 --init0 0 --trace 1; done
mark riv_eps_done
kill $REL; REL=""; kill $TUN; TUN=""; sleep 2; mark riv_down_begin
PIRUN 'P=$(pgrep -f "hailo-venv/bin/python pi_turbovla_server.py"); [ -n "$P" ] && kill $P; for i in 1 2 3 4 5 6 7 8 9 10; do pgrep -f "hailo-venv/bin/python pi_turbovla_server" >/dev/null || break; sleep 1; done; rm -rf ~/llm_cost/q_pi9_bc ~/llm_cost/pi_turbovla_server_p5.log'; mark riv_down_end
echo "chain end $(date -u)"
