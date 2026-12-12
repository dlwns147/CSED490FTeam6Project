"""Score the pulled g380 rows with reversal_scorer.py -> results/metrics.json, results/per_unit.jsonl, results/finalize.done.
Fails (nonzero, no finalize.done) unless every seed block has exactly the 30 frozen cells per family."""
import json, os, sys, itertools
sys.path.insert(0, os.path.dirname(__file__))
import reversal_scorer as rs
E = os.environ.get("E25_DIR", "experiments/E-0025")  # env override only for the planted-file smoke
cells = json.load(open(f"{E}/frozen_cells.json"))["cells"]
seeds = json.load(open(f"{E}/frozen_seeds.json"))["fresh_evaluation_seeds"]
d = f"{E}/results/g380"
P = {}
for s in seeds:
    for fam in rs.FAMILY_CODE:
        P[(s, fam)] = rs.load_panel_from_dir(d, fam, cells[fam], seed=s)
# seed-aware provenance: every fresh cell must keep the original start, instruction and every command knob except the evaluation seed
prov = json.load(open(f"{E}/frozen_provenance.json"))["per_cell"]
issues = []
for (s, fam), _ in list(P.items()):
    recs = rs.load_panel_records(d, fam, cells[fam], seed=s)
    issues += [f"seed {s} {fam}: {i}" for i in rs.verify_panel_provenance(recs, prov[fam], seed_aware=True)]
if issues:
    open(f"{E}/results/provenance_issues.txt", "w").write("\n".join(issues) + "\n")
    sys.exit("provenance issues (no finalize.done): %d, first: %s" % (len(issues), issues[0]))
gaps = {s: rs.gap(P[(s, "Language")], P[(s, "Robot-init")]) for s in seeds}
rev = {fam: {f"{a}-{b}": rs.reversals(P[(a, fam)], P[(b, fam)]) for a, b in itertools.combinations(seeds, 2)} for fam in rs.FAMILY_CODE}
pl = {f"{s}:{fam}": rs.placements(P[(s, fam)]) for (s, fam) in P}
m = {"minimum_language_minus_robot_init_placements": {"fresh_board_repeats": [min(gaps.values())]},
     "maximum_language_minus_robot_init_placements": {"fresh_board_repeats": [max(gaps.values())]},
     "gap_by_seed": gaps, "placements": pl, "within_cell_reversals_by_family_pair": rev, "n_episodes": 180}
json.dump(m, open(f"{E}/results/metrics.json", "w"), indent=1)
with open(f"{E}/results/per_unit.jsonl", "w") as f:
    for s in seeds:
        f.write(json.dumps({"metric": "language_minus_robot_init_placements", "group": "fresh_board_repeats", "unit": f"seed{s}", "value": gaps[s], "by": {"seed": s}}) + "\n")
        for fam in rs.FAMILY_CODE:
            for t, v in sorted(P[(s, fam)].items()):
                f.write(json.dumps({"metric": "placement", "group": "fresh_board_repeats", "unit": f"{fam}_t{t}_s{s}", "value": v["placement"] if isinstance(v, dict) else v, "by": {"family": fam, "seed": s}}) + "\n")
open(f"{E}/results/finalize.done", "w").write("E-0025-board-g380\n")
print(json.dumps({"gaps": gaps, "placements": pl, "reversals": rev}))
