#!/bin/bash
# p6 Part 1 step 0b (openpi_repo, the editable install of the venv) (CPU job): copy the openpi venv, checkpoint dir and observations from gs09 work/E-0058 to the Slurm-visible SSD tree, then verify sha256 of every file.
P=/login2-data/leesangjun/SJ/POSTECH/dl_imp/project/experiments/E-0058; D=/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/work/E-0058; O=$P/results/probes/p6_data; mkdir -p $D $O
SSHC="ssh -F /data-store1/leesangjun/dl_imp_vla/ssh_config gs02-gs09"; G='docker exec dlimp'
s=$(date +%s); echo "START $s $(hostname)"
$SSHC "$G bash -c 'cd /SSD/dl_imp_vla/work/E-0058 && find openpi_repo -type f -print0 | xargs -0 -P8 sha256sum | sort -k2'" > $O/src2.sha256 || { echo FAILCOPY1; exit 1; }
wc -l $O/src2.sha256
$SSHC "$G tar cf - -C /SSD/dl_imp_vla/work/E-0058 openpi_repo" | tar xf - -C $D || { echo FAILTAR; exit 1; }
(cd $D && find openpi_repo -type f -print0 | xargs -0 -P8 sha256sum | sort -k2) > $O/dst2.sha256
if cmp -s $O/src2.sha256 $O/dst2.sha256; then echo "CHECKSUMS EQUAL $(wc -l < $O/src2.sha256) files"; rc=0; else echo CHECKSUM_MISMATCH; diff $O/src2.sha256 $O/dst2.sha256 | head; rc=1; fi
echo "EXIT $rc $(date +%s)"; exit $rc
