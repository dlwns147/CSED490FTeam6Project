#!/bin/bash
# smoke: the base checkpoint through the same eval jobs (2 episodes, task 0) so analyze2.py can pair it with the smoke N
W=/SSD/dl_imp_vla/work/E-0035; O=$W/out/smoke2; mkdir -p $O/evalbase; echo "START $(date +%s) $(hostname) GPUS=4,5,6,7"
python3 $W/code/gen_jobs2.py eval $O/eb.jobs --out-dir $O/evalbase --smoke --ckpts base:t2_ours_para_t.pt; python3 $W/code/gen_jobs2.py reg $O/rb.jobs --out-dir $O/evalbase --smoke --ckpts base:t2_ours_para_t.pt
cat $O/eb.jobs $O/rb.jobs > $O/ebrb.jobs; bash $W/code/pool2.sh $O/ebrb.jobs; echo "EXIT 0 $(date +%s)"; ls $O/evalbase
