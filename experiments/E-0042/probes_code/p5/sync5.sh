#!/bin/bash
# copy probes_code/p5 to gs09 p5work (run from experiments/E-0042)
tar czf - probes_code/p5 | ssh gs02-gs09 "docker exec -i dlimp bash -c 'W=/SSD/dl_imp_vla/work/E-0042/p5work; mkdir -p \$W/logs \$W/frames \$W/data; cd \$W; tar xzf -; rm -rf p5; mv probes_code/p5 p5; rmdir probes_code; chmod +x p5/*.sh; cp /SSD/dl_imp_vla/work/E-0042/p4work/meta/p4_split.json data/'"
