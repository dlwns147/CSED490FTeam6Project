#!/bin/bash
# E-0011 (P-REDIRECT): mid-episode instruction swap at step 16, 3 heads x {swap, no-swap} x 10 tasks x 4 cells x 3 pinned resets (init 70-72)
cd /SSD/dl_imp_vla/rt; xargs -P 10 -L 1 bash /SSD/dl_imp_vla/rt/g364_one.sh < g364d.jobs; xargs -P 12 -L 1 bash /SSD/dl_imp_vla/rt/g364_one.sh < g364.jobs; date > g364.done
