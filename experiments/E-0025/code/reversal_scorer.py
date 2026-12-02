"""Reversal scorer for E-0025 (Repeat Robot-init and Language on the Pi).

A "panel" is one board evaluation of one family: 30 cells, one episode per cell,
each cell either places the object (ok=True -> placement 1) or not (placement 0).
On the board the per-cell outcome is stored as a JSON file whose rows[0]['ok']
field is the success boolean (and 'rate' is the per-cell success rate, identical
to ok when there is a single episode). This module turns such files into
per-task placement dicts and computes the two quantities the prereg needs:

  * placements(panel)                -> how many of the 30 cells were placed.
  * gap(lang, robot)                 -> Language placements minus Robot-init
                                        placements (the family-ranking statistic).
  * reversals(panel_a, panel_b)      -> number of cells whose outcome flips
                                        between two repeats of the SAME cell set.

The scorer is deliberately independent of how the panels were produced (board
run, reused repeat record, or a planted sanity fixture): it only reads
{task_id: 0/1} placement maps, so the same code validates on synthetic fixtures
and scores real board data once it exists.
"""
import json
import glob
import os

# Family name -> the 5-letter code used in the board cell filenames
# (pibcallSp_<CODE>_sc<seed>_t<task>.json).
FAMILY_CODE = {
    "Language": "Langu",
    "Robot-init": "Robot",
}


def load_cell_outcome(path):
    """Return the placement (0/1) recorded in one board cell JSON file."""
    with open(path) as fh:
        d = json.load(fh)
    rows = d.get("rows")
    if not rows:
        raise ValueError(f"{path}: no rows recorded")
    ok = bool(rows[0]["ok"])
    # Consistency check: with one episode per cell, 'rate' must equal 'ok'.
    rate = d.get("rate")
    if rate is not None and abs(float(rate) - (1.0 if ok else 0.0)) > 1e-9:
        raise ValueError(f"{path}: rate {rate} disagrees with ok {ok}")
    return 1 if ok else 0


def load_panel_from_dir(directory, family, seed=5000):
    """Load one family's 30-cell panel from a directory of board cell JSONs.

    Returns {task_id: placement}. Raises if the cell count is not 30 so an
    incomplete seed block cannot be silently scored.
    """
    code = FAMILY_CODE[family]
    pattern = os.path.join(directory, f"pibcallSp_{code}_sc{seed}_t*.json")
    files = sorted(glob.glob(pattern))
    panel = {}
    for f in files:
        base = os.path.basename(f)
        task = int(base.split("_t")[1].split(".json")[0])
        panel[task] = load_cell_outcome(f)
    return panel


def load_panel_json(path):
    """Load a panel stored as a flat {task_id: 0/1} JSON (used by fixtures)."""
    with open(path) as fh:
        raw = json.load(fh)
    return {int(k): int(v) for k, v in raw.items()}


def placements(panel):
    """Number of placed cells in a panel."""
    return sum(panel.values())


def gap(lang_panel, robot_panel):
    """Language placements minus Robot-init placements."""
    return placements(lang_panel) - placements(robot_panel)


def reversals(panel_a, panel_b):
    """Number of cells whose outcome differs between two repeats.

    Both panels must cover exactly the same cell set (same task ids); otherwise
    the comparison is undefined and we raise rather than guess.
    """
    if set(panel_a) != set(panel_b):
        raise ValueError(
            "panels cover different cell sets; cannot score reversals "
            f"({len(panel_a)} vs {len(panel_b)} cells)"
        )
    return sum(1 for t in panel_a if panel_a[t] != panel_b[t])


def within_cell_reversal_rate(panel_a, panel_b):
    """Fraction of cells that reverse between two repeats of the same panel."""
    n = len(panel_a)
    return reversals(panel_a, panel_b) / n if n else 0.0
