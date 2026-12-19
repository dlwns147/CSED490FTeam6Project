#!/bin/bash
# E-0059 p5: copy the code a container job needs into /SSD/dl_imp_vla/work/E-0059 (gs09). usage: p5_put.sh file...
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project/experiments/E-0059/code
ssh gs02-gs09 "docker exec -i dlimp bash -c 'mkdir -p /SSD/dl_imp_vla/work/E-0059/out'"
for f in "$@"; do ssh gs02-gs09 "docker exec -i dlimp bash -c 'cat > /SSD/dl_imp_vla/work/E-0059/$f'" < $f; done
ssh gs02-gs09 "docker exec -i dlimp bash -c 'chmod +x /SSD/dl_imp_vla/work/E-0059/*.sh; ls -la /SSD/dl_imp_vla/work/E-0059'"
