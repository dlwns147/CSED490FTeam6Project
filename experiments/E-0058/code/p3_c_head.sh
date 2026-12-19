#!/bin/bash
# p3 Part C: our head (E-0043's OURS arm, async, delay 2, local student) on clean Spatial: E-0043's speed-0 units, inits 10-14, ten tasks, E-0043's runner unchanged, in
#   h381 = our stack as E-0043 ran it, h237 = MuJoCo 2.3.7 + release numpy/opencv/scipy/pillow/torch/transformers overlays (= A.3 arm r4). Usage: p3_c_head.sh ARM "XP prefix" gpu0
W=/SSD/dl_imp_vla/work/E-0058; E=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043; arm=$1; XP=$2; g0=$3; O=$W/c41/head_$arm; mkdir -p $O/snaps
python3 $E/code/gen_jobs.py $O/x --arms OURS --conds s0 > /dev/null; i=0
while read -r l; do l=${l#J }; g=$((g0+i%2)); l=$(echo "$l" | sed "s#--dev cuda:GPU#--dev cuda:$g#; s#$O/x/#$O/#g")
  ( export E38_GL=$g ${XP:+PYTHONPATH=$XP}; bash $E/code/run_job.sh $l > ${l##*--out }.log 2>&1 ) &
  i=$((i+1)); while [ $(jobs -rp | wc -l) -ge 4 ]; do sleep 2; done; done < $O/x.jobs; wait
