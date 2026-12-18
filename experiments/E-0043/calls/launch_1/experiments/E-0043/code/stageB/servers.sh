#!/bin/bash
# STAGE B (board run), UNTESTED: written before Revision 2, never run end to end; its paths assume it sits in code/. Its chunks must be changed to those of code/gen_jobs.py before use.
# E-0043 GPU servers: servers.sh start NAME "tv:CK:GPU:PORT ..." ["pi0:GPU:PORT ..."] | stop NAME. Pids in out/NAME.servers; each server in its own session, 20 h lifetime.
W=/SSD/dl_imp_vla/work/E-0043/out; C=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code; N=$2; mkdir -p $W/srv
if [ "$1" = start ]; then
  bash $0 stop $N > /dev/null; . $C/env.sh; : > $W/$N.servers; n=0; rm -f $W/srv/${N}_*.log; export PYTHONDONTWRITEBYTECODE=1
  for x in $3; do IFS=: read -r k a g p <<< "$x"
    if [ $k = tv ]; then cd /tmp; setsid nohup timeout 20h $PY -W ignore $C/serve_tv43.py $a $p cuda:$g > $W/srv/${N}_$p.log 2>&1 < /dev/null & echo $! >> $W/$N.servers
    else cd /NAS/SJ/POSTECH/dl_imp/project; PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site setsid nohup timeout 20h $PY baselines/serve_pi05.py $g cuda:$a > $W/srv/${N}_$g.log 2>&1 < /dev/null & echo $! >> $W/$N.servers; fi; n=$((n+1)); done
  for i in $(seq 90); do r=$(grep -l "^ready" $W/srv/${N}_*.log 2>/dev/null | wc -l); [ $r -ge $n ] && { echo "servers ready $r"; exit 0; }; sleep 5; done; echo "servers NOT ready: $r of $n"; bash $0 stop $N; exit 1
else for p in $(cat $W/$N.servers 2>/dev/null); do grep -qa 'serve_tv43\|serve_pi05' /proc/$p/cmdline 2>/dev/null && { pkill -P $p; kill $p 2>/dev/null; for i in $(seq 20); do kill -0 $p 2>/dev/null || break; sleep 0.5; done; }; done; rm -f $W/$N.servers; echo stopped; fi
