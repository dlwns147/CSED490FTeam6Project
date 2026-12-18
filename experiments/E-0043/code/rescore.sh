#!/bin/bash
# E-0043 p4: score the dry5 rows and every decision fixture again against the prereg.md that is in the folder NOW, in a temporary copy with a valid lock of it.
# No GPU, no model call, a few minutes. Run from the project root:  bash experiments/E-0043/code/rescore.sh        (after the lock the PI runs the same command)
# Writes results/smoke/{score_copy.json,score_copy.out,fixtures.json,fixtures.out,rescore.json} and the block between the rescore markers of smoke.md and manifest.md, with the prereg sha256 and code sha256 the scorer really read.
# Refuses (exit != 0) when a stored hash differs from the current prereg.md, when prereg.lock exists and is not its hash, or when a score / fixture row has a problem.   `rescore.sh --check` only compares the stored hashes with the current files.
[ -d experiments/E-0043/code ] || { echo "run from the project root"; exit 1; }
[ -x /SSD/dl_imp_vla/env/bin/python ] && export PY=${PY:-/SSD/dl_imp_vla/env/bin/python}; export PY=${PY:-python3}
exec $PY -B experiments/E-0043/code/rescore.py "$@"
