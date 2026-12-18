#!/bin/bash
# Detached part of launch.sh: board servers up, BOARD (one client), BOARD-MIX, servers down, then SIM (so nothing else of ours loads gs09 during BOARD). run_stage.sh NAME
# Resumable: pool.py skips finished jsons. EXIT 0 all jsons present; 3 board busy / not ready; 4 GPU lost; 5 jobs failed (run launch.sh again).
N=$1; C=$(dirname $(readlink -f $0)); W=/SSD/dl_imp_vla/work/E-0040/out; O=$W/$N; echo $$ > $W/$N.pid
left() { while read -r l; do o=${l##*--out }; [ -s "$o" ] || echo x; done < $W/${N}_$1.jobs | wc -l; }
fin() { bash $C/board.sh stop; rm -f $W/$N.pid; echo "EXIT $1 $(date +%s)"; exit $1; }
trap 'fin 143' TERM INT
echo "START $(date +%s)"; rc=0; [ -e $O/GPU_LOST ] && mv $O/GPU_LOST $W/$N.GPU_LOST.$(date +%s)
if [ $(($(left board) + $(left mix))) -gt 0 ]; then
  bash $C/board.sh start 4 || fin 3
  for s in board mix; do [ $(left $s) = 0 ] && continue; a=$(date +%s); bash $C/board.sh status; python3 $C/pool.py $W/${N}_$s.jobs; rc=$?; echo "STAGE $s rc $rc wall $(($(date +%s)-a)) s load $(cut -d' ' -f1-3 /proc/loadavg)"; [ $rc = 0 ] || fin $rc; done
  bash $C/board.sh stop
fi
a=$(date +%s); python3 $C/pool.py $W/${N}_sim.jobs; rc=$?; echo "STAGE sim rc $rc wall $(($(date +%s)-a)) s"
[ $rc = 0 ] && [ $(($(left board) + $(left mix) + $(left sim))) -gt 0 ] && rc=6; fin $rc
