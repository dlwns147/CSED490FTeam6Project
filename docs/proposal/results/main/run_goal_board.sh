#!/bin/bash
# gs09 container: LIBERO-PRO Goal (object / lan; tasks 1-6, 8, 9: 0 and 7 have nothing to slide; added 2026-12-20, see run_goal_gpu.sh), copy of run_pro_board.sh. Ours: t2_goal_dagger2_pro_pi_full.pt (same 51 tensors as the GPU's t2_goal_dagger2.pt, text table = g264 names). Was: LIBERO-PRO (object / lan / swap; Spatial, Object, LIBERO-10) with the target sliding at 10 cm/s, every policy computed on the real Pi.
# Rounds of 90 starts per policy (round r = init state r): ours, TurboVLA, SmolVLA. Finished outputs are skipped, so it can be restarted. usage: run_pro_board.sh "ROUNDS" "ARMS" [LIMIT jobs per arm]
# PAR simulators run at once; mux.py passes their requests to the Pi one at a time, and the simulated delay is the compute time the Pi reports, so waiting in the queue does not count.
# rt_eval_p4.py with P4_NODRAW=1 is rt_eval_exp.py that skips pictures no decision reads (identical episodes: nd2.sh).
W=/SSD/dl_imp_vla/work/mainmv; Q=/SSD/dl_imp_vla/q_pi9; H=/SSD/dl_imp_vla/handover/part1; O=$W/pro; RT=/SSD/dl_imp_vla/rt; mkdir -p $O; cd $W; . /NAS/SJ/POSTECH/dl_imp/project/pi.env; LIM=${3:-999}; RS=$1; AS=$2; PAR=${PAR:-10}; J=(); : > $W/failed.txt
[ "$AS" = smol ] && [ ! -e $W/smol_more ] && { echo "SKIPPED: SmolVLA rounds 1-2 (about 12 Pi hours; touch smol_more to run them)"; exit; }
EV=/SSD/dl_imp_vla/work/E-0059b/experiments/E-0059/code/rt_eval_p4.py
RED(){ sed -E "s#[A-Za-z0-9_.-]+@[0-9A-Za-z.:-]+#PI#g; s#${PI_HOST//./\\.}#PIHOST#g; s#${PI_KEY//./\\.}#KEY#g"; }
PI(){ ssh -o LogLevel=ERROR -o BatchMode=yes -o ConnectTimeout=20 -i $PI_KEY -p $PI_PORT $PI_USER@$PI_HOST "$1" < /dev/null 2>&1 | RED; }
PUT(){ d=${@: -1}; scp -q -r -o LogLevel=ERROR -o BatchMode=yes -i $PI_KEY -P $PI_PORT "${@:1:$#-1}" $PI_USER@$PI_HOST:llm_cost/$d 2>&1 | RED; }
down(){ [ -n "$MUX" ] && kill $MUX 2>/dev/null; MUX=""; [ -n "$REL" ] && kill $REL 2>/dev/null; [ -n "$TUN" ] && kill $TUN 2>/dev/null; REL=""; TUN=""; PI 'for n in pi_turbovla_server.py pi_smolvla_server.py pi_policy_server.py npu_server.py; do P=$(pgrep -f "hailo-venv/bin/python $n"); [ -n "$P" ] && kill $P; done; sleep 1; rm -rf ~/llm_cost/q_pi9 ~/llm_cost/smolvla_libero ~/llm_cost/pi_smolvla_server.py ~/llm_cost/main_*.log ~/llm_cost/vla_rt/main_head_*.pt'; }
tunnel(){ ssh -o LogLevel=ERROR -o BatchMode=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=10 -o ExitOnForwardFailure=yes -i $PI_KEY -N -L $1:127.0.0.1:$1 -p $PI_PORT $PI_USER@$PI_HOST < /dev/null > /dev/null 2>&1 & TUN=$!; sleep 4; }
waitpi(){ PI "for i in \$(seq 1200); do grep -q ready ~/llm_cost/$1 && echo $1 ready && exit; sleep 1; done; echo NOT READY; tail -3 ~/llm_cost/$1" | tee $W/wait.txt; grep -q "NOT READY" $W/wait.txt && { echo "STOP: server"; exit 8; }; }
relay(){ (. /SSD/dl_imp_vla/renv.sh; export HF_HUB_OFFLINE=1; cd /tmp; exec /SSD/dl_imp_vla/env/bin/python $1 9960 > $W/relay.log 2>&1) & REL=$!; sleep 2; until grep -q ready $W/relay.log; do sleep 2; kill -0 $REL || { echo "STOP: relay died"; exit 8; }; done; }
PI 'pgrep -f "hailo-venv/bin/python (npu_server|pi_policy_server|pi_turbovla_server|pi_smolvla_server)"' | grep -q . && { echo "STOP: the Pi is in use"; exit 6; }
mux(){ python3 $W/mux.py $1 $2 $3 > $W/mux.log 2>&1 & MUX=$!; sleep 1; kill -0 $MUX || { echo 'STOP: mux died'; exit 8; }; }
trap 'for p in "${J[@]}"; do pkill -P $p 2>/dev/null; kill $p 2>/dev/null; done; down; echo "ENDED $(date +%m-%dT%H:%M)"' EXIT; F=0
job(){ # arm suite kind task round policy-args
  o=$O/$1_$2_$3_t$4_r$5.json; [ -s $o ] && return; N=$((N+1)); [ $N -gt $LIM ] && return
  kill -0 $TUN 2>/dev/null || { echo "STOP: connection lost"; exit 7; }
  kill -0 $MUX 2>/dev/null || { echo "STOP: mux lost"; exit 7; }; [ $(wc -l < $W/failed.txt) -ge 4 ] && { echo "STOP: 4 failed jobs"; exit 9; }
  while :; do L=(); for p in "${J[@]}"; do kill -0 $p 2>/dev/null && L+=($p); done; J=("${L[@]}"); [ ${#J[@]} -lt $PAR ] && break; sleep 1; done
  one "$@" & J+=($!); }
one(){ trap - EXIT; x=""; [ $3 = lan ] && x="--desc_from_bddl 1"; s=$(date +%s); export XDG_RUNTIME_DIR=$(mktemp -d /tmp/xdg-main-XXXX)
  sed "s#^exec .*#exec /SSD/dl_imp_vla/env_pro/bin/python -W ignore $EV \"\$@\"#" /SSD/dl_imp_vla/rt_run_pro.sh > $XDG_RUNTIME_DIR/run.sh
  [ $1 = ours ] && export PI_PORT=9922; export P4_NODRAW=1
  bash $XDG_RUNTIME_DIR/run.sh $6 --dev cuda:$((5+N%3)) --dauto 1 --suite libero_$2_$3 --belt rand --v 10 --rel 0.03 --grel 0.06 --task $4 --eps 1 --seed $((5000+$5)) --init0 $5 $x --out $o > ${o%json}log 2>&1 < /dev/null; rm -rf $XDG_RUNTIME_DIR
  [ -s $o ] && echo "$(date +%m-%dT%H:%M) $(basename $o) $(( $(date +%s)-s ))s" || { echo "FAILED $(basename $o)" | tee -a $W/failed.txt; }; }
drain(){ for p in "${J[@]}"; do wait $p; done; J=(); }
cells(){ for k in ${KINDS:-object lan}; do for t in 1 2 3 4 5 6 8 9; do job $1 $2 $k $t $r "$3"; done; done; }
for r in $RS; do for a in $AS; do N=0; echo "ROUND $r ARM $a $(date +%m-%dT%H:%M)"
 case $a in
 ours) for z in "goal $H/t2_goal_dagger2_pro_pi_full.pt $RT/g264_names.json"; do set -- $z "$1" "$2" "$3"
   PUT $2 vla_rt/main_head_$1.pt
   PI "cd ~/llm_cost && (NPU_SERVER_HOURS=20 setsid nohup ~/hailo-venv/bin/python npu_server.py x4dn3 > main_npu.log 2>&1 < /dev/null &)"; waitpi main_npu.log
   PI "cd ~/llm_cost/vla_rt && (PI_SERVER_HOURS=20 setsid nohup ~/hailo-venv/bin/python pi_policy_server.py main_head_$1.pt > ../main_pol.log 2>&1 < /dev/null &)"; waitpi main_pol.log; tunnel 9912; mux 9922 9912 fixed
   export PI_NAMES=$3 PI_HEAD=main_head_$1.pt; su=$1; shift 3; cells ours $su "--policy pi --E 8 --d 2 --mode async --nfe 4"; drain; down; done;;
 turbo) PI 'mkdir -p ~/llm_cost/q_pi9'; PUT $Q/turbovla_decision_text.onnx $Q/pi_turbovla_server.py q_pi9/
   PI 'cd ~/llm_cost/q_pi9 && (PI_SERVER_HOURS=40 setsid nohup ~/hailo-venv/bin/python pi_turbovla_server.py > ../main_tv.log 2>&1 < /dev/null &)'; waitpi main_tv.log; tunnel 9913; relay /NAS/SJ/POSTECH/dl_imp/project/baselines/serve_turbovla_pi.py; mux 9961 9960 pickle
   for s in goal; do cells turbo $s "--policy remote --rport 9961 --E 12 --d 24 --mode sync"; done; drain; down;;
 smol) PUT /SSD/dl_imp_vla/smolvla_libero $W/pi_smolvla_server.py ""
   PI 'cd ~/llm_cost && (PI_SERVER_HOURS=60 setsid nohup ~/hailo-venv/bin/python pi_smolvla_server.py > main_smol.log 2>&1 < /dev/null &)'; waitpi main_smol.log; tunnel 9914; relay $W/relay_smolvla.py; mux 9961 9960 pickle
   for s in spatial object 10; do cells smol $s "--policy remote --rport 9961 --E 50 --d 606 --wallcap 9000 --mode sync"; done; drain; down;;
 esac; done; done; echo "DONE $(ls $O/*.json | wc -l)"
