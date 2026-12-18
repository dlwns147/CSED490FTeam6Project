#!/bin/bash
# STAGE B (board run), UNTESTED: written before Revision 2, never run end to end; its paths assume it sits in code/. Its chunks must be changed to those of code/gen_jobs.py before use.
# E-0043 detached part of launch.sh: run_stage.sh NAME HOURS. Three lanes side by side: board (GPU 1, one client, both Pi servers up, blocks of one task), gpu (GPU 2, TurboVLA reference arms), pi0 (GPU 3, pi0.5 alone on its GPU);
# then the 10 s continuations of every solved moving episode. Resumable: finished jsons are skipped. The board's own logs are fetched before its servers stop (board.sh stop), on every exit path.
# EXIT 0 all jsons and continuations present; 3 board busy / not ready; 4 GPU lost; 5 a job failed (run launch.sh again); 6 files missing. Pid files stay; whoever reads one checks the process behind it.
N=${1:?name}; HR=${2:-14}; C=$(dirname $(readlink -f $0)); W=/SSD/dl_imp_vla/work/E-0043/out; O=$W/$N; echo $$ > $W/$N.pid; mkdir -p $O/snaps $O/cont
left() { while read -r l; do o=${l##*--out }; [ -s "$o" ] || echo x; done < $W/${N}_$1.jobs | wc -l; }
fin() { trap - TERM INT; for s in board gpu pi0; do p=$(cat $O/$s.pool 2>/dev/null); [ -n "$p" ] && grep -qa pool.py /proc/$p/cmdline 2>/dev/null && kill $p; done; for p in $(jobs -rp); do kill $p 2>/dev/null; done; bash $C/servers.sh stop ${N}_gpu; bash $C/servers.sh stop ${N}_pi0; [ -f $W/tunnel.pid ] && { bash $C/board.sh stop || echo "BOARD LOGS NOT FETCHED: they stay on the Pi"; }; echo "EXIT $1 $(date +%s)"; exit $1; }
trap 'fin 143' TERM INT
pool() { python3 $C/pool.py $W/${N}_$1.jobs & echo $! > $O/$1.pool; wait $!; }
srv() { python3 -c "import json;x=json.load(open('$W/${N}_servers.json'))['$1'];print(x if isinstance(x,str) else ' '.join(x))"; }
lane() { trap - TERM INT; a=$(date +%s); rc=0; case $1 in
  board) bash $C/board.sh start $(srv ck) $HR || { echo "LANE board rc 3"; return 3; }; bash $C/board.sh status; pool board; rc=$?; bash $C/board.sh status; bash $C/board.sh stop || { echo "BOARD LOGS NOT FETCHED"; [ $rc = 0 ] && rc=3; } ;;
  *) bash $C/servers.sh start ${N}_$1 "$(srv $1)" && pool $1; rc=$?; bash $C/servers.sh stop ${N}_$1 ;; esac
  echo "LANE $1 rc $rc wall $(($(date +%s)-a)) s load $(cut -d' ' -f1-3 /proc/loadavg)"; return $rc; }
echo "START $(date +%s)"; [ -e $O/GPU_LOST ] && mv $O/GPU_LOST $W/$N.GPU_LOST.$(date +%s); rc=0; P=()
for s in board gpu pi0; do [ $(left $s) = 0 ] && continue; lane $s & P+=($!); done
for p in "${P[@]}"; do wait $p; r=$?; [ $rc = 0 ] && rc=$r; done
[ $rc = 0 ] && [ $(($(left board) + $(left gpu) + $(left pi0))) -gt 0 ] && rc=6; [ $rc = 0 ] || fin $rc
TS=$(ls $O/*_mov_t*.json | sed 's/.*_mov_t\([0-9]*\)_.*/\1/' | sort -un); a=$(date +%s); i=0
for t in $TS; do for h in 0 1; do o=$O/cont/t${t}_$h; [ -s $o.json ] && continue; i=$((i+1)); while [ $(jobs -rp | wc -l) -ge 6 ]; do sleep 1; done
  (E43_ACC=1 E41_SHARD=$h E38_GL=$((1+i%3)) bash $C/run_py.sh continue.py $t $o.part $O/snaps > $o.log 2>&1 && mv $o.part $o.json) & done; done; wait
n=$(ls $O/cont/*.json 2>/dev/null | wc -l); w=$(echo $TS | wc -w); echo "STAGE cont $n of $((2*w)) wall $(($(date +%s)-a)) s"; [ $n = $((2*w)) ] || fin 6; fin 0
