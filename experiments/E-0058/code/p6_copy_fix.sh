#!/bin/bash
# p6 Part 1 step 0, repair of p6_copy.sh: (a) openpi_venv/bin/python is a symlink to /opt/conda/bin/python3.11 on gs09 (a leftover 0-byte file of the cancelled first attempt sat there): recreate; (b) four checkpoint files > 2 GB (ocdbt d/...) failed in the tar stream: copy them one by one with cat; (c) verify all sha256 and all symlinks again.
P=/login2-data/leesangjun/SJ/POSTECH/dl_imp/project/experiments/E-0058; D=/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/work/E-0058; O=$P/results/probes/p6_data
SSHC="ssh -F /data-store1/leesangjun/dl_imp_vla/ssh_config -o ControlMaster=no -o ControlPath=none gs02-gs09"
s=$(date +%s); echo "START $s $(hostname)"
chmod u+w $D/openpi_venv/bin/python; rm -f $D/openpi_venv/bin/python; ln -s /opt/conda/bin/python3.11 $D/openpi_venv/bin/python
R=openpi_data/openpi-assets/checkpoints/pi05_libero/params/ocdbt.process_0/d
for f in 0eaaecefaa9720d30a32cc56e65fd345 475fab3ee8821662585a8cde3eb32e22 6c54da5a6f62c20a09c0f3f8c3329e00 896bf93c5cf2e8ddd274a6ea0a2feec0; do ( rm -f $D/$R/$f; $SSHC "docker exec dlimp cat /SSD/dl_imp_vla/work/E-0058/$R/$f" > $D/$R/$f; echo "$f rc $?" ) & done; wait
(cd $D && find openpi_venv openpi_data b code -type f -print0 | xargs -0 -P8 sha256sum | sort -k2) > $O/dst.sha256
(cd $D && find openpi_venv openpi_data b code -type l -printf "%p -> %l\n" | sort) > $O/dst_links.txt
if cmp -s $O/src.sha256 $O/dst.sha256 && cmp -s $O/src_links.txt $O/dst_links.txt; then echo "CHECKSUMS EQUAL $(wc -l < $O/src.sha256) files, $(wc -l < $O/src_links.txt) links"; rc=0; else echo MISMATCH; diff $O/src.sha256 $O/dst.sha256 | head -5; diff $O/src_links.txt $O/dst_links.txt | head; rc=1; fi
echo "EXIT $rc $(date +%s)"; exit $rc
