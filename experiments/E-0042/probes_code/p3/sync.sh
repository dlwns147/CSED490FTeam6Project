#!/bin/bash
# copy code/ and probes_code/p3 to gs09 p3work (run from experiments/E-0042)
tar czf - code probes_code/p3 | ssh gs02-gs09 docker exec -i dlimp bash -c "'W=/SSD/dl_imp_vla/work/E-0042/p3work; mkdir -p \$W; cd \$W; tar xzf - ; rm -rf p3; mv probes_code/p3 p3; rmdir probes_code; chmod +x p3/*.sh code/*.sh'"
