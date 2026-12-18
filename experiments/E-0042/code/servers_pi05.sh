#!/bin/bash
# pi0.5 server for the coverage probe: servers_pi05.sh start GPU PORT | stop     (baselines/serve_pi05.py unchanged; about 1 min to load)
W=/SSD/dl_imp_vla/work/E-0042; mkdir -p $W/out; F=$W/out/pi05.pid
if [ "$1" = start ]; then
  cd /NAS/SJ/POSTECH/dl_imp/project; . /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES
  PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site setsid nohup timeout 6h /SSD/dl_imp_vla/env/bin/python baselines/serve_pi05.py $3 cuda:$2 > $W/out/pi05.log 2>&1 < /dev/null & echo $! > $F
  for i in $(seq 1 60); do grep -q "^ready" $W/out/pi05.log && { echo ready; exit 0; }; sleep 5; done; echo "not ready"; tail -3 $W/out/pi05.log; exit 1
else p=$(cat $F 2>/dev/null); [ -n "$p" ] && grep -qa serve_pi05 /proc/$p/cmdline 2>/dev/null && kill $p; rm -f $F; echo stopped; fi
