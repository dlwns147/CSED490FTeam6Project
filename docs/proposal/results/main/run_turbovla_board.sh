#!/bin/bash
# Runs inside the gs09 container: TurboVLA on the Pi CPU (program of g230) on the starts of our board runs. Finished outputs are skipped, so it can be restarted.
W=/SSD/dl_imp_vla/work/mainmv; RT=/SSD/dl_imp_vla/rt; Q=/SSD/dl_imp_vla/q_pi9; mkdir -p $W/out; cd $W; . /NAS/SJ/POSTECH/dl_imp/project/pi.env
RED(){ sed -E "s#[A-Za-z0-9_.-]+@[0-9A-Za-z.:-]+#PI#g; s#${PI_HOST//./\\.}#PIHOST#g; s#${PI_KEY//./\\.}#KEY#g"; }
PI(){ ssh -o LogLevel=ERROR -o BatchMode=yes -o ConnectTimeout=20 -i $PI_KEY -p $PI_PORT $PI_USER@$PI_HOST "$1" < /dev/null 2>&1 | RED; }
stop(){ [ -n "$REL" ] && kill $REL 2>/dev/null; [ -n "$TUN" ] && kill $TUN 2>/dev/null; PI 'P=$(pgrep -f "hailo-venv/bin/python pi_turbovla_server.py"); [ -n "$P" ] && kill $P; sleep 1; rm -rf ~/llm_cost/q_pi9; echo pi cleaned'; }
PI 'pgrep -f "hailo-venv/bin/python (npu_server|pi_policy_server|pi_turbovla_server)" | head -1; ls -d ~/llm_cost/q_pi9 2>/dev/null' | grep -q . && { echo "STOP: the Pi is in use"; exit 6; }
trap stop EXIT
cat $RT/g221_dag2.jobs $RT/g210_dag2.jobs $RT/g156_dag2.jobs $RT/g219_dag2.jobs 2>/dev/null | python3 -c "
import sys,re
n=dict(libero_10='l10',libero_goal='goal',libero_spatial='sp')
for l in sys.stdin:
    if '--policy pi' not in l: continue
    g=lambda k,d=None:(re.search(r'--'+k+r' (\S+)',l) or [0,d])[1]
    s=g('suite','libero_spatial'); print(f\"--policy remote --rport 9960 --suite {s} --belt {g('belt')} --v {g('v')} --rel {g('rel')} --grel {g('grel')} --task {g('task')} --eps {g('eps')} --seed {g('seed')} --init0 {g('init0','0')} --E 12 --d 24 --dauto 1 --mode sync --out $W/out/pitubo_{n[s]}_rand_v10_sc{g('seed')}_t{g('task')}.json\")" > jobs
echo "jobs $(wc -l < jobs)"; [ "$1" = list ] && { trap - EXIT; exit 0; }
PI 'mkdir -p ~/llm_cost/q_pi9'; scp -q -o LogLevel=ERROR -o BatchMode=yes -i $PI_KEY -P $PI_PORT $Q/turbovla_decision_text.onnx $Q/pi_turbovla_server.py $PI_USER@$PI_HOST:llm_cost/q_pi9/ 2>&1 | RED
PI 'cd ~/llm_cost/q_pi9 && (PI_SERVER_HOURS=30 setsid nohup ~/hailo-venv/bin/python pi_turbovla_server.py > srv.log 2>&1 < /dev/null &); for i in $(seq 60); do grep -q ready srv.log && break; sleep 1; done; cat srv.log; sha256sum turbovla_decision_text.onnx'
ssh -o LogLevel=ERROR -o BatchMode=yes -o ServerAliveInterval=30 -o ExitOnForwardFailure=yes -i $PI_KEY -N -L 9913:127.0.0.1:9913 -p $PI_PORT $PI_USER@$PI_HOST < /dev/null > /dev/null 2>&1 & TUN=$!; sleep 4
(. /SSD/dl_imp_vla/renv.sh; cd /tmp; exec /SSD/dl_imp_vla/env/bin/python /NAS/SJ/POSTECH/dl_imp/project/baselines/serve_turbovla_pi.py 9960 > $W/relay.log 2>&1) & REL=$!
until grep -q ready relay.log 2>/dev/null; do sleep 2; kill -0 $REL || { echo "STOP: relay died"; exit 8; }; done
while read -r l; do o=${l##*--out }; [ -s "$o" ] && continue
  kill -0 $TUN 2>/dev/null && kill -0 $REL 2>/dev/null || { echo "STOP: connection lost"; exit 7; }
  /SSD/dl_imp_vla/rt_run_exp.sh $l > ${o%json}log 2>&1 < /dev/null; rc=$?; echo "$(date +%m-%dT%H:%M) $(basename $o) rc=$rc"; [ -s "$o" ] || { F=$((F+1)); [ ${F:-0} -ge 3 ] && { echo "STOP: 3 failed jobs"; exit 9; }; }
done < jobs
echo "DONE $(ls out/*.json | wc -l) of $(wc -l < jobs)"
