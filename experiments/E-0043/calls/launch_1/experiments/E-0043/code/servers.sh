#!/bin/bash
# E-0043 stage S GPU servers: servers.sh start "1 2 3" "rel bc pi0" | stop. One server of each kind per GPU, shared by the clients of that GPU: ports 10600 (released TurboVLA), 10601 (TurboVLA-BC), 10602 (pi0.5) + 10 x GPU. Lifetime 12 h.
W=/SSD/dl_imp_vla/work/E-0043/out; C=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code; mkdir -p $W/srv; F=$W/stageS.servers
if [ "$1" = start ]; then
  bash $0 stop > /dev/null; . $C/env.sh; : > $F; n=0; ts=$(date +%s); export CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1; cd /tmp
  for g in $2; do for s in $3; do case $s in
    rel) setsid nohup timeout 12h $PY -W ignore $C/serve_tv43.py rel $((10600+10*g)) cuda:$g > $W/srv/${ts}_rel_$g.log 2>&1 < /dev/null & ;;
    bc) setsid nohup timeout 12h $PY -W ignore $C/serve_tv43.py bc $((10601+10*g)) cuda:$g > $W/srv/${ts}_bc_$g.log 2>&1 < /dev/null & ;;
    pi0) PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site setsid nohup timeout 12h $PY $C/serve_pi05_43.py $((10602+10*g)) cuda:$g > $W/srv/${ts}_pi0_$g.log 2>&1 < /dev/null & ;; esac; echo $! >> $F; n=$((n+1)); done; done
  for i in $(seq 120); do r=$(grep -l "^ready" $W/srv/${ts}_*.log 2>/dev/null | wc -l); [ $r -ge $n ] && { echo "servers ready $r"; exit 0; }; sleep 5; done; echo "servers NOT ready: $r of $n"; bash $0 stop; exit 1
else for p in $(cat $F 2>/dev/null); do grep -qa 'serve_tv43\|serve_pi05_43' /proc/$p/cmdline 2>/dev/null && { pkill -P $p; kill $p 2>/dev/null; for i in $(seq 20); do kill -0 $p 2>/dev/null || break; sleep 0.5; done; }; done; : > $F; echo stopped; fi
