"""Known-answer / sanity test for E-0025's reversal scorer.

The prereg specifies two numeric known-answer checks (no Pi or GPU needed):

  1. Duplicate a score file and verify ZERO reversals (and no placement change).
  2. Flip ONE planted result in a 30-cell file and verify EXACTLY ONE reversal
     and a one-placement change.

Audit round 0 required that these run on serialized 30-cell cell files through
the same loader used for real results (not in-memory dicts), with every loader
rejection path exercised through that loader.

Audit round 2 (filename-only identification) adds content-based provenance:

  * a cell whose embedded args.task does not match its filename is rejected
    (identification by recorded command, not by name);
  * verify_panel_provenance detects a changed instruction and a changed realized
    start against the frozen per-cell reference;
  * regenerating the per-cell command+start fingerprints from the reference
    panel reproduces frozen_provenance.json exactly;
  * the deployment-artifact check recomputes only the LOCAL (host) checkpoint and
    HEF hashes and reports the Pi hashes as asserted by the board manifest (the
    Pi is off-limits and not contacted); it does NOT claim the Pi side was
    independently verified, and records that the reference panel was generated
    with npu=0 on cuda (a simulation arm), not on the Hailo NPU.

Exit code 0 iff every assertion passes. A JSON summary is written to the path
given as argv[1] (default results/sanity/sanity_result.json).
"""
import hashlib
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reversal_scorer as rs

HERE = os.path.dirname(os.path.abspath(__file__))
EXP_DIR = os.path.dirname(HERE)
G339 = "/SSD/dl_imp_vla/rt/g339"
FROZEN = os.path.join(EXP_DIR, "frozen_cells.json")
PROV = os.path.join(EXP_DIR, "frozen_provenance.json")

# Synthetic fixtures use their own ids/seed so they never shadow real data.
FIX_SEED = 9000
FIX_IDS = list(range(1000, 1030))  # 30 synthetic cell identifiers


def write_cell(directory, family, task, ok=None, rate="auto", rows=None,
               seed=FIX_SEED, args_task="match", desc=None, start=None, args_extra=None):
    """Write one cell JSON (same schema as a real g339 cell).

    args_task controls the EMBEDDED args.task: "match" -> equals `task`,
    "omit" -> no args.task, or an int to force a mismatch. `start`, if given, is
    written as rows[0]['tr'][0] so provenance fingerprints can be tested.
    """
    code = rs.FAMILY_CODE[family]
    args = {}
    if args_task == "match":
        args["task"] = task
    elif args_task == "omit":
        pass
    else:
        args["task"] = args_task
    if args_extra:
        args.update(args_extra)
    d = {"args": args, "desc": desc if desc is not None else f"fixture t{task}", "pi_ms": 120.0}
    if rows is None:
        rows = [{"ok": ok}]
    if start is not None and rows and isinstance(rows[0], dict):
        rows[0]["tr"] = [list(start)]
    d["rows"] = rows
    if rate == "auto":
        rate = (1.0 if ok else 0.0)
    if rate is not None:
        d["rate"] = rate
    path = os.path.join(directory, f"pibcallSp_{code}_sc{seed}_t{task}.json")
    with open(path, "w") as fh:
        json.dump(d, fh, allow_nan=True)
    return path


def write_panel(directory, family, placed_ids, ids=FIX_IDS):
    """Write a full synthetic panel; cells in `placed_ids` succeed, rest fail."""
    os.makedirs(directory, exist_ok=True)
    placed = set(placed_ids)
    for t in ids:
        write_cell(directory, family, t, ok=(t in placed))


def expect_raises(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else "results/sanity/sanity_result.json"
    checks = []

    def record(name, ok, detail):
        checks.append({"name": name, "passed": bool(ok), "detail": detail})
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")

    root = os.path.join(EXP_DIR, "results", "sanity", "fixtures")
    if os.path.isdir(root):
        shutil.rmtree(root)
    os.makedirs(root, exist_ok=True)

    fam = "Language"
    placed = set(FIX_IDS[:22])  # 22 placed, 8 missed

    # --- Check 1: duplicate score FILES -> zero reversals, no placement change ---
    dir_a = os.path.join(root, "panel_a")
    dir_dup = os.path.join(root, "panel_dup")
    write_panel(dir_a, fam, placed)
    write_panel(dir_dup, fam, placed)
    panel_a = rs.load_panel_from_dir(dir_a, fam, FIX_IDS, seed=FIX_SEED)
    panel_dup = rs.load_panel_from_dir(dir_dup, fam, FIX_IDS, seed=FIX_SEED)
    rev_dup = rs.reversals(panel_a, panel_dup)
    dplac_dup = rs.placements(panel_dup) - rs.placements(panel_a)
    record("duplicate_zero_reversals",
           rev_dup == 0 and dplac_dup == 0 and len(panel_a) == 30,
           f"30-cell files loaded; reversals={rev_dup} (exp 0), "
           f"placement_change={dplac_dup} (exp 0)")

    # --- Check 2: flip ONE planted cell -> exactly one reversal, placement -1 ---
    dir_flip = os.path.join(root, "panel_flip")
    placed_flip = set(placed)
    flip_task = FIX_IDS[21]  # a placed cell -> flip to miss
    placed_flip.discard(flip_task)
    write_panel(dir_flip, fam, placed_flip)
    panel_flip = rs.load_panel_from_dir(dir_flip, fam, FIX_IDS, seed=FIX_SEED)
    rev_flip = rs.reversals(panel_a, panel_flip)
    dplac_flip = rs.placements(panel_flip) - rs.placements(panel_a)
    record("single_flip_one_reversal",
           rev_flip == 1 and dplac_flip == -1,
           f"reversals={rev_flip} (exp 1), placement_change={dplac_flip} (exp -1)")

    # --- Rejection cases, all exercised through load_panel_from_dir ---
    dir_missing = os.path.join(root, "panel_missing")
    write_panel(dir_missing, fam, placed, ids=FIX_IDS[:29])
    record("reject_missing_cell",
           expect_raises(lambda: rs.load_panel_from_dir(dir_missing, fam, FIX_IDS, seed=FIX_SEED)),
           "29-cell panel rejected")

    dir_empty = os.path.join(root, "panel_empty")
    os.makedirs(dir_empty, exist_ok=True)
    record("reject_empty_panel",
           expect_raises(lambda: rs.load_panel_from_dir(dir_empty, fam, FIX_IDS, seed=FIX_SEED)),
           "empty panel rejected")

    dir_sub = os.path.join(root, "panel_sub")
    write_panel(dir_sub, fam, placed, ids=FIX_IDS[:29] + [7777])
    record("reject_substituted_cell",
           expect_raises(lambda: rs.load_panel_from_dir(dir_sub, fam, FIX_IDS, seed=FIX_SEED)),
           "panel with an unexpected cell id (7777) rejected")

    # Duplicate parsed id: two files (t5 and t05) parse to the same task id.
    dir_duptask = os.path.join(root, "panel_duptask")
    write_panel(dir_duptask, fam, placed, ids=FIX_IDS[:29])
    write_cell(dir_duptask, fam, 5, ok=True)                 # t5.json, args.task=5
    code = rs.FAMILY_CODE[fam]
    with open(os.path.join(dir_duptask, f"pibcallSp_{code}_sc{FIX_SEED}_t05.json"), "w") as fh:
        json.dump({"args": {"task": 5}, "rows": [{"ok": True}], "rate": 1.0}, fh)
    record("reject_duplicate_cell_id",
           expect_raises(lambda: rs.load_panel_from_dir(dir_duptask, fam, FIX_IDS, seed=FIX_SEED)),
           "two files parsing to the same task id rejected")

    dir_tworow = os.path.join(root, "panel_tworow")
    write_panel(dir_tworow, fam, placed, ids=FIX_IDS[:29])
    write_cell(dir_tworow, fam, FIX_IDS[29], rows=[{"ok": True}, {"ok": False}], rate=None)
    record("reject_two_episode_cell",
           expect_raises(lambda: rs.load_panel_from_dir(dir_tworow, fam, FIX_IDS, seed=FIX_SEED)),
           "cell with two episode rows rejected")

    dir_strok = os.path.join(root, "panel_strok")
    write_panel(dir_strok, fam, placed, ids=FIX_IDS[:29])
    write_cell(dir_strok, fam, FIX_IDS[29], rows=[{"ok": "false"}], rate=None)
    record("reject_non_boolean_ok",
           expect_raises(lambda: rs.load_panel_from_dir(dir_strok, fam, FIX_IDS, seed=FIX_SEED)),
           "non-boolean 'ok' ('false' string) rejected, not coerced to success")

    dir_badrate = os.path.join(root, "panel_badrate")
    write_panel(dir_badrate, fam, placed, ids=FIX_IDS[:29])
    write_cell(dir_badrate, fam, FIX_IDS[29], rows=[{"ok": True}], rate=0.0)
    record("reject_rate_ok_mismatch",
           expect_raises(lambda: rs.load_panel_from_dir(dir_badrate, fam, FIX_IDS, seed=FIX_SEED)),
           "cell with rate=0.0 but ok=True rejected")

    # --- Audit round 2: a cell recorded under the wrong name is rejected ---
    # The file is named t<FIX_IDS[29]> but its embedded args.task is a different id.
    dir_namemix = os.path.join(root, "panel_namemix")
    write_panel(dir_namemix, fam, placed, ids=FIX_IDS[:29])
    write_cell(dir_namemix, fam, FIX_IDS[29], ok=True, args_task=424242)
    record("reject_embedded_task_mismatch",
           expect_raises(lambda: rs.load_panel_from_dir(dir_namemix, fam, FIX_IDS, seed=FIX_SEED)),
           "cell whose embedded args.task disagrees with its filename rejected "
           "(identification by recorded command, not by name)")

    # --- Audit round 2: provenance verifier detects a changed command / start ---
    # Build a 2-cell reference, then a repeat with one changed instruction and
    # one changed realized start, and confirm both are flagged.
    dir_ref = os.path.join(root, "prov_ref")
    os.makedirs(dir_ref, exist_ok=True)
    s0 = [0.0, 1.0, 2.0, 3.0]
    s1 = [0.0, 9.0, 8.0, 7.0]
    write_cell(dir_ref, fam, 1000, ok=True, desc="put the red block on the plate", start=s0)
    write_cell(dir_ref, fam, 1001, ok=False, desc="put the blue cup in the drawer", start=s1)
    ref_recs = rs.load_panel_records(dir_ref, fam, [1000, 1001], seed=FIX_SEED)
    frozen_fps = [rs.cell_fingerprint(ref_recs[t]) for t in sorted(ref_recs)]

    dir_rep = os.path.join(root, "prov_repeat")
    os.makedirs(dir_rep, exist_ok=True)
    write_cell(dir_rep, fam, 1000, ok=True, desc="put the GREEN block on the plate", start=s0)  # changed instr
    write_cell(dir_rep, fam, 1001, ok=False, desc="put the blue cup in the drawer",
               start=[0.0, 9.0, 8.0, 6.5])                                                     # changed start
    rep_recs = rs.load_panel_records(dir_rep, fam, [1000, 1001], seed=FIX_SEED)
    issues = rs.verify_panel_provenance(rep_recs, frozen_fps)
    changed_instr = any("instruction differs" in i and "t1000" in i for i in issues)
    changed_start = any("realized start differs" in i and "t1001" in i for i in issues)
    # And an identical repeat yields no issues.
    clean = rs.verify_panel_provenance(ref_recs, frozen_fps)
    record("provenance_detects_changed_command_and_start",
           changed_instr and changed_start and len(clean) == 0,
           f"tampered repeat flagged {len(issues)} issue(s) (instr+start); "
           f"identical repeat flagged {len(clean)} (exp 0)")

    # --- Seed-aware provenance (fix round 2): only the evaluation seed may differ ---
    def seed_case(name, subdir, cells, expect_issue_substr):
        dd = os.path.join(root, subdir)
        os.makedirs(dd, exist_ok=True)
        for t, (okv, desc, st, extra) in cells.items():
            write_cell(dd, fam, t, ok=okv, desc=desc, start=st, args_extra=extra)
        recs = rs.load_panel_records(dd, fam, list(cells), seed=FIX_SEED)
        return rs.verify_panel_provenance(recs, frozen_fps, seed_aware=True)
    base = {"policy": "pi", "nfe": 4, "eps": 1}
    # reference knobs: seed 5000 (no reset_seed recorded, as in g339)
    for t, st, dsc, ok_ in ((1000, s0, "put the red block on the plate", True), (1001, s1, "put the blue cup in the drawer", False)):
        write_cell(dir_ref, fam, t, ok=ok_, desc=dsc, start=st, args_extra=dict(base, seed=5000))
    ref_recs = rs.load_panel_records(dir_ref, fam, [1000, 1001], seed=FIX_SEED)
    frozen_fps = [rs.cell_fingerprint(ref_recs[t]) for t in sorted(ref_recs)]
    D0, D1 = "put the red block on the plate", "put the blue cup in the drawer"
    acc = seed_case("seed_only", "prov_seedonly",
                    {1000: (True, D0, s0, dict(base, seed=5101, reset_seed=5000)),
                     1001: (False, D1, s1, dict(base, seed=5101, reset_seed=5000))}, None)
    record("seed_aware_accepts_seed_only_difference", acc == [], f"issues={acc} (exp [])")
    bad_start = seed_case("start", "prov_badstart",
                          {1000: (True, D0, s0, dict(base, seed=5101, reset_seed=5000)),
                           1001: (False, D1, [0.0, 9.0, 8.0, 6.5], dict(base, seed=5101, reset_seed=5000))}, None)
    record("seed_aware_rejects_different_start",
           any("t1001" in i and "realized start differs" in i for i in bad_start) and len(bad_start) == 1, f"issues={bad_start}")
    bad_knob = seed_case("knob", "prov_badknob",
                         {1000: (True, D0, s0, dict(base, seed=5101, reset_seed=5000, nfe=8)),
                          1001: (False, D1, s1, dict(base, seed=5101, reset_seed=5000))}, None)
    record("seed_aware_rejects_other_knob_difference",
           any("t1000" in i and "knobs other than the evaluation seed" in i for i in bad_knob) and len(bad_knob) == 1, f"issues={bad_knob}")
    bad_reset = seed_case("reset", "prov_badreset",
                          {1000: (True, D0, s0, dict(base, seed=5101)),
                           1001: (False, D1, s1, dict(base, seed=5101, reset_seed=5101))}, None)
    record("seed_aware_rejects_moved_reset_seed",
           sum("env.reset seed" in i for i in bad_reset) == 2, f"issues={bad_reset}")
    no_start = seed_case("nostart", "prov_nostart",
                         {1000: (True, D0, None, dict(base, seed=5101, reset_seed=5000)),
                          1001: (False, D1, s1, dict(base, seed=5101, reset_seed=5000))}, None)
    record("seed_aware_rejects_missing_start", any("t1000" in i and "start missing" in i for i in no_start), f"issues={no_start}")
    strict = rs.verify_panel_provenance(rs.load_panel_records(os.path.join(root, "prov_seedonly"), fam, [1000, 1001], seed=FIX_SEED), frozen_fps)
    record("strict_mode_still_flags_seed_difference", len(strict) == 2, f"issues={len(strict)} (exp 2)")

    # --- Launch-check issue 4: the start fingerprint is pre-action simulator state only ---
    full = [0.0, -0.0635, 0.202, 0.8984, -0.2112, -0.0111, 1.1742, -1.0, 0.0, 0.0, 0.0387, -0.0387, 0.0, 0.0, 0.0]  # 15-col board row
    dpa = os.path.join(root, "prov_preaction_ref"); os.makedirs(dpa, exist_ok=True)
    write_cell(dpa, fam, 1000, ok=True, desc=D0, start=full, args_extra=dict(base, seed=5000))
    fp15 = [rs.cell_fingerprint(rs.load_panel_records(dpa, fam, [1000], seed=FIX_SEED)[1000])]
    def pa_case(subdir, st):
        dd_ = os.path.join(root, subdir); os.makedirs(dd_, exist_ok=True)
        write_cell(dd_, fam, 1000, ok=False, desc=D0, start=st, args_extra=dict(base, seed=5101, reset_seed=5000))
        return rs.verify_panel_provenance(rs.load_panel_records(dd_, fam, [1000], seed=FIX_SEED), fp15, seed_aware=True)
    only_action = pa_case("prov_newaction", full[:12] + [0.37, -0.21, 0.05])
    record("start_fingerprint_ignores_executed_action", only_action == [] and len(full) == rs.START_ROW_LEN,
           f"same scene start, different executed xyz action (cols 12-14): issues={only_action} (exp [])")
    new_state = pa_case("prov_newstate", full[:4] + [full[4] + 0.01] + full[5:])
    record("start_fingerprint_flags_changed_initial_state", len(new_state) == 1 and "realized start differs" in new_state[0],
           f"hand x +0.01 at the same action: issues={new_state} (exp 1 start mismatch)")
    new_obj = pa_case("prov_newobj", full[:1] + [full[1] + 0.01] + full[2:])
    record("start_fingerprint_flags_changed_object_position", len(new_obj) == 1, f"object x +0.01: issues={len(new_obj)} (exp 1)")

    # --- finalize statistics (launch-check issues 1-3), known answers ---
    P_ = {}; base_of = {}
    for si, s_ in enumerate((1, 2, 3)):
        P_[(s_, "Language")] = {t: 1 for t in range(10)}                       # Language places all 10 cells (one per base task)
        P_[(s_, "Robot-init")] = {t: (0 if t < 4 else 1) for t in range(10)}   # Robot-init misses base tasks 0-3
    base_of = {(f_, t): t for f_ in ("Language", "Robot-init") for t in range(10)}
    # block gaps: Language 10 each; Robot-init places 6 of 10 -> gap 4 in every block (sd 0)
    ci = rs.clustered_gap_interval(P_, (1, 2, 3))
    record("interval_known_answer", ci["mean_gap"] == 4.0 and ci["lo"] == 4.0 and ci["hi"] == 4.0 and ci["df"] == 2, f"identical block gaps 4,4,4: mean {ci['mean_gap']}, [{ci['lo']}, {ci['hi']}] df {ci['df']} (exp 4, [4, 4], df 2)")
    # (a) all 60 cells succeed in every block on the actual panel map -> [0, 0]
    cells_ = json.load(open(os.path.join(os.path.dirname(FROZEN), "frozen_cells.json")))["cells"] if os.path.isfile(FROZEN) else None
    if cells_ is not None:
        allok = {(s_, f_): {t: 1 for t in cells_[f_]} for s_ in (1, 2, 3) for f_ in ("Language", "Robot-init")}
        c0 = rs.clustered_gap_interval(allok, (1, 2, 3))
        record("interval_all_success_actual_panels_zero", len(cells_["Language"]) == 30 == len(cells_["Robot-init"]) and c0["mean_gap"] == 0 and c0["lo"] == 0 == c0["hi"], f"all 60 cells succeed in 3 blocks: mean {c0['mean_gap']}, [{c0['lo']}, {c0['hi']}] (exp 0, [0, 0])")
    # (b) block gaps 1, 3, 5 -> mean 3, sd 2, half-width 4.302652729911275*2/sqrt(3)
    PV = {}
    for s_, g_ in zip((1, 2, 3), (1, 3, 5)):
        PV[(s_, "Language")] = {t: (1 if t < g_ else 0) for t in range(10)}
        PV[(s_, "Robot-init")] = {t: 0 for t in range(10)}
    cv = rs.clustered_gap_interval(PV, (1, 2, 3))
    h_ = 4.302652729911275 * 2 / 3 ** 0.5
    record("interval_varying_blocks_t_interval", cv["mean_gap"] == 3 and abs(cv["lo"] - (3 - h_)) < 1e-9 and abs(cv["hi"] - (3 + h_)) < 1e-9, f"gaps 1,3,5: mean {cv['mean_gap']}, [{cv['lo']:.4f}, {cv['hi']:.4f}] (exp 3, [{3-h_:.4f}, {3+h_:.4f}], df 2)")
    pa_, pb_ = {t: (1 if t < 20 else 0) for t in range(30)}, {t: (1 if t < 10 else 0) for t in range(30)}
    rr = rs.reversal_row(pa_, pb_)
    record("reversal_rate_count_denominator", rr == {"count": 10, "denominator": 30, "rate": 10 / 30}, f"{rr} (exp 10 of 30, rate 0.3333)")
    ds = rs.delay_summary({1: {"dd": [1.0, 2.0, 3.0, 4.0]}, 2: {"dd": [2.0]}, 3: {"dd": None}})
    record("delay_summary_known_answer", ds["n_decisions"] == 5 and ds["median_steps"] == 2.0 and abs(ds["p95_steps"] - 3.8) < 1e-9 and ds["n_cells_with_delay"] == 2,
           f"{ds} (exp n=5, median 2.0, p95 3.8, 2 of 3 cells with delay)")

    # --- Provenance: frozen cell ids + LOCAL deployment hashes (Pi asserted) ---
    prov_detail = "frozen_cells.json / g339 absent; provenance check skipped"
    prov_ok = os.path.isfile(FROZEN) and os.path.isdir(G339)
    if prov_ok:
        frozen = json.load(open(FROZEN))
        checked = []
        lang_ids = frozen["cells"]["Language"]
        robot_ids = frozen["cells"]["Robot-init"]
        # load_panel_records cross-checks each cell's embedded args.task == name.
        lang = rs.load_panel_records(G339, "Language", lang_ids)
        robot = rs.load_panel_records(G339, "Robot-init", robot_ids)
        cells_ok = (set(lang) == set(lang_ids) and set(robot) == set(robot_ids)
                    and len(lang_ids) == 30 and len(robot_ids) == 30)
        checked.append(f"cells match frozen list, embedded task ids confirmed: {cells_ok}")
        # Deployment-fingerprint provenance: recompute the LOCAL files only.
        hashes_ok = True
        for name, where in frozen["deployment"].items():
            local = where.get("local")
            if local and os.path.isfile(local["path"]):
                h = hashlib.sha256()
                with open(local["path"], "rb") as fh:
                    for chunk in iter(lambda: fh.read(1 << 20), b""):
                        h.update(chunk)
                ok = (h.hexdigest() == local["sha256"])
                hashes_ok = hashes_ok and ok
                pi_asserted = bool(where.get("pi", {}).get("sha256"))
                checked.append(f"{name}: LOCAL sha256 {'match' if ok else 'MISMATCH'}; "
                               f"Pi hash {'asserted by manifest (not recomputed)' if pi_asserted else 'absent'}")
            else:
                hashes_ok = False
                checked.append(f"{name}: local file missing ({local and local['path']})")
        lp, rp = rs.placements(lang), rs.placements(robot)
        prov_ok = cells_ok and hashes_ok
        prov_detail = ("; ".join(checked) +
                       f"; Language {lp}/30, Robot-init {rp}/30, gap={rs.gap(lang, robot)}")
    record("provenance_cells_and_local_hashes_verified", prov_ok, prov_detail)

    # --- Audit round 2: frozen_provenance.json reproduces from the reference ---
    regen_ok = os.path.isfile(PROV) and os.path.isdir(G339)
    regen_detail = "frozen_provenance.json / g339 absent; regeneration check skipped"
    if regen_ok:
        prov = json.load(open(PROV))
        frozen = json.load(open(FROZEN))
        mism = []
        for famn in ("Language", "Robot-init"):
            recs = rs.load_panel_records(G339, famn, frozen["cells"][famn])
            regen = [rs.cell_fingerprint(recs[t]) for t in sorted(recs)]
            if regen != prov["per_cell"][famn]:
                mism.append(famn)
        regen_ok = (not mism)
        regen_detail = ("per-cell instruction+start fingerprints reproduce frozen_provenance.json"
                        if regen_ok else f"fingerprints do NOT match for: {mism}")
    record("provenance_reference_reproducible", regen_ok, regen_detail)

    # --- g339 loader reproduces the known original counts (loader check only) ---
    loader_ok = os.path.isfile(FROZEN) and os.path.isdir(G339)
    detail = "g339 panel or frozen list absent; loader check skipped"
    if loader_ok:
        frozen = json.load(open(FROZEN))
        lang = rs.load_panel_from_dir(G339, "Language", frozen["cells"]["Language"])
        robot = rs.load_panel_from_dir(G339, "Robot-init", frozen["cells"]["Robot-init"])
        lp, rp = rs.placements(lang), rs.placements(robot)
        loader_ok = (lp == 22 and rp == 20 and rs.gap(lang, robot) == 2)
        detail = (f"g339 (Q-Pi39 SIM arm) Language {lp}/30 (exp 22), Robot-init {rp}/30 (exp 20), "
                  f"gap={rs.gap(lang, robot)} (exp +2) -- simulation, not a board measurement")
    record("g339_loader_reproduces_original_counts", loader_ok, detail)

    all_ok = all(c["passed"] for c in checks)
    summary = {"all_passed": all_ok, "n_checks": len(checks), "checks": checks}
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w") as fh:
        json.dump(summary, fh, indent=2)
    print(f"\nSANITY {'PASSED' if all_ok else 'FAILED'} ({sum(c['passed'] for c in checks)}/{len(checks)}) -> {out_path}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
