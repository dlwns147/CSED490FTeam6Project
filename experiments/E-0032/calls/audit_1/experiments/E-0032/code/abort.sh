#!/bin/bash
# E-0032: stop the eval pools on gs09 by exact pid (from jobs.jsonl, only E-0032 run ids), write end lines, write results/chain_FAILED.md.
# usage: bash code/abort.sh "reason"   (run from project root; kills nothing else, never touches E-0035)
E=experiments/E-0032
for rid in E-0032-eval-C E-0032-eval-R E-0032-eval-C-rerun E-0032-eval-R-rerun; do
  pid=$(grep "\"run_id\": \"$rid\", \"event\": \"submitted\"" $E/jobs.jsonl | tail -1 | sed 's/.*"pid": \([0-9]*\).*/\1/')
  [ -z "$pid" ] && continue
  ssh -o ControlPath=none gs02-gs09 "docker exec dlimp bash -c 'kill -TERM -$pid 2>/dev/null || kill $pid 2>/dev/null; true'"
  grep -q "\"run_id\": \"$rid\", \"status\": \"\(done\|failed\)\"" $E/jobs.jsonl || echo "{\"run_id\": \"$rid\", \"status\": \"failed\", \"rc\": 143, \"end\": $(date +%s), \"note\": \"aborted by abort.sh: $1\"}" >> $E/jobs.jsonl
done
echo "ABORTED: $1" > $E/results/chain_FAILED.md
