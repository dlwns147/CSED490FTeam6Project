#!/bin/bash
# usage: p3_resetsh.sh SHARD NSHARD OUT.jsonl  (inside the gs09 container)
echo "START $(date +%s) $(hostname)"; bash /SSD/dl_imp_vla/e59p3/p3_rrpy.sh /SSD/dl_imp_vla/e59p3/p3_resetall.py "$1" "$2" "$3" 2>&1 | grep -E "^[0-9]+ [0-9]+ [0-9]+ |Error|Traceback"; echo "DONE $(date +%s)"
