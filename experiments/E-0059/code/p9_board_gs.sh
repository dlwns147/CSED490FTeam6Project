#!/bin/bash
# E-0059 board run on gs09 (Slurm nodes cannot read the Pi key). Runs p9_board_block.sh unchanged except the GPU number (GPU 0 there is another user's).
# usage (project root, login node): p9_board_gs.sh sync | dry B | all       "all": blocks 1..5 one after the other, one rerun of a broken block (at most 2 in all, 12 h cap), then p9_board.sh final
E=experiments/E-0059; R=$E/results/board; AF=$R/attempts.jsonl; GPU=${GPU:-5}; W=/SSD/dl_imp_vla/work/E-0059b; WE=$W/$E
SH="ssh -o BatchMode=yes -o ConnectTimeout=20 -F /data-store1/leesangjun/dl_imp_vla/ssh_config gs02-gs09"; J=$E/jobs.jsonl
inc(){ $SH "docker exec -i dlimp bash -c '$1'"; }
sync_(){ tar cf - $E/code $E/results/panel70_schedule.json $E/results/cells_d1.json $E/results/panel210_manifest.json $E/results/board/expected_hashes.txt $E/results/probes/p7/names530.json | inc "mkdir -p $W && tar -C $W -xf -" || return 1
  inc "mkdir -p /SSD/dl_imp_vla/work_e59p7; cat > /SSD/dl_imp_vla/work_e59p7/t2_ours_para_t_pi_full_530.pt" < /data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/work_e59p7/t2_ours_para_t_pi_full_530.pt || return 1
  inc "sed -i \"s/; GPU=0\$/; GPU=$GPU/; s/--dev cuda:0/--dev cuda:$GPU/\" $WE/code/p9_board_block.sh; grep -c \"GPU=$GPU\$\" $WE/code/p9_board_block.sh; sha256sum /SSD/dl_imp_vla/work_e59p7/*.pt" < /dev/null; }
run(){ # block attempt mode -> returns after the chain ended and its files are here
  local B=$1 A=$2 M=$3 O=$WE/results/board/block$1_a$2 L=$R/block$1_a$2; [ $M = dry ] && O=$W/dry/block$1_a$2 && L=$R/../probes/p9/gsdry/block$1_a$2
  inc "rm -f $O.rc; mkdir -p $O" < /dev/null || return 9
  $SH "docker exec -d dlimp bash -c 'cd $W; bash $WE/code/p9_board_block.sh $B $A $O $M > $O/chain.log 2>&1; echo \$? > $O.rc'" < /dev/null || return 9
  local t0=$(date +%s); until inc "cat $O.rc" < /dev/null 2>/dev/null | grep -q .; do sleep $([ $M = dry ] && echo 3 || echo 30); [ $(( $(date +%s)-t0 )) -gt 18000 ] && return 8; done
  mkdir -p $L; inc "tar -C $O -cf - ." < /dev/null | tar -C $L -xf -; }
case $1 in
 sync) sync_;;
 dry) run $2 1 dry; echo "rc $?"; python3 $E/code/p9_block_check.py $E/results/probes/p9/gsdry/block$2_a1 $2 1 --dry;;
 smoke) # smoke TASK INIT: both arms on one dev70 cell with the real Pi (never a panel cell; nothing under results/board)
  GPU=$GPU python3 - $2 $3 <<'PY' | $SH "docker exec -i dlimp bash -c 'cat > $WE/code/p9_smoke_block.sh; mkdir -p $W/smoke; rm -rf $W/smoke/*; cd $W; bash $WE/code/p9_smoke_block.sh 1 1 $W/smoke real 2>&1 | tail -5; cat smoke/runs.txt; tail -qn 2 smoke/eps/*.log | cut -c1-200'"
import sys,os,json
t,i=map(int,sys.argv[1:]); assert any(c['task']==t and c['init']==i for c in json.load(open('experiments/E-0059/results/cells_d1.json'))['dev70'])
s=open('experiments/E-0059/code/p9_board_block.sh').read(); g=os.environ['GPU']
s=s.replace('; GPU=0\n',f'; GPU={g}\n',1).replace('--dev cuda:0',f'--dev cuda:{g}'); a='\nORDER=$(cat $O/arm_order.txt)'; assert s.count(a)==1
sys.stdout.write(s.replace(a,f'\necho "{t} {i} smoke" > $O/cells.txt'+a))
PY
  ;;
 all) for B in 1 2 3 4 5; do for A in 1 2; do
    grep -q "\"block\": $B, \"attempt\": $A," $AF 2>/dev/null && { grep "\"block\": $B, \"attempt\": $A," $AF | grep -q '"broken": false' && break; continue; }
    [ $A = 2 ] && [ $(grep -c '"attempt": 2' $AF) -ge 2 ] && { echo "STOP: rerun allowance used up"; exit 4; }
    H=$(python3 -c "import json,os;print(sum(a['wall_h']+.25 for a in map(json.loads,open('$AF'))) if os.path.exists('$AF') else 0)"); python3 -c "import sys;sys.exit($H>10)" || { echo "STOP: $H board hours used"; exit 5; }
    id=E-0059-board-b${B}a$A; s=$(date +%s); echo "{\"run_id\": \"$id\", \"where\": \"gs09 container + Pi board\", \"gpus\": 1, \"gpu_ids\": \"$GPU\", \"gpu_type\": \"RTX3090\", \"log\": \"$R/block${B}_a$A/chain.log\", \"cmd\": \"p9_board_gs.sh all (block $B attempt $A)\", \"code_rev\": \"$(git rev-parse --short HEAD)\", \"status\": \"running\", \"host\": \"$(hostname -s)\", \"eta\": \"$(date -d '+110 min' +%Y-%m-%dT%H:%M)\"}" >> $J
    echo "BLOCK $B attempt $A start $(date +%H:%M)"; run $B $A real; rc=$?
    python3 $E/code/p9_block_check.py $R/block${B}_a$A $B $A | tail -1; e=$(date +%s); echo "{\"run_id\": \"$id\", \"status\": \"$([ $rc = 0 ] && echo done || echo failed)\", \"rc\": $rc, \"start\": $s, \"end\": $e}" >> $J
    [ $rc = 0 ] || { echo "STOP: launcher error $rc (the chain on gs09 may still run)"; exit $rc; }
    [ -f $R/block${B}_a$A/preflight_fail.txt ] && { echo "STOP: preflight $(cat $R/block${B}_a$A/preflight_fail.txt)"; exit 6; }
    tail -1 $AF | grep -q '"broken": false' && break; [ $A = 2 ] && { echo "STOP: block $B broke twice"; exit 7; }
  done; done; bash $E/code/p9_board.sh final; echo "FINAL rc $?";;
esac
