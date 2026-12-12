#!/bin/bash
# Pull g380 rows from gs09, score. Run from the project root after rt/g380.done exists.
set -e
E=experiments/E-0025
R=gs02-gs09:/SSD/sj_dl_imp/dl_imp_vla/rt
ssh gs02-gs09 'test -f /SSD/sj_dl_imp/dl_imp_vla/rt/g380.done' || { echo "g380.done missing"; exit 2; }
rm -f $E/results/finalize.done
mkdir -p $E/results/g380
rsync -a --include='*.json' --include='*.log' --include='manifest.txt' --exclude='*' $R/g380/ $E/results/g380/
rsync -a $R/g380.jobs $E/results/g380_jobs_used.txt
python3 -I $E/code/finalize_scores.py
python3 scripts/score.py $E --out $E/verdict.json
