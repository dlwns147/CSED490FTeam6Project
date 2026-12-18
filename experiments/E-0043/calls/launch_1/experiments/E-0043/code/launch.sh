#!/bin/bash
# E-0043 stage S full run (the PI launches after the lock), from the project root in dlimp:   bash experiments/E-0043/code/launch.sh full
# Same command = resume. Refuses: no valid prereg.lock for "full", a live run, changed code / units / config / arguments, lost GPU. GPUs 1-3, K clients per GPU from results/config.json, CPUs 40-63 only (24).
# Other names (dry run) take gen_jobs.py arguments: launch.sh dry --dry 1 --tasks 1,6. After EXIT 0 in the log: bash experiments/E-0043/code/finalize.sh full. The board is not used; stageB/ holds the untested board version.
E=experiments/E-0043; N=${1:?name}; shift; W=/SSD/dl_imp_vla/work/E-0043/out; mkdir -p $W/$N; [ -d $E/code ] || { echo "run from the project root"; exit 1; }
if [ $N = full ]; then [ -f $E/prereg.lock ] && grep -q "$(sha256sum < $E/prereg.md | cut -d' ' -f1)" $E/prereg.lock || { echo "no prereg.lock for the present prereg.md"; exit 1; }; [ $# = 0 ] || { echo "the full run takes no arguments: registered panel"; exit 1; }
else [[ "$*" == *"--dry 1"* || "$*" == *"--pilot 1"* ]] || { echo "only full may use the registered units; add --dry 1"; exit 1; }; fi
[ -f $W/$N.pid ] && grep -qa run_stage.sh /proc/$(cat $W/$N.pid)/cmdline 2>/dev/null && { echo "already running"; exit 1; }
H=$( (find $E/code -type f -not -path '*/__pycache__/*' | sort | xargs sha256sum; sha256sum $E/results/{units,ranges,config,tv_pi_ms,tv_pi_ms_rel}.json; echo "$@") | sha256sum | cut -c1-16)
[ -f $W/$N/CODE_REV ] && [ "$(cat $W/$N/CODE_REV)" != $H ] && { echo "code, units, config or arguments changed since the first launch"; exit 1; }; echo $H > $W/$N/CODE_REV
K=$(python3 -c "import json;print(json.load(open('$E/results/config.json'))['clients_per_gpu'])") || exit 2; python3 $E/code/gen_jobs.py $W/$N "$@" || exit 2; for g in 1 2 3; do bash $E/code/gpu_ok.sh $g || { echo "GPU $g lost"; exit 4; }; done
R=E-0043-$N-$(date +%s); bash $E/code/reclog.sh start $R $W/$N.log "code/launch.sh $N $* (stage S, code_rev $H)"; [ -f $W/$N.log ] && mv $W/$N.log $W/$N.log.$(date +%s)
LOG=$W/$N.log bash $E/code/bg.sh taskset -c 40-63 bash -c "bash $PWD/$E/code/run_stage.sh $N 1,2,3 $K; r=\$?; bash $PWD/$E/code/reclog.sh end $R \"EXIT \$r\"; exit \$r"; echo "launched $R, log $W/$N.log, end file $W/$N.end"
