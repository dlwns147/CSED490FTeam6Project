"""Build rt/g380.jobs: 180 lines = 3 fresh seeds x (30 Language + 30 Robot-init) cells.
Template = the original g339.jobs line of each frozen cell (same flags, same --dev), with --seed and --out replaced.
Within a seed the 60 lines are shuffled by random.Random(seed) (families interleaved); seeds run in frozen order.
usage: make_jobs.py g339.jobs frozen_cells.json frozen_seeds.json out.jobs"""
import json, random, re, sys
g, fc, fs, out = sys.argv[1:5]
cells = json.load(open(fc)); seeds = json.load(open(fs))["fresh_evaluation_seeds"]
code = cells["family_code"]
tmpl = {}
for ln in open(g):
    ln = ln.strip()
    m = re.search(r"--out \S*/pibcallSp_(\w{5})_sc5000_t(\d+)\.json$", ln)
    if m: tmpl[(m.group(1), int(m.group(2)))] = ln
lines = []
for s in seeds:
    blk = []
    for fam in ("Language", "Robot-init"):
        for t in cells["cells"][fam]:
            ln = tmpl[(code[fam], t)]          # KeyError = frozen cell missing from g339.jobs
            assert ln.count("--seed 5000") == 1
            ln = ln.replace("--seed 5000", f"--reset-seed 5000 --seed {s}")  # scene reset stays that of the original cell; --seed drives the client streams only
            ln = re.sub(r"/g339/pibcallSp_(\w{5})_sc5000_", rf"/g380/pibcallSp_\1_sc{s}_", ln)
            blk.append(ln)
    random.Random(s).shuffle(blk)
    lines += blk
assert len(lines) == 180 and len(set(re.findall(r"--out (\S+)", "\n".join(lines)))) == 180
open(out, "w").write("\n".join(lines) + "\n")
