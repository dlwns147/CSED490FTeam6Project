#!/bin/bash
# pull finished gs09 base-shard outputs (json+log) into the login work dir used by slurm_base_finalize.py; run from project root after the gs09 lanes ended
D=/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/work/E-0035/basefull
ssh -o ControlPath=none gs02-gs09 'docker exec dlimp tar c -C /SSD/dl_imp_vla/work/E-0035/basefull --exclude="shard*" --exclude="lane_*" .' | tar x -C $D --skip-old-files
# lane end lines (gs09 cannot write the login jobs.jsonl): cat the .end files from /SSD/dl_imp_vla/work/E-0035/basefull/E-0035-basefull-g*3.end into jobs.jsonl
