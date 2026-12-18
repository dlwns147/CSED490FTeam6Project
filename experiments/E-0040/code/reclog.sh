#!/bin/bash
# jobs.jsonl lines: reclog.sh start RUN_ID LOG CMD | reclog.sh end RUN_ID STATUS
J=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0040/jobs.jsonl
[ "$1" = start ] && echo "{\"run_id\": \"$2\", \"where\": \"gs09 dlimp + pi5-hailo8l\", \"gpus\": 1, \"log\": \"$3\", \"cmd\": \"$4\", \"status\": \"running\", \"start\": $(date +%s)}" >> $J || echo "{\"run_id\": \"$2\", \"event\": \"end\", \"end\": $(date +%s), \"status\": \"$3\"}" >> $J
