"""Known-answer / sanity test for E-0025's reversal scorer.

The prereg specifies exactly two checks (no Pi or GPU needed):

  1. Duplicate a score file and verify ZERO reversals (and no placement change).
  2. Flip ONE planted result in a 30-cell file and verify EXACTLY ONE reversal
     and a one-placement change.

We build a synthetic 30-cell panel as the fixture (so the test is self-contained
and does not depend on any board run), then exercise the scorer on it. The test
also re-reads the frozen g339 board panels (Language, Robot-init) in cell-JSON
form to confirm the loader reproduces the known original counts (22/30 and
20/30); this is a loader check only, not new evidence.

Exit code 0 iff every assertion passes. A JSON summary is written to the path
given as argv[1] (default results/sanity/sanity_result.json).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reversal_scorer as rs

G339 = "/SSD/dl_imp_vla/rt/g339"


def build_fixture():
    """A planted 30-cell panel: 22 placed, 8 missed (deterministic, no RNG)."""
    panel = {}
    for i in range(30):
        task = 1000 + i
        panel[task] = 1 if i < 22 else 0
    return panel


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "results/sanity/sanity_result.json"
    checks = []

    def record(name, ok, detail):
        checks.append({"name": name, "passed": bool(ok), "detail": detail})
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")

    fixture = build_fixture()
    base_placements = rs.placements(fixture)

    # Check 1: duplicate -> zero reversals, zero placement change.
    dup = dict(fixture)
    rev_dup = rs.reversals(fixture, dup)
    dplac_dup = rs.placements(dup) - base_placements
    record(
        "duplicate_zero_reversals",
        rev_dup == 0 and dplac_dup == 0,
        f"reversals={rev_dup} (expected 0), placement_change={dplac_dup} (expected 0)",
    )

    # Check 2: flip one planted result -> exactly one reversal, |placement change|==1.
    flipped = dict(fixture)
    flip_task = 1021  # a placed cell (i=21) -> flip to miss
    flipped[flip_task] = 1 - flipped[flip_task]
    rev_flip = rs.reversals(fixture, flipped)
    dplac_flip = rs.placements(flipped) - base_placements
    record(
        "single_flip_one_reversal",
        rev_flip == 1 and abs(dplac_flip) == 1,
        f"reversals={rev_flip} (expected 1), placement_change={dplac_flip} (expected +/-1)",
    )

    # Check 3: cross-panel-size mismatch must raise (cannot score different cell sets).
    raised = False
    try:
        rs.reversals(fixture, {t: v for t, v in list(fixture.items())[:29]})
    except ValueError:
        raised = True
    record(
        "mismatched_cellset_raises",
        raised,
        "reversals() raised ValueError on different cell sets" if raised
        else "no error raised (BUG)",
    )

    # Check 4 (loader check, not new evidence): the frozen g339 board panels
    # reproduce the known original counts via load_panel_from_dir.
    loader_ok = os.path.isdir(G339)
    detail = "g339 panel dir absent; loader check skipped"
    if loader_ok:
        lang = rs.load_panel_from_dir(G339, "Language")
        robot = rs.load_panel_from_dir(G339, "Robot-init")
        lp, rp = rs.placements(lang), rs.placements(robot)
        loader_ok = (len(lang) == 30 and len(robot) == 30 and lp == 22 and rp == 20)
        detail = (f"g339 Language {lp}/{len(lang)} (expected 22/30), "
                  f"Robot-init {rp}/{len(robot)} (expected 20/30), "
                  f"gap={rs.gap(lang, robot)} (expected +2)")
    record("g339_loader_reproduces_original_counts", loader_ok, detail)

    all_ok = all(c["passed"] for c in checks)
    summary = {"all_passed": all_ok, "checks": checks}
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as fh:
        json.dump(summary, fh, indent=2)
    print(f"\nSANITY {'PASSED' if all_ok else 'FAILED'} -> {out_path}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
