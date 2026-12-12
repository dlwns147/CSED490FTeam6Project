#!/bin/bash
# Inside the dlimp container: start|stop the baseline servers for call 2. TurboVLA: ports 9900+10g+k on GPU g (g=4..7,k=1,2); pi0.5: ports 10400+10g+k on GPUs 6,7. Pids in $W/out/servers.pids.
W=/SSD/dl_imp_vla/work/E-0033; P=/SSD/dl_imp_vla/env/bin/python; mkdir -p $W/out/srv
if [ "$1" = start ]; then
  . /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; : > $W/out/servers.pids
  for g in 4 5 6 7; do for k in 1 2; do
    cd /tmp; nohup timeout 4h $P /NAS/SJ/POSTECH/dl_imp/project/baselines/serve_turbovla2.py $((9900+10*g+k)) cuda:$g 0 > $W/out/srv/tv_$g$k.log 2>&1 < /dev/null & echo $! >> $W/out/servers.pids
  done; done
  for g in 6 7; do for k in 1 2; do
    cd /NAS/SJ/POSTECH/dl_imp/project; PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site nohup timeout 4h $P baselines/serve_pi05.py $((10400+10*g+k)) cuda:$g > $W/out/srv/pi_$g$k.log 2>&1 < /dev/null & echo $! >> $W/out/servers.pids
  done; done
  for i in $(seq 1 90); do n=$(grep -l "^ready" $W/out/srv/*.log 2>/dev/null | wc -l); [ $n -ge 12 ] && { echo "servers ready $n"; exit 0; }; sleep 10; done; echo "servers NOT ready: $n"; exit 1
else
  xargs -r kill < $W/out/servers.pids 2>/dev/null; echo stopped
fi
