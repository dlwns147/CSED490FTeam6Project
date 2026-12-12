"""Plant g380-format cell files (6 complete panels) from frozen_provenance.json into <tmp>/results/g380, for the finalize smoke.
usage: plant_g380.py <tmp_dir> [break_start|drop_cell|break_reset]"""
import json, os, sys, random
E = "experiments/E-0025"; tmp = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else ""
os.makedirs(f"{tmp}/results/g380", exist_ok=True)
for f in ("frozen_cells.json", "frozen_seeds.json", "frozen_provenance.json"):
    open(f"{tmp}/{f}", "w").write(open(f"{E}/{f}").read())
cells = json.load(open(f"{E}/frozen_cells.json")); code = cells["family_code"]
prov = json.load(open(f"{E}/frozen_provenance.json"))["per_cell"]
seeds = json.load(open(f"{E}/frozen_seeds.json"))["fresh_evaluation_seeds"]
n = 0
for s in seeds:
    for fam in ("Language", "Robot-init"):
        for i, fp in enumerate(prov[fam]):
            ok = random.Random(f"{s}{fam}{i}").random() < (0.7 if fam == "Language" else 0.6)
            start = list(fp["start"])
            if mode == "break_start" and (s, fam, i) == (seeds[1], "Robot-init", 3): start[1] += 0.01
            if mode == "drop_cell" and (s, fam, i) == (seeds[2], "Language", 5): continue
            kn = dict(fp["knobs"], seed=s, reset_seed=(5101 if mode == "break_reset" and (s, i) == (seeds[0], 0) else 5000), task=fp["task"])
            d = {"args": kn, "desc": fp["instr"], "pi_ms": 120.0, "rows": [{"ok": ok, "tr": [start]}], "rate": 1.0 if ok else 0.0}
            json.dump(d, open(f"{tmp}/results/g380/pibcallSp_{code[fam]}_sc{s}_t{fp['task']}.json", "w")); n += 1
print("planted", n, "files")
