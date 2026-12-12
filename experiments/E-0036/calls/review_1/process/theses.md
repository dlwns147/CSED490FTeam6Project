# Theses — the project's directions (process/theses.md; PI; at most 4 active)

PROPOSED 2026-12-07 at the kit migration from existing claims; all await user confirmation (decisions.jsonl Q-004).

## T-1 · Name grounding in a distilled tiny policy · proposed · opened 2026-12-07
- Question: why does a 12M distilled policy follow slots, not object names, when they are crossed, and what training fixes it on the board?
- Competing accounts: ours = reset plans can be steered (C-0003) but lifts fail because motion history/slot proximity dominates later (C-0005, C-0013, C-0015); alternative = capacity limit of the small head.
- Evidence so far: C-0002, C-0003, C-0005, C-0009, C-0024; E-0002..E-0010, E-0020/E-0021 queued.
- Retire when: a head reaches named first lifts on crossed board cells near π0.5, or capacity is shown to be the limit.

## T-2 · Paraphrase robustness without a large language model · proposed · opened 2026-12-07
- Question: can a tiny on-board policy close the paraphrase gap without an off-board canonicalizer?
- Evidence so far: E-0017 (canonical 30/30 vs raw 24/30), E-0018 (no canonicalizer ≥0.95), E-0019 (paraphrase head 29/30 vs 23/30); E-0029 retention pending.
- Retire when: E-0029 shows retention without losses across 7 families, or losses elsewhere.

## T-3 · Board-vs-sim deployment gap and repeatability · proposed · opened 2026-12-07
- Question: are board/sim per-cell disagreements (C-0028) and Robot-init weakness (C-0027) systematic or run variance?
- Evidence so far: C-0001 (board−sim −1.0), C-0027, C-0028; E-0024, E-0025, E-0027, E-0028 queued.
- Retire when: repeats locate the source or show it is noise.

## Retired
