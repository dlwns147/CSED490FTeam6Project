#!/bin/bash
# copy code/ to gs09 /SSD/dl_imp_vla/work/E-0057/code (run from experiments/E-0057)
tar czf - code | ssh gs02-gs09 docker exec -i dlimp bash -c "'W=/SSD/dl_imp_vla/work/E-0057; mkdir -p \$W; cd \$W; tar xzf -; chmod +x code/*.sh'"
