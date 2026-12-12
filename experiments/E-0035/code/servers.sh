#!/bin/bash
# inside dlimp on gs09: start|stop one pi0.5 teacher per GPU 4-7 (ports 10500+g). Pids in $W/out/servers.pids. Never touches other processes.
W=/SSD/dl_imp_vla/work/E-0035; P=/SSD/dl_imp_vla/env/bin/python; mkdir -p $W/out/srv
if [ "$1" = start ]; then
  . /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; : > $W/out/servers.pids
  for g in 4 5 6 7; do
    cd /NAS/SJ/POSTECH/dl_imp/project; PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site nohup timeout 5h $P /SSD/dl_imp_vla/work/E-0035/code/serve_pi05_mt.py $((10500+g)) cuda:$g > $W/out/srv/pi_$g.log 2>&1 < /dev/null & echo $! >> $W/out/servers.pids
  done
  for i in $(seq 1 90); do n=$(grep -l "^ready" $W/out/srv/*.log 2>/dev/null | wc -l); [ $n -ge 4 ] && { echo "servers ready $n"; exit 0; }; sleep 10; done; echo "servers NOT ready: $n"; exit 1
else
  xargs -r kill < $W/out/servers.pids 2>/dev/null; echo stopped
fi
