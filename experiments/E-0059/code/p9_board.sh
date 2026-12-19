#!/bin/bash
# E-0059 p9 part 4: the board run, block by block, ONE command each (project root, login node; the work runs in a Slurm GPU job, which reaches the Pi through pi.env; this script prints no Pi value):
#   bash experiments/E-0059/code/p9_board.sh 1        # block 1 (14 pairs, both arms) as attempt 1; run 2,3,4,5 the same way, one after the other (one Pi, one board job at a time)
#   bash experiments/E-0059/code/p9_board.sh 1        # again after a BROKEN attempt: the same cells, order, seeds as attempt 2 (refused if attempt 1 was valid, if the block already had a rerun, or if 2 reruns are used up)
#   bash experiments/E-0059/code/p9_board.sh final    # when 5 blocks are valid: analyzer S3 -> results/verdict_record.json + per_unit.jsonl
#   DRY=1 bash experiments/E-0059/code/p9_board.sh 2  # dry run on cpu-max10: stub Pi, fabricated episodes, no simulator and no policy (writes under results/probes/p9/dryrun, never the real attempts file); DRY_FAIL="2:1" breaks block 2 attempt 1, DRY_THROTTLE=0x1 fails the preflight
# Recorded in results/board/attempts.jsonl (one line per attempt, with reasons). The block check is blind to scores. Hours: sum of attempt wall hours + 0.25 h setup per attempt, against the hard cap 12.
E=experiments/E-0059; C=$E/code; J=$E/jobs.jsonl; H=$(hostname -s); rev=$(git rev-parse --short HEAD); M=$1; DRY=${DRY:-0}
if [ $DRY = 1 ]; then R=$E/results/probes/p9/dryrun; AF=$R/attempts.jsonl; else R=$E/results/board; AF=$R/attempts.jsonl; fi; mkdir -p $R; touch $AF
if [ "$M" = final ]; then
  python3 - $AF $R "$E/results/cells_d1.json" <<'PY' || exit 3
import sys,json,subprocess,os; sys.path.insert(0,'experiments/E-0059/code'); import analyze_e0059_throughput as T
AF,R,CF=sys.argv[1:4]; att=[json.loads(l) for l in open(AF) if l.strip()]; hours=sum(a['wall_h']+0.25 for a in att)
lst=[dict(block=a['block'],attempt=a['attempt'],broken=a['broken'],reasons=a['reasons']) for a in att]; json.dump(lst,open(R+'/attempts.json','w'),indent=1)
ok,over,why,valid=T.audit_blocks(lst,hours); print('complete',ok,'over cap',over,'hours',round(hours,2),why,'valid attempts',valid)
import hashlib; sha=hashlib.sha256(open(CF,'rb').read()).hexdigest(); rows=[]
for b,a in sorted(valid.items()):
    d=f'{R}/block{b}_a{a}/eps'; fn=f'{R}/rows_b{b}_a{a}.jsonl'; subprocess.check_call(['python3','experiments/E-0059/code/p9_rows.py',fn,sha,d],env=dict(os.environ,BLOCK=str(b),ATTEMPT=str(a))); rows+=open(fn).read().splitlines(True)
open(R+'/rows_s3.jsonl','w').writelines(rows); print(len(rows),'rows')
PY
  python3 $C/analyze_e0059_throughput.py $R/rows_s3.jsonl --stage S3 --attempts $R/attempts.json --hours $(python3 -c "import json;print(sum(a['wall_h']+0.25 for a in map(json.loads,open('$AF'))))") --out $( [ $DRY = 1 ] && echo $R/verdict_record.json || echo $E/results/verdict_record.json ) --per_unit $( [ $DRY = 1 ] && echo $R/per_unit.jsonl || echo $E/results/per_unit.jsonl ); exit $?
fi
B=$M; case $B in 1|2|3|4|5) ;; *) echo "usage: p9_board.sh 1..5|final"; exit 2;; esac
read ATT REASON < <(python3 - $AF $B <<'PY'
import sys,json; AF,B=sys.argv[1],int(sys.argv[2]); a=[json.loads(l) for l in open(AF) if l.strip()]; mine=[x for x in a if x['block']==B]; reruns=sum(1 for x in a if x['attempt']==2)
if not mine: print(1,'ok')
elif mine[-1]['broken'] and len(mine)==1 and reruns<2: print(2,'ok')
elif not mine[-1]['broken']: print(0,'block_already_valid')
elif len(mine)>=2: print(0,'second_break_campaign_incomplete')
else: print(0,'rerun_allowance_used_up')
PY
); [ "$ATT" = 0 ] && { echo "REFUSED: $REASON"; exit 4; }
OUT=$R/block${B}_a$ATT; id=E-0059-p9-board-b${B}a$ATT; [ $DRY = 1 ] && id=E-0059-p9-dry-b${B}a$ATT; log=$E/results/probes/p9/logs/$id.log; mkdir -p $E/results/probes/p9/logs
echo "{\"run_id\": \"$id\", \"where\": \"slurm $([ $DRY = 1 ] && echo cpu-max10 stub || echo 'gpu + Pi board')\", \"gpus\": $([ $DRY = 1 ] && echo 0 || echo 1), \"gpu_ids\": \"\", \"gpu_type\": \"$([ $DRY = 1 ] && echo none || echo 'RTX3090|RTXA5000')\", \"log\": \"$log\", \"cmd\": \"p9_board_block.sh $B $ATT $OUT (DRY=$DRY)\", \"code_rev\": \"$rev\", \"status\": \"running\", \"host\": \"$H\", \"eta\": \"$(date -d '+90 min' +%Y-%m-%dT%H:%M)\"}" >> $J
RUN="env DRY_FAIL=$DRY_FAIL DRY_FAIL_TASK=$DRY_FAIL_TASK DRY_THROTTLE=${DRY_THROTTLE:-0x80000} bash $C/p8_cjob.sh $id $log bash $C/p9_board_block.sh $B $ATT $OUT $([ $DRY = 1 ] && echo dry || echo real)"
if [ $DRY = 1 ]; then
  jid=$(sbatch -p cpu-max10 -q nogpu -c 4 --mem 8G -t 30 -J pi_E0059-$id --parsable -o $log.slurm --wrap "cd $PWD && bash $E/code/p7_sif.sh $RUN; bash $E/code/p7_sif.sh python3 $C/p9_block_check.py $OUT $B $ATT --dry --attempts $AF")
else
  KD=$(. ./pi.env; dirname "$PI_KEY")   # the key directory is bound read-only into the image (SINGULARITY_BIND), nothing is printed or written
  jid=$(SINGULARITY_BIND="$KD:$KD:ro" sbatch -p RTX3090,RTXA5000 --gres=gpu:1 -c 8 --mem 48G -t 330 -J pi_E0059-$id --parsable -o $log.slurm --export=ALL cluster/job.sbatch bash -c "$RUN; python3 $C/p9_block_check.py $OUT $B $ATT")
fi
echo "{\"run_id\": \"$id\", \"event\": \"submitted\", \"job_id\": \"$jid\"}" >> $J; echo "$id $jid (attempt $ATT; after it ends read $OUT/block_check.json)"
