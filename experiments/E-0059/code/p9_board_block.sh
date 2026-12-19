#!/bin/bash
# E-0059 p9 part 4: ONE BLOCK of the registered board run (14 pairs, both arms, strictly sequential, one Pi), inside the image with 1 GPU (Slurm) -- or DRY=1: no Pi, no simulator, no policy (stub Pi answers, fabricated episode files) to test the plumbing.
# usage: p9_board_block.sh BLOCK ATTEMPT OUTDIR dry|real      (the mode is a REQUIRED argument, not an environment variable: the image runs with a clean environment)  Pi access ONLY through pi.env (PI_HOST PI_PORT PI_USER PI_KEY): no address, port or key is printed or written anywhere here.
# Order = results/panel70_schedule.json: block cells ordered base task then family, arm order alternates (ours first in blocks 1,3,5). Per arm: servers up -> loaded-hash capture -> 14 episodes (fresh process each, --eps 1 --seed 5000 --init0 INIT, every picture drawn) -> servers down, Pi files deleted.
# Preflight (stops with exit 5-9 and no episode): files on the Pi = expected hashes; no process of anyone on the Pi; no p8/p5 folder; ports free; throttled word bits 0-3 clear (0x80000 historic allowed).
# Never run on a cell outside the 70 slot-0 cells of panel210 (guard below), never on dev70.
B=$1; ATT=$2; O=$(realpath -m $3); mkdir -p $O/eps; E=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0059; [ -d $E ] || E=$(cd $(dirname $0)/..; pwd); C=$E/code; case $4 in dry) DRY=1;; real) DRY=0;; *) echo 'mode argument dry|real required'; exit 2;; esac; S=/SSD/dl_imp_vla; SCHED=$E/results/panel70_schedule.json
EXP=$E/results/board/expected_hashes.txt; GPU=0
mark(){ echo "$1 $(date +%s.%N)" >> $O/marks.txt; }
python3 - $SCHED $B $O $E/results/cells_d1.json <<'PY' || exit 3
import json,sys; s=json.load(open(sys.argv[1])); b=[x for x in s['blocks'] if x['block']==int(sys.argv[2])][0]; c=json.load(open(sys.argv[4]))
s0={(x['task'],x['init']) for x in c['panel210'] if x['slot']==0}; bad=[x for x in b['cells'] if (x['task'],x['init']) not in s0]; assert not bad and len(b['cells'])==14,('cells outside slot 0 / not 14',bad)
dev={(x['task'],x['init']) for x in c['dev70']}; assert not any((x['task'],x['init']) in dev for x in b['cells'])
open(sys.argv[3]+'/cells.txt','w').write(''.join(f"{x['task']} {x['init']} {x['family']}\n" for x in b['cells'])); open(sys.argv[3]+'/arm_order.txt','w').write(' '.join(b['arm_order'])); print('guard ok: block',b['block'],'arm order',b['arm_order'],'schedule sha',s.get('schedule_sha256'))
PY
ORDER=$(cat $O/arm_order.txt); echo "block $B attempt $ATT start $(date -u) host $(hostname) DRY=$DRY order $ORDER"; mark chain_start; echo $ATT > $O/attempt.txt; echo $B > $O/block.txt
# ---- the Pi: real ssh through pi.env, or the stub
if [ $DRY = 1 ]; then
  PIRUN(){ echo "STUBPI $(echo "$1" | cut -c1-60)" >> $O/stub_pi_calls.txt
    case "$1" in
      *"for p in \$(pgrep -f \"hailo-venv/bin/python"*) echo "PID 1 ~/hailo-venv/bin/python npu_server.py x4dn3"; echo "PID 2 ~/hailo-venv/bin/python pi_policy_server_p7.py t2_ours_para_t_pi_full_530.pt"; awk '{print $1"  "$2}' $EXP | grep -E "x4dn3|npu_server|common|noise|530|server_p7|npu_client|onnx|pi_turbovla" | sed 's/x4dn3.hef/hefs\/x4dn3.hef/';;
      *"sha256sum * | sed"*) awk '{print $1"  "$2}' $EXP | grep -E "common|npu_client|noise|530|server_p7";;
      *sha256sum*vla_rt/t2_ours*) awk '{print $1"  "$2}' $EXP | grep -E "x4dn3|npu_server|common|npu_client" | sed 's/x4dn3.hef/hefs\/x4dn3.hef/' ; echo "6ff9e84f2926090eedf26a939f3a56e528e6cd9d1ff642206127f549fa8f18ac  vla_rt/t2_ours_para_t_pi_full.pt";;
      *"cat ~/llm_cost/vla_rt_p8/srv_p8.jsonl"*) cat $O/stub_srv.jsonl 2>/dev/null;;
      *"pgrep -f \"hailo-venv/bin/python ("*|*"ls -d ~/llm_cost/vla_rt_p8 ~/llm_cost/q_pi9_bc 2>/dev/null"*) :;;
      *"grep -q ready"*) :;;
      *get_throttled*) for c in 0 1 2 3; do echo "cpu$c ondemand cur 1500000 min 1500000 max 2400000"; done; echo "throttled=${DRY_THROTTLE:-0x80000}"; echo "frequency(48)=1500000000"; echo "temp=45.0'C"; echo " 21:00:00 up 3 days, load average: 0.00, 0.01, 0.00";;
      *) :;;
    esac; return 0; }
  PISCP(){ echo "STUBSCP $*" >> $O/stub_pi_calls.txt; return 0; }
else
  . /NAS/SJ/POSTECH/dl_imp/project/pi.env
  KO="-o BatchMode=yes -o ConnectTimeout=20 -i $PI_KEY -p $PI_PORT $PI_USER@$PI_HOST"
  RED(){ sed -E "s#[A-Za-z0-9_.-]+@[0-9A-Za-z.:-]+#PI#g; s#${PI_HOST//./\\.}#PIHOST#g; s#${PI_KEY//./\\.}#KEY#g"; }   # nothing of the Pi's address or key reaches a file, also in ssh error messages
  PISCP(){ dest=${@: -1}; srcs=("${@:1:$#-1}"); scp -q -o LogLevel=ERROR -o BatchMode=yes -i $PI_KEY -P $PI_PORT "${srcs[@]}" $PI_USER@$PI_HOST:llm_cost/$dest/ < /dev/null 2> >(RED >&2); }
  PIRUN(){ ssh -o LogLevel=ERROR $KO "$1" < /dev/null 2> >(RED >&2); }
fi
STATE='cd ~/llm_cost; for c in 0 1 2 3; do echo cpu$c $(cat /sys/devices/system/cpu/cpu$c/cpufreq/scaling_governor) cur $(cat /sys/devices/system/cpu/cpu$c/cpufreq/scaling_cur_freq) min $(cat /sys/devices/system/cpu/cpu$c/cpufreq/scaling_min_freq) max $(cat /sys/devices/system/cpu/cpu$c/cpufreq/scaling_max_freq); done; (vcgencmd get_throttled; vcgencmd measure_clock arm; vcgencmd measure_temp) 2>&1; uptime'
LIST='cd ~/llm_cost; ls -la --time-style=+%s . vla_rt hefs 2>&1 | sed "s#/home/[^/]*/#~/#g"'
TUN=""; REL=""; RC=0
killpi(){ PIRUN 'for n in pi_policy_server_p7.py pi_policy_server.py pi_turbovla_server.py npu_server.py; do P=$(pgrep -f "hailo-venv/bin/python $n"); [ -n "$P" ] && kill $P; done; sleep 2'; }
cleanup(){ [ -n "$REL" ] && kill $REL 2>/dev/null; [ -n "$TUN" ] && kill $TUN 2>/dev/null; killpi
  PIRUN 'rm -rf ~/llm_cost/vla_rt_p8 ~/llm_cost/q_pi9_bc ~/llm_cost/npu_server_p8.log ~/llm_cost/pi_turbovla_server_p8.log; pgrep -fa "hailo-venv" || echo pi servers stopped' > $O/cleanup.txt 2>&1
  PIRUN "$LIST" > $O/pi_list_after.txt 2>&1; PIRUN "$STATE" > $O/pi_state_after.txt 2>&1; mark chain_end; echo "chain exit rc=$RC" >> $O/chain_rc.txt; }
trap 'RC=$?; cleanup' EXIT
# ---- stage 0: preflight
PIRUN 'uptime; pgrep -fa "hailo-venv|npu_server|pi_policy|pi_turbovla|python" | grep -v pgrep | cut -c1-120; ls -d ~/llm_cost/vla_rt_p8 ~/llm_cost/q_pi9_bc 2>&1 | head -3; cd ~/llm_cost; sha256sum vla_rt/t2_ours_para_t_pi_full.pt hefs/x4dn3.hef npu_server.py vla_rt/pi_policy_server.py vla_rt/common.py vla_rt/npu_client.py' > $O/pi_preflight.txt 2>&1
grep -q "^6ff9e84f2926090eedf26a939f3a56e528e6cd9d1ff642206127f549fa8f18ac" $O/pi_preflight.txt && grep -q "^e68560fc574f8286655c1ac2d9661bd1564d289148b5be5fb5b4d86c3070ec79" $O/pi_preflight.txt && grep -q "^4ee55768e81aa1f14caa75a0f24ac82e1cc7ae78a2d126fe2eb5936281aa3aaa" $O/pi_preflight.txt || { echo "PI FILES != EXPECTED"; echo files_mismatch > $O/preflight_fail.txt; RC=5; exit 5; }
if PIRUN 'pgrep -f "hailo-venv/bin/python (npu_server|pi_policy_server|pi_turbovla_server)"' | grep -q .; then echo "A PI SERVER IS ALREADY RUNNING"; echo competing_pi_process > $O/preflight_fail.txt; RC=6; exit 6; fi
if PIRUN 'ls -d ~/llm_cost/vla_rt_p8 ~/llm_cost/q_pi9_bc 2>/dev/null' | grep -q .; then echo "A P8/P5 FOLDER ALREADY ON THE PI"; echo competing_pi_process > $O/preflight_fail.txt; RC=9; exit 9; fi
PIRUN "$LIST" > $O/pi_list_before.txt 2>&1; PIRUN "$STATE" > $O/pi_state_before.txt 2>&1
TH=$(grep -o "throttled=0x[0-9a-fA-F]*" $O/pi_state_before.txt | head -1 | cut -d= -f2); echo "throttled word $TH"; [ -n "$TH" ] && [ $(( TH & 0xF )) -ne 0 ] && { echo "CURRENT UNDER-VOLTAGE/THROTTLING"; echo "throttled $TH" > $O/preflight_fail.txt; RC=10; exit 10; }
[ $DRY = 1 ] || { ss -ltn 2>/dev/null | grep -E ":(9911|9912|9913|9960) " && { echo "PORT BUSY"; echo port_busy > $O/preflight_fail.txt; RC=7; exit 7; }; }
for f in $C/pi_policy_server_p7.py $C/noise_rule.py $S/work_e59p7/t2_ours_para_t_pi_full_530.pt $S/q_pi9_bc/turbovla_decision_text.onnx $S/q_pi9_bc/pi_turbovla_server.py; do h=$(sha256sum $f | cut -d' ' -f1); grep -q "^$h" $EXP || { echo "LOCAL SOURCE HASH NOT REGISTERED: $f"; RC=11; exit 11; }; done; echo "local sources = registered hashes"; mark preflight_ok
# ---- episodes
run_ep(){ arm=$1; task=$2; init=$3; tag=${arm}_${task}_${init}; echo "load $(cut -d' ' -f1-3 /proc/loadavg)" > $O/eps/$tag.load; s=$(date +%s.%N)
  if [ $DRY = 1 ]; then DRY_BLOCK=$B python3 $C/p9_dry_episode.py $arm $task $init $O/eps/$tag.json $O/stub_srv.jsonl $ATT ${DRY_BREAK_ARM:-} > $O/eps/$tag.log 2>&1; rc=$?
  elif [ $arm = ours ]; then PI_NAMES=$E/results/probes/p7/names530.json PI_HEAD=t2_ours_para_t_pi_full_530.pt P5_T0=$s P4_NODRAW=0 CODE=$C bash $C/p9_rr.sh --policy pi --p7_noise 1 --dauto 1 --suite libero_spatial --v 0 --E 8 --d 2 --mode async --nfe 4 --task $task --eps 1 --seed 5000 --init0 $init --dev cuda:0 --trace 1 --out $O/eps/$tag.json > $O/eps/$tag.log 2>&1 < /dev/null; rc=$?
  else P5_T0=$s P4_NODRAW=0 CODE=$C bash $C/p9_rr.sh --policy remote --rport 9960 --suite libero_spatial --v 0 --E 12 --d 24 --dauto 1 --mode sync --task $task --eps 1 --seed 5000 --init0 $init --trace 1 --out $O/eps/$tag.json > $O/eps/$tag.log 2>&1 < /dev/null; rc=$?; fi
  e=$(date +%s.%N); echo "EPISODE $tag block=$B attempt=$ATT rc=$rc start=$s end=$e" >> $O/runs.txt; echo "$tag 0 $s $e $rc" >> $O/times.txt
  PIRUN "$STATE" > $O/pi_state_after_$tag.txt 2>&1
  if [ $DRY = 0 ]; then
    [ -n "$TUN" ] && ! kill -0 $TUN 2>/dev/null && echo tunnel_lost >> $O/flags.txt; [ -n "$REL" ] && ! kill -0 $REL 2>/dev/null && echo relay_lost >> $O/flags.txt
    if [ $arm = ours ]; then PIRUN 'pgrep -f "hailo-venv/bin/python pi_policy_server_p7.py" >/dev/null && pgrep -f "hailo-venv/bin/python npu_server.py" >/dev/null' || echo server_lost >> $O/flags.txt
    else PIRUN 'pgrep -f "hailo-venv/bin/python pi_turbovla_server.py" >/dev/null' || echo server_lost >> $O/flags.txt; fi
  fi
  return $rc; }
runall(){ arm=$1; while read -r task init fam; do run_ep $arm $task $init; r=$?; [ $r -ne 0 ] && RC=1; done < $O/cells.txt; }
tunnel(){ [ $DRY = 1 ] && return 0; ssh -o BatchMode=yes -o ServerAliveInterval=30 -i $PI_KEY -N "$@" -p $PI_PORT $PI_USER@$PI_HOST < /dev/null & TUN=$!; sleep 4; }
stage_ours(){ mark ours_begin
  PIRUN 'cd ~/llm_cost && (NPU_SERVER_HOURS=5 setsid nohup ~/hailo-venv/bin/python npu_server.py x4dn3 > npu_server_p8.log 2>&1 < /dev/null &)'; until PIRUN 'grep -q ready ~/llm_cost/npu_server_p8.log'; do sleep 1; done; mark ours_npu_ready
  PIRUN 'mkdir -p ~/llm_cost/vla_rt_p8; cd ~/llm_cost/vla_rt_p8 && cp ../vla_rt/common.py ../vla_rt/npu_client.py .'
  PISCP $C/pi_policy_server_p7.py $C/noise_rule.py $S/work_e59p7/t2_ours_para_t_pi_full_530.pt vla_rt_p8; mark ours_files_put
  PIRUN 'cd ~/llm_cost/vla_rt_p8 && sha256sum * | sed "s#/home/[^/]*/#~/#g"' > $O/pi_new_hashes.txt 2>&1
  PIRUN 'cd ~/llm_cost/vla_rt_p8 && (P7_VLA_DIR=~/llm_cost/vla_rt_p8 P7_LOG=~/llm_cost/vla_rt_p8/srv_p8.jsonl PI_SERVER_HOURS=5 setsid nohup ~/hailo-venv/bin/python pi_policy_server_p7.py t2_ours_para_t_pi_full_530.pt > srv_p8.log 2>&1 < /dev/null &)'; until PIRUN 'grep -q ready ~/llm_cost/vla_rt_p8/srv_p8.log'; do sleep 1; done; mark ours_server_ready
  tunnel -L 9911:127.0.0.1:9911 -L 9912:127.0.0.1:9912
  PIRUN 'for p in $(pgrep -f "hailo-venv/bin/python (npu_server|pi_policy_server_p7)"); do echo PID $p $(tr "\0" " " < /proc/$p/cmdline | sed "s#/home/[^/]*/#~/#g"); ls -l /proc/$p/fd 2>/dev/null | grep -E "\.hef|\.pt|\.onnx|\.npz" | sed "s#/home/[^/]*/#~/#g"; done; cd ~/llm_cost; sha256sum vla_rt_p8/*.pt vla_rt_p8/*.py hefs/x4dn3.hef npu_server.py' > $O/pi_loaded_ours.txt 2>&1
  PIRUN "$STATE" > $O/pi_state_before_ours.txt 2>&1; runall ours; mark ours_eps_done
  PIRUN 'cat ~/llm_cost/vla_rt_p8/srv_p8.jsonl' > $O/srv_p8.jsonl 2>&1; PIRUN 'cat ~/llm_cost/vla_rt_p8/srv_p8.log' > $O/srv_p8.log 2>&1
  [ -n "$TUN" ] && kill $TUN; TUN=""; sleep 2; killpi; PIRUN 'rm -rf ~/llm_cost/vla_rt_p8 ~/llm_cost/npu_server_p8.log; ls -d ~/llm_cost/vla_rt_p8 2>&1 | head -1' > $O/ours_removed.txt 2>&1; mark ours_down; }
stage_rival(){ mark rival_begin
  PIRUN 'mkdir -p ~/llm_cost/q_pi9_bc'
  PISCP $S/q_pi9_bc/turbovla_decision_text.onnx $S/q_pi9_bc/pi_turbovla_server.py q_pi9_bc; mark rival_files_put
  PIRUN 'cd ~/llm_cost/q_pi9_bc && (PI_SERVER_HOURS=5 setsid nohup ~/hailo-venv/bin/python pi_turbovla_server.py > ../pi_turbovla_server_p8.log 2>&1 < /dev/null &)'; until PIRUN 'grep -q ready ~/llm_cost/pi_turbovla_server_p8.log'; do sleep 1; done; mark rival_server_ready
  tunnel -L 9913:127.0.0.1:9913
  PIRUN 'for p in $(pgrep -f "hailo-venv/bin/python pi_turbovla_server"); do echo PID $p $(tr "\0" " " < /proc/$p/cmdline | sed "s#/home/[^/]*/#~/#g"); done; cd ~/llm_cost/q_pi9_bc; sha256sum turbovla_decision_text.onnx pi_turbovla_server.py' > $O/pi_loaded_rival.txt 2>&1
  if [ $DRY = 0 ]; then ( . $S/renv.sh; export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/.singularity.d/libs; cd /tmp; CUDA_VISIBLE_DEVICES=$GPU TV_CK=$S/turbo_ft/turbo_bcall.pth exec $S/env/bin/python /NAS/SJ/POSTECH/dl_imp/project/baselines/serve_turbovla_pi.py 9960 > $O/relay.log 2>&1 ) & REL=$!
    until grep -q ready $O/relay.log; do sleep 3; kill -0 $REL 2>/dev/null || { echo "RELAY DIED"; echo relay_lost >> $O/flags.txt; RC=8; exit 8; }; done; fi
  mark rival_relay_ready; PIRUN "$STATE" > $O/pi_state_before_rival.txt 2>&1; runall rival; mark rival_eps_done
  [ -n "$REL" ] && kill $REL; REL=""; [ -n "$TUN" ] && kill $TUN; TUN=""; sleep 2; killpi; PIRUN 'rm -rf ~/llm_cost/q_pi9_bc ~/llm_cost/pi_turbovla_server_p8.log'; mark rival_down; }
for a in $ORDER; do stage_$a; done
echo "block $B attempt $ATT chain end $(date -u) rc=$RC (the broken-block check runs after this script: p9_board.sh)"; exit $RC
