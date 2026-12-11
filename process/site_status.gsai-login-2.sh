#!/bin/bash
# Probe for the PI on gsai-login-2 (watch.py runs it every minute from the project root, 120 s limit). Prints one line
# per condition, nothing when all is well (templates/site_status.example.sh). Lanes: gs09 GPUs 0-7 (dedicated) and
# Slurm RTX3090 (shared, at most 4 GPUs of this project at once (D-013), jobs named pi_*). A gs09 GPU another user holds is
# busy, not idle.
SSH="ssh -o BatchMode=yes -o ConnectTimeout=15 -o ControlMaster=auto -o ControlPath=$HOME/.ssh/cm/%C -o ControlPersist=30m"
out=$(timeout 40 $SSH gs02-gs09 "nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader,nounits" 2>/dev/null)
if [ -z "$out" ]; then echo "stall gs09 unreachable (ssh / nvidia-smi gave nothing)"; else
  while IFS=', ' read -r g util mem; do
    [ "${util:-0}" -lt 5 ] && [ "${mem:-0}" -lt 1000 ] && echo "idle gs09:$g (no job)"
    [ "${util:-0}" -lt 5 ] && [ "${mem:-0}" -ge 1000 ] && \
      $SSH gs02-gs09 "docker exec dlimp nvidia-smi --query-compute-apps=pid --format=csv,noheader -i $g" 2>/dev/null | grep -q . && \
      echo "idle gs09:$g (memory held, 0% use: hung?)"
  done <<< "$out"
fi
# Shared queue: GPUs of our pi_* jobs on RTX3090 (queued + running) vs the limit of 8.
k=$(squeue -h -u "$USER" -p RTX3090,RTXA5000 -o "%j %b" 2>/dev/null | awk '$1 ~ /^pi_/ {n=$2; sub(/.*:/,"",n); s+=(n+0>0?n:1)} END {print s+0}')
[ "${k:-0}" -lt 4 ] && echo "idle shared:RTX3090+RTXA5000 ($k of 4 GPUs)"
# Storage: /login2-data quota (500 GB) and /data-store1 quota (2 TB).
q=$(quota -w 2>/dev/null | awk 'NR>2 && $3+0>0 {u=$2; l=$3; gsub(/[^0-9]/,"",u); gsub(/[^0-9]/,"",l); if (u/l > 0.9) printf "%s %.0f%%\n", $1, 100*u/l}')
[ -n "$q" ] && echo "stall storage quota over 90%: $q"
# Open ssh runs on gs09 (jobs.jsonl lines with "done_file"): print "end <run_id>" once the done file exists.
python3 - <<'PYEOF'
import glob, json, subprocess
last = {}
for f in glob.glob("experiments/*/jobs.jsonl"):
    for ln in open(f):
        try: x = json.loads(ln)
        except ValueError: continue
        if x.get("run_id"): last[x["run_id"]] = {**last.get(x["run_id"], {}), **x}
for r, x in last.items():
    df = x.get("done_file", "")
    if x.get("status") == "running" and x.get("event") == "launch" and df.startswith("gs09:"):
        ok = subprocess.run(["timeout", "30", "ssh", "-o", "BatchMode=yes", "gs02-gs09", "test", "-e", df[5:]], capture_output=True).returncode == 0
        if ok: print(f"end {r} done file present ({df})")
PYEOF
exit 0
