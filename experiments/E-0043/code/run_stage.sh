#!/bin/bash
# E-0043 stage S, detached part of launch.sh: run_stage.sh NAME GPUS K. Servers up, all arms on one queue (pool.py), servers down, then the 10 s continuations of every solved moving episode. Resumable.
# EXIT 0 all jsons and continuations present; 1 servers not ready; 4 GPU lost; 5 jobs failed twice; 6 files missing (run launch.sh again). The whole run is held to 24 CPUs (taskset in launch.sh).
N=${1:?name}; G=${2:?gpus}; K=${3:?k}; C=$(dirname $(readlink -f $0)); W=/SSD/dl_imp_vla/work/E-0043/out; O=$W/$N; echo $$ > $W/$N.pid; mkdir -p $O/snaps $O/cont
left() { while read -r l; do o=${l##*--out }; [ -s "$o" ] || echo x; done < $W/$N.jobs | wc -l; }
fin() { trap - TERM INT; for p in $(jobs -rp); do kill $p 2>/dev/null; done; bash $C/servers.sh stop; echo "EXIT $1 $(date +%s)"; exit $1; }
trap 'fin 143' TERM INT
echo "START $(date +%s) gpus $G k $K"; [ -e $O/GPU_LOST ] && mv $O/GPU_LOST $W/$N.GPU_LOST.$(date +%s)
if [ $(left) -gt 0 ]; then bash $C/servers.sh start "${G//,/ }" "rel bc pi0" || fin 1; python3 $C/pool.py $W/$N.jobs $G $K & wait $!; r=$?; bash $C/servers.sh stop; [ $r = 0 ] || fin $r; [ $(left) = 0 ] || fin 6; fi
TS=$(ls $O/*_mov_t*.json | sed 's/.*_mov_t\([0-9]*\)_.*/\1/' | sort -un); a=$(date +%s); i=0; GA=(${G//,/ })
for t in $TS; do for h in 0 1; do o=$O/cont/t${t}_$h; [ -s $o.json ] && continue; i=$((i+1)); while [ $(jobs -rp | wc -l) -ge 20 ]; do sleep 1; done
  (E43_ACC=1 E41_SHARD=$h E38_GL=${GA[$((i%${#GA[@]}))]} bash $C/run_py.sh continue.py $t $o.part $O/snaps > $o.log 2>&1 && mv $o.part $o.json) & done; done; wait
n=$(ls $O/cont/*.json 2>/dev/null | wc -l); w=$(echo $TS | wc -w); echo "STAGE cont $n of $((2*w)) wall $(($(date +%s)-a)) s"; [ $n = $((2*w)) ] || fin 6; fin 0
