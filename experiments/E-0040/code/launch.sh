#!/bin/bash
# E-0040 full run (the PI launches after the lock), from the project root in dlimp:   bash experiments/E-0040/code/launch.sh full [--gpu G]
# Same command = resume. Refuses: no valid prereg.lock for "full", a live run, changed code or arguments, lost GPU, busy board (checked again in run_stage.sh).
# Other names (dry run) take gen_jobs.py arguments for units outside the panel. After EXIT 0 in the log: bash experiments/E-0040/code/finalize.sh full
E=experiments/E-0040; N=${1:?name}; shift; W=/SSD/dl_imp_vla/work/E-0040/out; mkdir -p $W/$N; [ -d $E/code ] || { echo "run from the project root"; exit 1; }
if [ $N = full ]; then [ -f $E/prereg.lock ] && grep -q "$(sha256sum < $E/prereg.md | cut -d' ' -f1)" $E/prereg.lock || { echo "no prereg.lock for the present prereg.md"; exit 1; }; [[ "$*" =~ (--tasks|--init0|--eps|--seed-base) ]] && { echo "the full run uses the registered panel"; exit 1; }; fi
[ -f $W/$N.pid ] && grep -qa run_stage.sh /proc/$(cat $W/$N.pid)/cmdline 2>/dev/null && { echo "already running"; exit 1; }
H=$( (find $E/code -type f -not -path '*/__pycache__/*' | sort | xargs sha256sum; sha256sum experiments/E-0038/results/m2_ranges.json; echo "$@") | sha256sum | cut -c1-16)
[ -f $W/$N/CODE_REV ] && [ "$(cat $W/$N/CODE_REV)" != $H ] && { echo "code or arguments changed since the first launch"; exit 1; }; echo $H > $W/$N/CODE_REV
python3 $E/code/gen_jobs.py $W/$N "$@" || exit 2; G=$(head -1 $W/${N}_board.jobs | cut -d' ' -f2); bash $E/code/gpu_ok.sh $G || { echo "GPU $G lost"; exit 4; }; bash $E/code/board.sh check || exit 3
R=E-0040-$N-$(date +%s); bash $E/code/reclog.sh start $R $W/$N.log "code/launch.sh $N $* (code_rev $H)"; [ -f $W/$N.log ] && mv $W/$N.log $W/$N.log.$(date +%s)
LOG=$W/$N.log bash $E/code/bg.sh bash -c "bash $PWD/$E/code/run_stage.sh $N; r=\$?; bash $PWD/$E/code/reclog.sh end $R \"EXIT \$r\"; exit \$r"; echo "launched $R, log $W/$N.log, end file $W/$N.end"
