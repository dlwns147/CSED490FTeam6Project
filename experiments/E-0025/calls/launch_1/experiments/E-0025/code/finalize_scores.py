"""Score the pulled g380 rows with reversal_scorer.py -> results/metrics.json, results/per_unit.jsonl, results/finalize.done.
Fails (nonzero, no finalize.done) unless every seed block has exactly the 30 frozen cells per family."""
import json, os, sys, itertools
sys.path.insert(0, os.path.dirname(__file__))
import reversal_scorer as rs
E = os.environ.get("E25_DIR", "experiments/E-0025")  # env override only for the planted-file smoke
cells = json.load(open(f"{E}/frozen_cells.json"))["cells"]
seeds = json.load(open(f"{E}/frozen_seeds.json"))["fresh_evaluation_seeds"]
d = f"{E}/results/g380"
P = {}; R = {}
for s in seeds:
    for fam in rs.FAMILY_CODE:
        R[(s, fam)] = rs.load_panel_records(d, fam, cells[fam], seed=s)
        P[(s, fam)] = {t: r["placement"] for t, r in R[(s, fam)].items()}
# seed-aware provenance: every fresh cell must keep the original start, instruction and every command knob except the evaluation seed
prov = json.load(open(f"{E}/frozen_provenance.json"))["per_cell"]
issues = []
for (s, fam), _ in list(P.items()):
    recs = R[(s, fam)]
    issues += [f"seed {s} {fam}: {i}" for i in rs.verify_panel_provenance(recs, prov[fam], seed_aware=True)]
if issues:
    open(f"{E}/results/provenance_issues.txt", "w").write("\n".join(issues) + "\n")
    sys.exit("provenance issues (no finalize.done): %d, first: %s" % (len(issues), issues[0]))
gaps = {s: rs.gap(P[(s, "Language")], P[(s, "Robot-init")]) for s in seeds}
pairs = list(itertools.combinations(seeds, 2))
rev = {fam: {f"{a}-{b}": rs.reversals(P[(a, fam)], P[(b, fam)]) for a, b in pairs} for fam in rs.FAMILY_CODE}  # counts (kept)
rev_rate = {fam: {f"{a}-{b}": rs.reversal_row(P[(a, fam)], P[(b, fam)]) for a, b in pairs} for fam in rs.FAMILY_CODE}  # count, denominator, rate
pl = {f"{s}:{fam}": rs.placements(P[(s, fam)]) for (s, fam) in P}
# (1) 95% interval for the mean fixed-panel gap, cluster bootstrap over base tasks (20k draws, seed 20261201)
bt = json.load(open(f"{E}/base_tasks.json"))["cell_base"]
base_of = {(fam, t): bt[f"{fam}:{t}"] for fam in rs.FAMILY_CODE for t in cells[fam]}
ci = rs.clustered_gap_interval(P, seeds, base_of, draws=20000, rng_seed=20261201)
# (3) measured delay (steps of 50 ms, rows[0].dd from --dauto) by family within each seed block
delay = {f"{s}:{fam}": rs.delay_summary(R[(s, fam)]) for (s, fam) in R}
m = {"minimum_language_minus_robot_init_placements": {"fresh_board_repeats": [min(gaps.values())]},
     "maximum_language_minus_robot_init_placements": {"fresh_board_repeats": [max(gaps.values())]},
     "gap_by_seed": gaps, "mean_gap": ci["mean_gap"], "mean_gap_ci95": [ci["lo"], ci["hi"]], "mean_gap_ci_detail": ci,
     "placements": pl, "within_cell_reversals_by_family_pair": rev,
     "within_cell_reversal_rate_by_family_pair": rev_rate,
     "measured_delay_steps_by_seed_family": delay, "delay_unit": "control steps (50 ms), pooled over decisions: rows[0].dd as recorded by the board runner",
     "n_episodes": 180}
json.dump(m, open(f"{E}/results/metrics.json", "w"), indent=1)
with open(f"{E}/results/per_unit.jsonl", "w") as f:
    for s in seeds:
        f.write(json.dumps({"metric": "language_minus_robot_init_placements", "group": "fresh_board_repeats", "unit": f"seed{s}", "value": gaps[s], "by": {"seed": s}}) + "\n")
        for fam in rs.FAMILY_CODE:
            for t, v in sorted(P[(s, fam)].items()):
                f.write(json.dumps({"metric": "placement", "group": "fresh_board_repeats", "unit": f"{fam}_t{t}_s{s}", "value": v["placement"] if isinstance(v, dict) else v, "by": {"family": fam, "seed": s}}) + "\n")
                dm, dp = rs.cell_delay(R[(s, fam)][t])
                for name, val in (("delay_median_steps", dm), ("delay_p95_steps", dp)):
                    f.write(json.dumps({"metric": name, "group": "fresh_board_repeats", "unit": f"{fam}_t{t}_s{s}", "value": val, "by": {"family": fam, "seed": s}}) + "\n")
    for fam in rs.FAMILY_CODE:
        for k, r in rev_rate[fam].items():
            f.write(json.dumps({"metric": "within_cell_reversal_rate", "group": "fresh_board_repeats", "unit": f"{fam}_{k}", "value": r["rate"], "count": r["count"], "denominator": r["denominator"], "by": {"family": fam, "seed_pair": k}}) + "\n")
open(f"{E}/results/finalize.done", "w").write("E-0025-board-g380\n")
print(json.dumps({"gaps": gaps, "mean_gap": ci["mean_gap"], "ci95": [ci["lo"], ci["hi"]], "placements": pl, "reversals": rev, "reversal_rate": rev_rate, "delay": delay}))
