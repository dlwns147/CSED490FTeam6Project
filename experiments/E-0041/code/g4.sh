#!/bin/bash
# g4 smoke, resumable (finished jsons are skipped): 3 GPUs x 2 workers, 6 TurboVLA servers.
cd "$(dirname "$0")"; W=/SSD/dl_imp_vla/work/E-0041; bash servers.sh start "1 2 3" 2 "" && python3 pool.py $W/out/${1:-g4c}.jobs; r=$?; bash servers.sh stop; echo "EXIT $r $(date +%s)"
