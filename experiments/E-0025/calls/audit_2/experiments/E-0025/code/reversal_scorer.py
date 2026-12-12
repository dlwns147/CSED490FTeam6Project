"""Reversal scorer for E-0025 (Repeat Robot-init and Language on the Pi).

A "panel" is one evaluation of one family: 30 cells, one episode per cell, each
cell either places the object (ok=True -> placement 1) or not (placement 0). The
per-cell outcome is stored as a JSON file whose rows[0]['ok'] field is the
success boolean (and 'rate' is the per-cell success rate, identical to ok when
there is a single episode). The file also carries, under 'args', the command
that produced the episode (the LIBERO task id, instruction knobs, checkpoint,
seed) and, under rows[0]['tr'], the realized trajectory whose first row is the
initial recorded state (the "realized start"). This module turns such files into
per-task placement maps and computes the two quantities the prereg needs:

  * placements(panel)                -> how many of the 30 cells were placed.
  * gap(lang, robot)                 -> Language placements minus Robot-init
                                        placements (the family-ranking statistic).
  * reversals(panel_a, panel_b)      -> number of cells whose outcome flips
                                        between two repeats of the SAME cell set.

The scorer is deliberately independent of how the panels were produced (board
run, reused repeat record, simulation arm, or a planted sanity fixture): it
reads the cell-JSON files through load_panel_from_dir and only ever operates on
{task_id: 0/1} placement maps.

Hardening, audit round 0. A wrong placement count silently flips the sign of the
Language-minus-Robot-init gap, so every loader rejects rather than guesses:
  * load_cell_record accepts exactly one episode row whose 'ok' is a real bool,
    and (if 'rate' is present) requires it to be finite and to agree with 'ok'.
  * load_panel_from_dir requires EXACTLY the frozen set of cell identifiers for
    the family (expected_ids): missing, extra, duplicate, or substituted cells
    all raise before any metric is computed.
  * reversals / within_cell_reversal_rate refuse mismatched or empty panels.

Hardening, audit round 2 (filename-only identification). The auditor noted that
identifying an episode by its filename alone lets a file recorded under an
expected name pass even if the robot received a different command or start. Two
guards close this:
  * load_cell_record now cross-checks the task id EMBEDDED in the file
    (args.task) against the filename-parsed id and raises on any mismatch, so a
    cell is identified by its recorded command, not by its name.
  * verify_panel_provenance compares each cell's recorded instruction text and
    realized start against a frozen per-cell reference (frozen_provenance.json),
    so a fresh repeat whose command or start differs from the original is
    flagged instead of being scored as the same cell. This is the machinery the
    prereg's "verify each realized start and record any deviation" step needs.
"""
import hashlib
import json
import glob
import os

# Family name -> the 5-letter code used in the cell filenames
# (pibcallSp_<CODE>_sc<seed>_t<task>.json).
FAMILY_CODE = {
    "Language": "Langu",
    "Robot-init": "Robot",
}

# Fields of args that define the per-cell command / manipulation. A fresh repeat
# must reuse the same values; these are frozen per family in frozen_provenance.json.
COMMAND_KNOBS = (
    "policy", "suite", "mode", "nfe", "eps", "seed",
    "instr_alt", "desc_from_bddl", "desc_base", "xinst",
    "swappos", "init0", "initpos", "noise_seed", "reset_seed",
)


def _task_id_from_path(path):
    base = os.path.basename(path)
    try:
        return int(base.split("_t")[1].split(".json")[0])
    except (IndexError, ValueError):
        raise ValueError(f"{base}: cannot parse a task id from the filename")


def _validate_ok(path, d):
    """Return the placement 0/1 after validating the single episode row."""
    rows = d.get("rows")
    if not isinstance(rows, list) or len(rows) != 1:
        n = (len(rows) if isinstance(rows, list) else rows)
        raise ValueError(f"{path}: expected exactly 1 episode row, found {n!r}")
    row = rows[0]
    if "ok" not in row:
        raise ValueError(f"{path}: row has no 'ok' field")
    ok = row["ok"]
    if not isinstance(ok, bool):
        # bool() would make the string 'false' (or any non-empty string) a
        # success; reject non-boolean outcomes instead of coercing them.
        raise ValueError(f"{path}: 'ok' must be a JSON boolean, got {ok!r}")
    rate = d.get("rate")
    if rate is not None:
        try:
            rate = float(rate)
        except (TypeError, ValueError):
            raise ValueError(f"{path}: 'rate' is not a number: {d.get('rate')!r}")
        if rate != rate or rate in (float("inf"), float("-inf")):
            raise ValueError(f"{path}: 'rate' is not finite: {rate!r}")
        if abs(rate - (1.0 if ok else 0.0)) > 1e-9:
            raise ValueError(f"{path}: rate {rate} disagrees with ok {ok}")
    return 1 if ok else 0


def load_cell_record(path, check_task=True):
    """Return {task, placement, desc, start, knobs} for one cell JSON file.

    Validates the single episode outcome, then (if check_task) requires the task
    id embedded in the file (args.task) to equal the id parsed from the filename,
    so a cell is identified by its recorded command and not by its name alone.

    `desc` is the raw instruction text given to the policy; `start` is the first
    recorded trajectory row (the realized start), or None if no trajectory was
    stored (e.g. a minimal sanity fixture); `knobs` is the subset of args that
    define the manipulation (COMMAND_KNOBS).
    """
    with open(path) as fh:
        d = json.load(fh)
    placement = _validate_ok(path, d)
    fname_task = _task_id_from_path(path)
    args = d.get("args")
    if not isinstance(args, dict):
        args = {}
    if check_task:
        task = args.get("task")
        if task is None:
            raise ValueError(
                f"{path}: no args.task in the file, so its command cannot be "
                f"confirmed to match its filename (t{fname_task})")
        try:
            task = int(task)
        except (TypeError, ValueError):
            raise ValueError(f"{path}: args.task is not an integer: {args.get('task')!r}")
        if task != fname_task:
            raise ValueError(
                f"{path}: embedded args.task {task} != filename task {fname_task} "
                f"(an episode recorded under the wrong name is rejected, not scored)")
    start = None
    tr = d["rows"][0].get("tr")
    if isinstance(tr, list) and tr:
        start = tr[0]
    knobs = {k: args.get(k) for k in COMMAND_KNOBS if k in args}
    if knobs.get("reset_seed") is None:
        knobs.pop("reset_seed", None)  # absent / None = the reset used --seed (all original g339 records)
    dd = d["rows"][0].get("dd")  # --dauto: measured delay of each decision in control steps (50 ms); the board rows' own field
    if isinstance(dd, list):
        dd = [float(x) for x in dd]
    else:
        dd = None
    return {"task": fname_task, "placement": placement,
            "desc": d.get("desc"), "start": start, "knobs": knobs, "dd": dd, "pi_ms": d.get("pi_ms")}


def load_cell_outcome(path, check_task=False):
    """Back-compatible helper: the placement (0/1) recorded in one cell file."""
    return load_cell_record(path, check_task=check_task)["placement"]


def _panel_files(directory, family, seed):
    code = FAMILY_CODE[family]
    pattern = os.path.join(directory, f"pibcallSp_{code}_sc{seed}_t*.json")
    return sorted(glob.glob(pattern))


def load_panel_records(directory, family, expected_ids, seed=5000, check_task=True):
    """Load one family's panel as {task_id: record}; see load_cell_record.

    The returned panel must cover EXACTLY `expected_ids` with no duplicates:
    missing, extra, substituted, or duplicate-parsed cells raise ValueError so an
    incomplete or tampered seed block cannot be silently scored.
    """
    expected = set(int(i) for i in expected_ids)
    panel = {}
    for f in _panel_files(directory, family, seed):
        rec = load_cell_record(f, check_task=check_task)
        task = rec["task"]
        if task in panel:
            raise ValueError(f"{directory}: duplicate cell id t{task} for {family}")
        panel[task] = rec
    got = set(panel)
    if got != expected:
        missing = sorted(expected - got)
        extra = sorted(got - expected)
        raise ValueError(
            f"{directory}: {family} panel does not match the frozen cell set "
            f"(missing={missing}, unexpected={extra}, got {len(got)} of "
            f"{len(expected)})")
    return panel


def load_panel_from_dir(directory, family, expected_ids, seed=5000, check_task=True):
    """Load one family's panel as {task_id: placement}. Thin wrapper on records."""
    return {t: r["placement"]
            for t, r in load_panel_records(directory, family, expected_ids,
                                           seed=seed, check_task=check_task).items()}


def load_panel_json(path):
    """Load a panel stored as a flat {task_id: 0/1} JSON (used by fixtures)."""
    with open(path) as fh:
        raw = json.load(fh)
    return {int(k): int(v) for k, v in raw.items()}


# ----------------------------------------------------------------------------
# Provenance fingerprints (audit round 2): recover and compare the per-cell
# command (instruction text) and realized start.
# ----------------------------------------------------------------------------

def instr_sha256(desc):
    """SHA-256 of the raw instruction text (empty string if absent)."""
    return hashlib.sha256((desc or "").encode("utf-8")).hexdigest()


def round_start(start, nd=4):
    """Round a realized-start row to nd decimals for a stable fingerprint."""
    if start is None:
        return None
    return [round(float(x), nd) for x in start]


START_ROW_LEN = 15   # rt_eval_exp tr row: t, obj xyz, hand xyz, grip cmd, belt v, held, 2 finger joints, executed xyz action
ACTION_COLS = 3      # the last 3 columns are the policy's executed action (not simulator state)


def pre_action_start(start):
    """The start row without the executed action: the 15-column board row loses its last 3 columns
    (the action is a function of the policy and its noise, not of the scene start). Other lengths
    (synthetic fixtures) are kept whole."""
    if start is None:
        return None
    return list(start)[:-ACTION_COLS] if len(start) == START_ROW_LEN else list(start)


def start_sha256(start, nd=4):
    """SHA-256 of the rounded PRE-ACTION realized-start row (None if no trajectory)."""
    r = round_start(pre_action_start(start), nd)
    if r is None:
        return None
    return hashlib.sha256(json.dumps(r, separators=(",", ":")).encode("utf-8")).hexdigest()


def cell_fingerprint(rec, nd=4):
    """Per-cell command+start fingerprint for the frozen reference."""
    return {
        "task": rec["task"],
        "instr": rec["desc"],
        "instr_sha256": instr_sha256(rec["desc"]),
        "start": round_start(rec["start"], nd),
        "start_sha256": start_sha256(rec["start"], nd),
        "knobs": rec["knobs"],
    }


def _eff_reset_seed(knobs):
    """The seed that drove env.reset: reset_seed if recorded, else seed."""
    return knobs["reset_seed"] if knobs.get("reset_seed") is not None else knobs.get("seed")


def verify_panel_provenance(records_by_task, frozen_cells, nd=4, seed_aware=False):
    """Compare a loaded panel against a frozen per-cell reference.

    `records_by_task` is {task: record} from load_panel_records; `frozen_cells`
    is a list of cell fingerprints (as written by cell_fingerprint) from
    frozen_provenance.json. Returns a list of discrepancy strings, one per cell
    whose instruction, realized start, or command knobs differ from the frozen
    original, plus any missing cell. An empty list means every cell's command
    and start match the original -- the condition the prereg requires before a
    fresh repeat is treated as the same cell.

    seed_aware=True (E-0025 fresh evaluation seeds): the evaluation seed is the
    manipulated variable, so the knob `seed` may differ; EVERYTHING else must be
    identical: the start fingerprint (required, not optional), the instruction,
    every other command knob, and the seed that drove env.reset (reset_seed, or
    seed if absent), which must equal the original cell's reset seed.
    """
    issues = []
    for fc in frozen_cells:
        t = fc["task"]
        rec = records_by_task.get(t)
        if rec is None:
            issues.append(f"t{t}: present in the frozen reference but missing from the panel")
            continue
        if instr_sha256(rec["desc"]) != fc["instr_sha256"]:
            issues.append(
                f"t{t}: instruction differs from the original "
                f"(original {fc['instr']!r}, got {rec['desc']!r})")
        # the original's hash is recomputed from its stored start row so a stale stored hash cannot hide a mismatch
        fs = start_sha256(fc["start"], nd) if fc.get("start") is not None else fc.get("start_sha256")
        gs = start_sha256(rec["start"], nd)
        if seed_aware and (fs is None or gs is None):
            issues.append(f"t{t}: realized start missing (original {fs}, got {gs}); required in the seed-aware check")
        elif fs is not None and gs != fs:
            issues.append(f"t{t}: realized start differs from the original (start fingerprint mismatch)")
        if fc.get("knobs"):
            if seed_aware:
                rk = {k: v for k, v in rec["knobs"].items() if k not in ("seed", "reset_seed")}
                ok_ = {k: v for k, v in fc["knobs"].items() if k not in ("seed", "reset_seed")}
                if rk != ok_:
                    issues.append(
                        f"t{t}: command knobs other than the evaluation seed differ from the original "
                        f"(original {ok_}, got {rk})")
                if _eff_reset_seed(rec["knobs"]) != _eff_reset_seed(fc["knobs"]):
                    issues.append(
                        f"t{t}: env.reset seed {_eff_reset_seed(rec['knobs'])} != the original cell's "
                        f"{_eff_reset_seed(fc['knobs'])} (scene reset must not move)")
            elif rec["knobs"] != fc["knobs"]:
                issues.append(
                    f"t{t}: command knobs differ from the original "
                    f"(original {fc['knobs']}, got {rec['knobs']})")
    return issues


# ----------------------------------------------------------------------------
# Metrics
# ----------------------------------------------------------------------------

def placements(panel):
    """Number of placed cells in a panel (accepts a placement map or a record map)."""
    return sum(v["placement"] if isinstance(v, dict) else v for v in panel.values())


def gap(lang_panel, robot_panel):
    """Language placements minus Robot-init placements."""
    return placements(lang_panel) - placements(robot_panel)


def _placement_map(panel):
    return {t: (v["placement"] if isinstance(v, dict) else v) for t, v in panel.items()}


def reversals(panel_a, panel_b):
    """Number of cells whose outcome differs between two repeats.

    Both panels must cover exactly the same non-empty cell set (same task ids);
    otherwise the comparison is undefined and we raise rather than guess.
    """
    if not panel_a or not panel_b:
        raise ValueError("cannot score reversals on an empty panel")
    a = _placement_map(panel_a)
    b = _placement_map(panel_b)
    if set(a) != set(b):
        raise ValueError(
            "panels cover different cell sets; cannot score reversals "
            f"({len(a)} vs {len(b)} cells)")
    return sum(1 for t in a if a[t] != b[t])


def within_cell_reversal_rate(panel_a, panel_b):
    """Fraction of cells that reverse between two repeats of the same panel."""
    # reversals() raises on empty or mismatched panels, so n is a safe divisor.
    return reversals(panel_a, panel_b) / len(panel_a)


# ----------------------------------------------------------------------------
# Finalize statistics (launch-check fix round): reversal rates, delay, clustered interval
# ----------------------------------------------------------------------------

def reversal_row(panel_a, panel_b):
    """{count, denominator, rate} for one pair of repeats of one family."""
    n = reversals(panel_a, panel_b)
    return {"count": n, "denominator": len(panel_a), "rate": within_cell_reversal_rate(panel_a, panel_b)}


def _pct(xs, q):
    xs = sorted(xs)
    if not xs:
        return None
    k = (len(xs) - 1) * q / 100.0
    lo = int(k)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)


def cell_delay(rec):
    """(median, p95) of one cell's measured per-decision delay in steps, or (None, None)."""
    dd = rec.get("dd")
    return (_pct(dd, 50), _pct(dd, 95)) if dd else (None, None)


def delay_summary(records):
    """Pooled measured delay (steps) over every decision of every cell of one family/seed block."""
    pool = [x for r in records.values() for x in (r.get("dd") or [])]
    n_cells = sum(1 for r in records.values() if r.get("dd"))
    return {"n_decisions": len(pool), "n_cells_with_delay": n_cells, "n_cells": len(records),
            "median_steps": _pct(pool, 50), "p95_steps": _pct(pool, 95),
            "mean_steps": (sum(pool) / len(pool)) if pool else None}


# two-sided 95% Student-t critical values by df (pure python: no scipy on the login node)
_T975 = {1: 12.706204736432095, 2: 4.302652729911275, 3: 3.182446305284263, 4: 2.776445105197793,
         5: 2.570581835636314, 6: 2.446911848791681, 7: 2.364624251592785, 8: 2.306004135033371,
         9: 2.262157162740992, 10: 2.228138851986274}


def clustered_gap_interval(P, seeds, base_of=None, draws=None, rng_seed=None, level=95):
    """Mean over complete paired seed blocks of (Language - Robot-init placements), with a t-interval across blocks.

    P[(seed, family)] = {task: 0/1 or {"placement": 0/1}}. The two panels (all cells and their base-task
    memberships) stay fixed: the only random unit is the seed block (a fresh board repeat), so the interval
    measures board-repeat variation of the gap. With n blocks: mean +- t(0.975, n-1) * sd / sqrt(n); with the
    registered 3 blocks df = 2 (t = 4.3027). base_of / draws / rng_seed are accepted for call compatibility
    and unused (no resampling of tasks or cells). All-equal block gaps give sd 0 and a zero-width interval.
    """
    if level != 95:
        raise ValueError("only the 95% level is tabulated")
    seeds = list(seeds)
    n = len(seeds)
    if n not in _T975 and (n - 1) not in _T975:
        raise ValueError("need 2..11 seed blocks")
    gaps = []
    for s in seeds:
        g = 0
        for fam, sign in (("Language", 1), ("Robot-init", -1)):
            g += sign * sum((v["placement"] if isinstance(v, dict) else v) for v in P[(s, fam)].values())
        gaps.append(g)
    mean = sum(gaps) / n
    sd = (sum((g - mean) ** 2 for g in gaps) / (n - 1)) ** 0.5
    t = _T975[n - 1]
    half = t * sd / n ** 0.5
    return {"mean_gap": mean, "lo": mean - half, "hi": mean + half, "level": level, "df": n - 1, "t_crit": t,
            "block_gaps": dict(zip(seeds, gaps)), "sd_between_blocks": sd, "n_blocks": n,
            "scheme": "t-interval across the %d complete paired seed blocks (df %d); all 60 cells and their base-task memberships fixed; no cell or task resampling" % (n, n - 1)}
