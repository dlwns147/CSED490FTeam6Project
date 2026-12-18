#!/bin/bash
# E-0042 runs. From the project root, inside the dlimp container:
#   bash experiments/E-0042/code/launch.sh                        full run: the 90 registered units x 4 arms. Refuses without a valid prereg.lock.
#   bash experiments/E-0042/code/launch.sh NAME gen_jobs-args     any other list (smoke): NAME != full, needs --inits without 0 and 1 and --seed other than 5000
# GPUs 4-7, 5 clients each (E42_K), 1 renderer thread a client (E42_THREADS), all on 32 CPU threads (32-63). Resume = the same command: finished episodes are kept. It refuses while a run is alive, or
# if code/ changed since the first launch (then set out/NAME aside, or E42_FORCE=1 if the change cannot affect results).
E=experiments/E-0042; N=${1:-full}; shift; W=/SSD/dl_imp_vla/work/E-0042; GP="4 5 6 7"; K=${E42_K:-5}
[ -f $E/code/panel.json ] || { echo "run from the project root"; exit 1; }
if [ $N = full ]; then
  [ $# -gt 0 ] && { echo "the full run takes no arguments"; exit 1; }
  [ -s $E/prereg.lock ] || { echo "no prereg.lock: the registered run starts after the lock"; exit 1; }
  grep -q "$(sha256sum $E/prereg.md | cut -d' ' -f1)" $E/prereg.lock || { echo "prereg.lock does not match prereg.md"; exit 1; }
else
  [[ "$*" == *--inits* && "$*" == *--seed* ]] || { echo "a run other than full needs --inits and --seed"; exit 1; }
  [[ "$*" =~ --inits[=\ ]([0-9]+,)*[01](,|\ |$) || "$*" =~ --seed[=\ ]500[01]($|\ ) ]] && { echo "inits 0, 1 and seeds 5000, 5001 are registered: full run only"; exit 1; }
fi
mkdir -p $W/out/$N
[ -f $W/out/$N.pid ] && grep -qa run_stage.sh /proc/$(cat $W/out/$N.pid)/cmdline 2>/dev/null && { echo "already running (pid $(cat $W/out/$N.pid))"; exit 1; }
for g in $GP; do bash $E/code/gpu_ok.sh $g || { echo "GPU $g lost: restart the container first"; exit 4; }; done
H=$( (cd $E/code && sha256sum env.sh run_py.sh run_cell.py scene.py policy.py phases.py panel.json gen_jobs.py; echo "$@") | sha256sum | cut -c1-16)
[ -f $W/out/$N/CODE_REV ] && [ "$(cat $W/out/$N/CODE_REV)" != "$H" ] && [ -z "$E42_FORCE" ] && { echo "code or arguments changed since the first launch ($(cat $W/out/$N/CODE_REV) -> $H)"; exit 1; }
[ -f $W/out/$N/CODE_REV ] || echo $H > $W/out/$N/CODE_REV
A=$(( $(grep -cE "\"run_id\": \"E-0042-$N(-r[0-9]+)?\", \"where\"" $E/jobs.jsonl 2>/dev/null) + 1 )); RID=E-0042-$N; [ $A -gt 1 ] && RID=E-0042-$N-r$A
[ -f $W/out/$N.log ] && mv $W/out/$N.log $W/out/$N.log.$((A-1))
echo "{\"run_id\": \"$RID\", \"where\": \"gs09 dlimp\", \"gpus\": 4, \"gpu_ids\": \"4,5,6,7\", \"gpu_type\": \"RTX 3090\", \"log\": \"$W/out/$N.log\", \"cmd\": \"code/launch.sh $N $*\", \"code_rev\": \"$H\", \"status\": \"running\", \"start\": $(date +%s)}" >> $E/jobs.jsonl
LOG=$W/out/$N.log bash $E/code/bg.sh bash $PWD/$E/code/run_stage.sh $N $RID "$GP" $K "$@"
echo "launched $RID (log $W/out/$N.log; end = EXIT line and $W/out/$N.end; EXIT 4 = GPU lost -> restart the container, run the same command again)"
