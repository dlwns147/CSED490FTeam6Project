#!/bin/bash
# run a command inside the gs09 container (cwd = run checkout). Usage: gx.sh 'cmd'
exec ssh -o BatchMode=yes gs02-gs09 docker exec -e IS_SANDBOX=1 dlimp bash -lc "'cd /NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043 && $1'"
