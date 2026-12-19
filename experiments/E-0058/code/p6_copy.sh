#!/bin/bash
# p6 Part 1 step 0 (CPU job, 8 parallel streams): copy openpi venv, checkpoint dir, observations and gs09's code dir of work/E-0058 from gs09 to the Slurm-visible SSD tree; verify sha256 of every file against gs09's.
# File lists grp0..7.lst (balanced by size) in results/probes/p6_data. src.sha256 = sha256 of every file on gs09 (made by the first, cancelled attempt of this job).
P=/login2-data/leesangjun/SJ/POSTECH/dl_imp/project/experiments/E-0058; D=/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/work/E-0058; O=$P/results/probes/p6_data; mkdir -p $D
SSHC="ssh -F /data-store1/leesangjun/dl_imp_vla/ssh_config -o ControlMaster=no -o ControlPath=none gs02-gs09"
s=$(date +%s); echo "START $s $(hostname)"
for i in 0 1 2 3 4 5 6 7; do ( $SSHC "docker exec -i dlimp tar cf - -C /SSD/dl_imp_vla/work/E-0058 -T -" < $O/grp$i.lst | tar xf - -C $D; echo "grp$i rc ${PIPESTATUS[*]}" ) & done; wait
(cd $D && find openpi_venv openpi_data b code -type f -print0 | xargs -0 -P8 sha256sum | sort -k2) > $O/dst.sha256
if cmp -s $O/src.sha256 $O/dst.sha256; then echo "CHECKSUMS EQUAL $(wc -l < $O/src.sha256) files"; rc=0; else echo CHECKSUM_MISMATCH; diff $O/src.sha256 $O/dst.sha256 | head; rc=1; fi
echo "EXIT $rc $(date +%s)"; exit $rc
