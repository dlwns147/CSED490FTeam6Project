#!/bin/bash
# E-0039 runs. From the project root, inside the dlimp container:
#   bash experiments/E-0039/code/launch.sh                       full run (registered panel; after the prereg lock)
#   bash experiments/E-0039/code/launch.sh NAME gen_jobs-args    any other job list through the same path (smoke); NAME != full, other --seed-base
# GPUs 0-7, 2 clients per GPU, 16 TurboVLA servers. Resume = the same command: finished jsons are kept, the rest is run. It refuses while a run is
# alive, or if code/ or the range file changed since the first launch (then set out/NAME aside, or E39_FORCE=1 if it cannot affect results).
E=experiments/E-0039; N=${1:-full}; shift; W=/SSD/dl_imp_vla/work/E-0039
[ $N = full ] && [ $# -gt 0 ] && { echo "the full run takes no arguments"; exit 1; }
[ $N != full ] && [[ "$*" =~ --seed-base[=\ ]19[0-9]{3}($|\ ) ]] && { echo "19000-19999 are registered seeds: full run only"; exit 1; }
[ $N != full ] && [[ "$*" != *--seed-base* ]] && { echo "a run other than full needs --seed-base (registered seeds are 19000 + 100*task)"; exit 1; }
[ -f $E/results/m2_ranges.json ] || { echo "run from the project root; range files missing"; exit 1; }
mkdir -p $W/out/$N
[ -f $W/out/$N.pid ] && grep -qa run_stage.sh /proc/$(cat $W/out/$N.pid)/cmdline 2>/dev/null && { echo "already running (pid $(cat $W/out/$N.pid))"; exit 1; }
for g in 0 1 2 3 4 5 6 7; do bash $E/code/gpu_ok.sh $g || { echo "GPU $g lost: restart the container first"; exit 4; }; done
H=$( (cd $E && find code results/m2_ranges.json -type f -not -path '*/__pycache__/*' | sort | xargs sha256sum; echo "$@") | sha256sum | cut -c1-16)
[ -f $W/out/$N/CODE_REV ] && [ "$(cat $W/out/$N/CODE_REV)" != "$H" ] && [ -z "$E39_FORCE" ] && { echo "code, ranges or arguments changed since the first launch ($(cat $W/out/$N/CODE_REV) -> $H)"; exit 1; }
[ -f $W/out/$N/CODE_REV ] || echo $H > $W/out/$N/CODE_REV
A=$(( $(grep -cE "\"run_id\": \"E-0039-$N(-r[0-9]+)?\", \"where\"" $E/jobs.jsonl) + 1 )); RID=E-0039-$N; [ $A -gt 1 ] && RID=E-0039-$N-r$A
[ -f $W/out/$N.log ] && mv $W/out/$N.log $W/out/$N.log.$((A-1))
echo "{\"run_id\": \"$RID\", \"where\": \"gs09 dlimp\", \"gpus\": 8, \"gpu_ids\": \"0,1,2,3,4,5,6,7\", \"gpu_type\": \"RTX 3090\", \"log\": \"$W/out/$N.log\", \"cmd\": \"code/launch.sh $N $*\", \"code_rev\": \"$H\", \"status\": \"running\", \"start\": $(date +%s)}" >> $E/jobs.jsonl
LOG=$W/out/$N.log bash $E/code/bg.sh bash $PWD/$E/code/run_stage.sh $N "0 1 2 3 4 5 6 7" 2 "$@"  # detached: survives a session end, not a container restart (then: run this again); $W/out/$N.end at exit
echo "launched $RID (log $W/out/$N.log; end = EXIT line and $W/out/$N.end; EXIT 4 = GPU lost -> restart the container, run the same command again)"
