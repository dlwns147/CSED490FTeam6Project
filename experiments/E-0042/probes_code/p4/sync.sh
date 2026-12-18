#!/bin/bash
# copy code/ and probes_code/p3, p4 to gs09 p4work (run from experiments/E-0042)
tar czf - code probes_code/p3 probes_code/p4 | ssh -F /data-store1/leesangjun/dl_imp_vla/ssh_config gs02-gs09 docker exec -i dlimp bash -c "'W=/SSD/dl_imp_vla/work/E-0042/p4work; mkdir -p \$W; cd \$W; tar xzf - ; rm -rf p3 p4; mv probes_code/p3 p3; mv probes_code/p4 p4; rmdir probes_code; chmod +x p4/*.sh code/*.sh'"
