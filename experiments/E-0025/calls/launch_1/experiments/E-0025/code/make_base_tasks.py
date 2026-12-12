"""Write experiments/E-0025/base_tasks.json: cell id -> base task (the LIBERO-Plus variant's base training instruction).
Language: rt_gate/qpi39_lang_canonical.json (E-0017). Robot-init: the cell's own raw instruction, which must equal one of the canonical base instructions."""
import json
E = "experiments/E-0025"
can = json.load(open("rt_gate/qpi39_lang_canonical.json"))
prov = json.load(open(f"{E}/frozen_provenance.json"))["per_cell"]
cells = json.load(open(f"{E}/frozen_cells.json"))["cells"]
bases = sorted(set(can.values()))
out = {"description": "cell id -> base task id (index into bases). Language from qpi39_lang_canonical.json; Robot-init from the cell's own instruction without its ' view .. initstate N' suffix, matched to the same base list.", "bases": bases, "cell_base": {}}
for t in cells["Language"]:
    out["cell_base"][f"Language:{t}"] = bases.index(can[str(t)])
bad = []
for c in prov["Robot-init"]:
    b = c["instr"].split(" view ")[0]  # Robot-init instructions end in ' view <...> initstate N'
    if b in bases: out["cell_base"][f"Robot-init:{c['task']}"] = bases.index(b)
    else: bad.append((c["task"], c["instr"]))
print("bases", len(bases), "unmatched robot-init:", bad)
assert not bad
json.dump(out, open(f"{E}/base_tasks.json", "w"), indent=1)
from collections import Counter
print(Counter(k.split(":")[0] + str(v) for k, v in out["cell_base"].items()))
