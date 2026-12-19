#!/bin/bash
# p6: run <run_id> <log> <cmd...> as a CPU Slurm job (cpu-max10, nogpu) with jobs.jsonl lines, wait for its end marker (<= 9 min). Usage from project root.
PRE=${PLAIN:+}; [ -z "$PLAIN" ] && PRE="bash $PWD/experiments/E-0058/code/p6_cpu.sh"
R=$1; L=$2; shift 2; P=$PWD; E=experiments/E-0058; T=${TLIM:-30}
echo '{"run_id": "'$R'", "where": "slurm cpu-max10", "gpus": 0, "gpu_ids": "", "gpu_type": "none", "log": "'$P/$L'", "cmd": "'"$*"'", "code_rev": "d78b006f", "status": "running", "host": "'$(hostname -s)'", "eta": "'$(date -d "+${T} min" +%Y-%m-%dT%H:%M)'"}' >> $E/jobs.jsonl
J=$(sbatch -p cpu-max10 -q nogpu -c ${CPUS:-2} --mem ${MEM:-8G} -t $T -J pi_$R -o $P/$L --parsable --wrap "bash -c 's=\$(date +%s); echo START \$s; $PRE $*; rc=\$?; e=\$(date +%s); echo EXIT \$rc \$e; echo \"{\\\"run_id\\\": \\\"$R\\\", \\\"status\\\": \\\"\$([ \$rc = 0 ] && echo done || echo failed)\\\", \\\"rc\\\": \$rc, \\\"start\\\": \$s, \\\"end\\\": \$e}\" >> $P/$E/jobs.jsonl; exit \$rc'")
echo '{"run_id": "'$R'", "event": "submitted", "job_id": "'$J'"}' >> $E/jobs.jsonl
[ -n "$NOWAIT" ] && { echo job $J; exit 0; }
timeout 540 bash -c "while ! grep -q '^EXIT' $L 2>/dev/null; do sleep 4; done"; tail -n ${TAILN:-30} $L | cut -c1-260
