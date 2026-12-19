#!/bin/bash
# gs09 container: SmolVLA (450M) at its Pi time (30.3 s per decision = 606 control steps, its full 50-step chunks), simulation, same 420 starts as the board runs. Finished outputs are skipped.
W=/SSD/dl_imp_vla/work/mainmv; cd $W; mkdir -p smol
awk '{print NR-1" "$0}' jobs | while read -r i l; do o=$(basename "${l##*--out }"); o=$W/smol/${o/pitubo/smol606}; g=$((5+i%3))
 echo "$l" | sed -E "s#--policy remote --rport 9960#--policy smolvla --dev cuda:$g --wallcap 8000#; s#--E 12 --d 24 --dauto 1#--E 50 --d 606#; s#--out .*#--out $o#"; done > smol.jobs
xargs -P 12 -L 1 sh -c 'for a in "$@"; do o=$a; done; [ -s "$o" ] || /SSD/dl_imp_vla/rt_run_exp.sh "$@" > "${o%json}log" 2>&1 < /dev/null; echo "$(date +%H:%M) $(basename $o) $([ -s "$o" ] && echo ok || echo FAILED)"' _ < smol.jobs
echo "DONE $(ls smol/*.json | wc -l) of $(wc -l < smol.jobs)"
