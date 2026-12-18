#!/bin/bash
# Inside the dlimp container: start|stop baseline servers for E-0038. Usage: servers.sh start "GPUS" K [PI0_GPUS] | stop
# TurboVLA: one per worker, port 9900+10g+k (g in GPUS, k=1..K); pi0.5: one per GPU in PI0_GPUS, port 10400+10g. Pids in $W/out/servers.pids; each server in its own session (setsid).
W=/SSD/dl_imp_vla/work/E-0038; P=/SSD/dl_imp_vla/env/bin/python; mkdir -p $W/out/srv
if [ "$1" = start ]; then
  GP=$2; K=$3; PG=$4; rm -f $W/out/srv/*.log; . /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; : > $W/out/servers.pids; n=0
  for g in $GP; do for k in $(seq 1 $K); do
    cd /tmp; setsid nohup timeout 12h $P /NAS/SJ/POSTECH/dl_imp/project/baselines/serve_turbovla2.py $((9900+10*g+k)) cuda:$g 0 > $W/out/srv/tv_$g$k.log 2>&1 < /dev/null & echo $! >> $W/out/servers.pids; n=$((n+1))
  done; done
  for g in $PG; do
    cd /NAS/SJ/POSTECH/dl_imp/project; PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site setsid nohup timeout 12h $P baselines/serve_pi05.py $((10400+10*g)) cuda:$g > $W/out/srv/pi_$g.log 2>&1 < /dev/null & echo $! >> $W/out/servers.pids; n=$((n+1))
  done
  for i in $(seq 1 120); do r=$(grep -l "^ready" $W/out/srv/*.log 2>/dev/null | wc -l); [ $r -ge $n ] && { echo "servers ready $r"; exit 0; }; sleep 10; done; echo "servers NOT ready: $r of $n"; exit 1
else
  # only pids that are still our servers (the file may be stale after a restart); wait until they are gone
  for p in $(cat $W/out/servers.pids 2>/dev/null); do grep -qa 'serve_turbovla2\|serve_pi05' /proc/$p/cmdline 2>/dev/null && { kill $p; for i in $(seq 1 20); do kill -0 $p 2>/dev/null || break; sleep 0.5; done; }; done; : > $W/out/servers.pids; echo stopped
fi
