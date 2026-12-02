I've now reviewed all inputs and verified the numbers against the raw context. Here is my Phase C' faithfulness check.

## Phase C' — Synthesis faithfulness check (Thread T01, Robot-init weakness)

**Summary.** The synthesis faithfully represents both candidates and both reviews. Every substantive proposal survives with attribution (candidate A's paired-start simulation and Pi board-repeat; candidate B's zero-GPU record/task screen and synthetic matched-start fallback), all three fatal flaws raised in the review of B are converted into concrete design constraints rather than waved away, the numbers all trace to the ledger and context logs, and the brief is a faithful, outsider-readable summary. I found no faithfulness or validity problem that warrants rejection.

**1. Dropped without reason?** No. The convergent section carries both candidates' shared core (within-scene pose test; first-reach localization at the controller interface; pre-rollout physical-state inventory; the "≥5 of 10 board failures followed some lift" bound). The divergent section carries each candidate's distinctive proposal with a label. The "Dropped" section states a reason for each discarded interpretation.

**2. Distorted / strengthened / misattributed?** No. Attribution is correct: B owns the CPU record-screen, A owns the Pi board-repeat, A owns the later-failure/scorer caveat, B owns the synthetic matched starts. Status claims are not inflated — the ledger keeps C-0027 (observed Robot-init weakness) as an observation and C-0037/C-0038/C-0040/C-0042 as hypothesized, and every decision rule gates a `supported` change on a passing audit. Numbers verified: board 20/30, sim 19/30, TurboVLA 18/30, Language 22/30 (later raw-instruction 24/30), 5 no-lift of 38 board failures, 408/600 expert episodes starting 1–3 cm off — all match `context/latest_results.md` and `context/selection_line_queue.md`.

**3. Conflicts resolved by argument?** No. All four rows in the Conflicts table give a concrete resolving action (run the zero-GPU screen; time one complete pair and project cost; simulation vs board ranking repeat; use the inventory to decide which pairs are reconstructible).

**4. Review fatal flaws ignored?** No. The review of A flagged none. The review of B's three fatal flaws are each addressed: (i) the overlap screen is kept as screening with per-task numerators/denominators and the causal question handed to the paired test; (ii) the motion metric now requires a pre-qualified reference endpoint, executed controller targets, time-aligned tracking, and contact/joint-limit evidence; (iii) the synthetic starts survive only with feasible-path checks and a common-command replay. No fabrication was alleged by either review, and I found none.

**5 / 5c. Machine-readable blocks & queue admission.** Both preregs are complete and runnable. Target claims (C-0027, C-0037, C-0038, C-0040, C-0042) all exist; no new claim IDs are created, so the `next_free_claim_id: C-0045` sequencing is not triggered. Each `predictions` block has metric/direction/threshold; `Depends on: none`; each has a known-answer test (no-op replay through action 8, planted failing task, two-trace scorer test, mirrored-axis check; and for the board repeat, duplicate-file zero-reversal plus a planted flip). Budgets respect the caps (prereg 1 ≤12 GPU-h with a 4–6 estimate; prereg 2 is 0 GPU-h / ≤12 board-hours, sequential on the one Pi). The `vote` and `brief`/`prereg` fences are valid.

**6. Readability / brief.** Every ID is explained on first use (e.g. "C-0041 (episode-horizon exhaustion)"); CPU/GPU are spelled out; the review-of-A gaps are closed (the signed-error axis is now fully specified: world-horizontal, perpendicular to the nominal gripper-to-target bearing, right-hand rule about world up; the 10-pp threshold is explained as three net placements/30 at equal weights and flagged as larger than the observed two-placement gap with no power guarantee). The `brief` is in English, uses "one model"/"the other model" (no A/B), carries no tags/JSON, states numbers with their baseline, and plainly says what is not yet known with the cheapest check.

**7. Research overview.** No `research-md` block is present in this S1 synthesis; nothing to check.

```verdict
approved: true
issues: []
```

## My independent vote (Phase D)

The two preregistered experiments — the paired nominal-vs-perturbed start simulation and the Robot-init-vs-Language board repeat — enter the queue (room 8, inbox empty), so S8 is premature: there are no results yet and no `mine_pending`. Calibration has passed. The cheapest uncertainty this thread can reduce without waiting is C-0041 (episode-horizon exhaustion): the saved Robot-init trajectories let me separate failures that still held the intended object at the cutoff from those already lost during carry or release, at zero GPU-hours, which also sharpens how the paired-start results should later be read. The four mechanism hypotheses (C-0037 opening-command error, C-0038 posture limit, C-0040 shared task difficulty, C-0042 ranking variance) are already covered by the queued paired test, and no design carries an unresolved fatal flaw, so no kill/park and no split are warranted. Keep priority normal — the horizon check is informative but not the single most pivotal result for the other threads.

```vote
next: S3
focus: [C-0027, C-0041]
reason: "While the paired-start simulation and the Robot-init-vs-Language board repeat run in the queue, use the saved Robot-init trajectories (perturbed-start cells, C-0027) to sharpen the episode-horizon hypothesis C-0041 at zero GPU cost by separating episodes still holding the intended object at the cutoff from those already lost during carry or release."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```