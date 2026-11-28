#!/bin/bash
# Starts one TurboVLA server and one pi0.5 server (2 h timers), renders the demo videos for a few scenes, then stops the servers.
#   bash run_demo.sh OUTDIR [GPU]
OUT=${1:-/NAS/SJ/POSTECH/dl_imp/project/demo/videos}; G=${2:-3}; mkdir -p $OUT; cd /tmp; . /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES
nohup timeout 2h /SSD/dl_imp_vla/env/bin/python /NAS/SJ/POSTECH/dl_imp/project/baselines/serve_turbovla2.py 10050 cuda:$G 0 > /tmp/demo_turbo.log 2>&1 < /dev/null &
(cd /NAS/SJ/POSTECH/dl_imp/project; PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site nohup timeout 2h /SSD/dl_imp_vla/env/bin/python baselines/serve_pi05.py 10450 cuda:$G > /tmp/demo_pi05.log 2>&1 < /dev/null &)
until grep -q "^ready" /tmp/demo_turbo.log && grep -q "^ready" /tmp/demo_pi05.log; do sleep 10; done
P=/SSD/dl_imp_vla/env/bin/python; M=/NAS/SJ/POSTECH/dl_imp/project/demo/make_demo.py
$P $M --suite libero_spatial --task 0 --seed 5000 --v 10 --dev cuda:$G --out $OUT/spatial_t0_10cms.mp4
$P $M --suite libero_object --task 0 --seed 5000 --v 10 --dev cuda:$G --out $OUT/object_t0_10cms.mp4
$P $M --suite libero_goal --task 1 --seed 5000 --v 10 --dev cuda:$G --out $OUT/goal_t1_10cms.mp4
$P $M --suite libero_10 --task 4 --seed 5000 --v 10 --dev cuda:$G --out $OUT/libero10_t4_10cms.mp4
ps -eo pid,args | awk '($2=="timeout" || $2 ~ /dl_imp_vla\/env\/bin\/python/) && /(serve_turbovla2.py 10050|serve_pi05.py 10450)/ {print $1}' | xargs -r kill
rm -f /tmp/demo_turbo.log /tmp/demo_pi05.log; date -u
