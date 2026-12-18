#!/bin/bash
# Revision 1: 21 s continuations of the saved states of the moving plate; 10 single-threaded processes (task x init parity). Resumable per file.
cd "$(dirname "$0")"; W=/SSD/dl_imp_vla/work/E-0041/out; O=$W/g3c/cont; mkdir -p $O; i=0
for t in 3 4 5 7 9; do for h in 0 1; do o=$O/t${t}_$h; [ -s $o.json ] && continue; i=$((i+1)); (E41_SHARD=$h E38_GL=$((1+i%3)) bash run_py.sh continue.py $t $o.part $W/g3c/scripted $W/g4c/snaps > $o.log 2>&1 && mv $o.part $o.json) & done; done; wait; echo "EXIT $(ls $O/*.json | wc -l) of 10"
