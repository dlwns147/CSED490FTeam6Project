#!/bin/bash
# copies the finished run outputs of p4 from the gs09 container to results/probes/p4/runs (and out4, part files); run from the project root
D=experiments/E-0059/results/probes/p4; mkdir -p $D/runs $D/runs4
ssh gs02-gs09 "docker exec dlimp bash -c 'cd /SSD/dl_imp_vla/work/E-0059/out && tar cf - p1_*.json ct_*.json p5_*.json c_*.json v2*.json 2>/dev/null'" | tar xf - -C $D/runs 2>/dev/null
ssh gs02-gs09 "docker exec dlimp bash -c 'cd /SSD/dl_imp_vla/work/E-0059/out4 && tar cf - *.json 2>/dev/null'" | tar xf - -C $D/runs4 2>/dev/null
for f in part2a.json part3.json; do ssh gs02-gs09 "docker exec dlimp bash -c 'cat /SSD/dl_imp_vla/work/E-0059/$f 2>/dev/null'" > $D/$f.tmp; [ -s $D/$f.tmp ] && mv $D/$f.tmp $D/$f || rm -f $D/$f.tmp; done
ls $D/runs | wc -l; ls $D/runs4
