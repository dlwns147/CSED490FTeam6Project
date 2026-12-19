#!/bin/bash
# E-0059 p7 part 3: copy the recovered rival checkpoint (only on gs09, read only there) into the cluster copy of the assets; check md5 against the recorded one.
D=/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/turbo_ft/turbo_bcall.pth
[ -f $D ] && [ $(stat -c %s $D) = 1729149231 ] || ssh -F /data-store1/leesangjun/dl_imp_vla/ssh_config -o BatchMode=yes gs02-gs09 "docker exec dlimp cat /SSD/dl_imp_vla/turbo_ft/turbo_bcall.pth" > $D.part && mv $D.part $D
ls -l $D; md5sum $D; echo "expect 79c72e1f9f7fc25127ba716f69c2478c"
