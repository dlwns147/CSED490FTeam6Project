#!/bin/bash
# launch_cl.sh: closed-loop episodes of p4 on gs09 GPUs 4-7 (5 clients each, cores 32-63): the 30 development cells x inits 0, 1 x arms PP (moved view) and CC (nominal view) x three heads, one after the other (incumbent first).
# The runner is the E-0042 run_cell.py (copy in cc/: only the head is chosen by P4CKPT and no registered-unit refusal). Resume = same command (finished episodes are kept).
W=/SSD/dl_imp_vla/work/E-0042/p4work; cc=$W/cc; CELLS=$(python3 -c "import json; print(','.join(str(d['id']) for d in json.load(open('$W/data/p4_split.json'))['dev_cells']))"); echo "START $(date +%s) gs09 GPUS=4,5,6,7 cells $CELLS"
rc=0
for spec in "incumbent t2_l10_dagger3bcall.pt" "plain t2_l10_p4_plain.pt" "agree t2_l10_p4_agree.pt"; do set -- $spec; O=$W/cl/$1; mkdir -p $O
  export P4CKPT=$2; python3 $cc/gen_jobs.py $O.jobs --out-dir $O --cells $CELLS --inits 0,1 --seed 5000 --arms PP,CC || { rc=2; break; }
  taskset -c 32-63 python3 $cc/pool.py $O.jobs 4,5,6,7 5; r=$?; n=$(ls $O/*.json 2>/dev/null | wc -l); echo "HEAD $1 pool rc $r episodes $n $(date +%s)"; [ $r != 0 ] && rc=$r
done
echo "EXIT $rc $(date +%s)"; exit $rc
