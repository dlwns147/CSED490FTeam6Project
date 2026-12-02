I've now verified the critical items. All three of A's citations I was unsure about are **real and accurately described**:

- **arXiv:2609.38616** "Correcting WHERE, Preserving HOW... via Referential Guidance" — exists, exact title, ReGuide = training-free test-time wrapper w/ semantic+geometric rebinding, frozen policy. Matches A's description.
- **arXiv:2506.13922** "DynaGuide: Steering Diffusion Polices with Active Dynamic Guidance" — exists (even the title typo "Polices" is real), external dynamics model at denoising time. Matches A.
- **arXiv:2611.32206** PSG — confirmed method name *and* the exact numbers A quotes (22.0→52.6% reach, 16.6→40.8% success on LIBERO-PRO Object/Position). Also already verified in the project's `refs.jsonl`.

A's other two (2508.13446 CAST, 1905.11979 Causal Confusion) are in `refs.jsonl` with matching titles. A's citations are not fabricated. B made no external citations. Now writing the review.

---

# Phase B — Blind review: S4 mechanism-driven solutions

Both candidates target the same supported precondition (**C-0003**, plan-level name use needs ρ=0 + decision-frame dose [OBS:knowledge/claims.jsonl]) and the same unaudited closed-loop deficits from E-0010 (**C-0018** [OBS:knowledge/claims.jsonl]). Both correctly land on the context-prescribed fix — take *direction* from the decorrelated expert and *motor profile* from frozen BCall — as their #1 [OBS:context/latest_results.md]. I verified every numeric claim against the three result files and the external citations by fetch. The differentiation is in literature coverage and experimental-design sharpness.

## Candidate A

**1. Fatal flaws.** None that invalidate its conclusions. I checked its single largest risk — fabricated citations (the "most damaging error" per the rules) — and it does **not** materialize: all five papers exist with exact titles, and the specific attributions are accurate, including PSG's benchmark numbers [FACT:arXiv:2611.32206], ReGuide as a training-free test-time rebinding wrapper [FACT:arXiv:2609.38616], and DynaGuide's external-dynamics denoising-time steering [FACT:arXiv:2506.13922].

**2. Evidence problems.**
- Minor mis-citation: the M2 row attributes nominal-A `0.74` and `−0.26 [−0.42,−0.10]` to [OBS:experiment/results/gate1_p_reach.txt], but those numbers live in `gate2_p_mix.txt`; `gate1` holds only the `|d|` figures [OBS:experiment/results/gate2_p_mix.txt]. The numbers themselves are correct and in-bundle, so this is attribution sloppiness, not invention.
- "both trained arms … command **362–403 mm**" is the UNP range; ρ=1 actually commands 399.9/408.9 mm [OBS:experiment/results/gate1_p_reach.txt]. The point (both arms expert-like vs. BCall 181) stands; the interval is just mislabeled.
- The per-window decay `0.82→0.56→0.50→0.39→0.24`, P-PHASE's 50/46/55%, P-CONF's flat `C₀−C₁=0 [0,0]`, and the ReGuide/CAST/Causal-Confusion deltas are all accurate [OBS:experiment/results/gate2_trajectories.txt][OBS:context/latest_results.md][OBS:context/selection_line_queue.md].

**3. Fixable weaknesses.**
- **S2 over-claims at later replans.** Point 1 says S2 fixes "M1 at every replan" because the "name signal we proved exists in the ρ=0 head's plan direction (C-0003)." But C-0003 is *reset-frame only*, and E-0010 shows the UNP head's own heading reverts to the slot in closed loop (`0.82→0.24`) [OBS:experiment/results/gate2_trajectories.txt]. So the signal S2 injects suffers from M1 itself on self-driven states; S2 is really a *test* of whether that heading transfers onto BCall-driven states (a coverage probe, C-0014), which A correctly states in points 5–6 but oversells in point 1. Reframe S2 as a coverage test, not an M1 fix.
- **S1 conflated with the registered fallback.** A calls S1 "the fallback P-MIX's prereg named" [OBS:context/selection_line_queue.md], but that fallback anchors BCall on *successful nominal trajectories*, whereas A's "profile channel from frozen BCall on the **same** states" is a step beyond it (anchoring on the crossed state) — A under-claims its own delta and muddies which states carry the motor anchor.
- The "both deficits share one root (coupling what+how)" unification is slightly in tension with A's own S4, which fixes M1 while "leaving M2" — i.e., they are separable, as A elsewhere admits.

**4. Unique value (must survive synthesis).**
- The **cited closest-work analysis the stage explicitly demands** — and the strategically important finding that **PSG (2611.32206) and ReGuide (2609.38616) are now required baselines** on the same teacher (π0.5)/benchmark family, which the CHARTER's "proper baselines" directive forces into scope. B lacks this entirely.
- **S2 as a near-zero-cost inference-only probe** (~3 GPU-h, existing checkpoints) — highest info-per-cost first move and a direct board-deployability test.
- Explicit, correct graveyard clearance of G-0004/G-0011/G-0012/G-0013 for all four solutions [OBS:knowledge/graveyard.jsonl].
- S3 (slot-position invariance) and S4 (phase-uniform isolator) give genuine diversity; S3's use of P-CONF's flat dose-response as a cautionary prior is sharp.

## Candidate B

**1. Fatal flaws.** None that invalidate its conclusions. Every numeric claim is exact: C_plan 0.847/0.813, C 0.21, +0.19 [0.10,0.29], 0.74 vs 1.00, 1/20 board, and especially the aggregate crossed-start table (82 starts → 32 named / 14 slot / 9 other / 27 none; 22/42 in 0B, 10/40 in 1A), which I confirmed line-by-line [OBS:experiment/results/gate2_trajectories.txt][OBS:experiment/results/gate2_p_mix.txt]. (Notably, this is the table the *prior* synthesis flagged a candidate for miscounting; B gets it right.)

**2. Evidence problems.**
- **No external citations at all.** B flags all external closest-work as "unverified recollection" due to a stdin-only restriction — honest, and the right call under rule 2 if it truly lacked search. But it means B **fails stage requirement 4** (cited closest prior work with precise delta) and, critically, **misses PSG (2611.32206)** — the single most relevant paper (same teacher, same failure, same benchmark), which sits in the project's own verified `refs.jsonl` and is directly adjacent to B's proposal 2 (steer a frozen policy toward a bearing). This is a real "missed closest work," mitigated only by B's candor that novelty is open.

**3. Fixable weaknesses.**
- **Proposal 2 re-enters graveyarded territory without acknowledgment.** Predicting "one table-plane target point at reset from deployable inputs" is destination feed-forward in spirit; **G-0011 (P-DEST-FF) was killed because leave-task-out R² < 0** and **G-0012 found "nothing usable at 7×7"** [OBS:knowledge/graveyard.jsonl]. B never cites G-0011 or states a `revive_if`, violating rule 3, and the strong negative prior makes B's rank-2 placement too generous. B *does* build the mitigant (measure reset-point error first, oracle-coordinate ceiling), which is good practice — but the graveyard entry should be named and the localization prerequisite treated as the gating risk it is.
- B's reliance on an "equally slow, direction-preserving control" as the headline comparison is excellent but should be stated as a reusable control for *all* motor-retention proposals, not just proposal 1.

**4. Unique value (must survive synthesis).**
- **The slow-reach confound elevated to the primary baseline:** "a recovery in placement could be explained entirely by shorter reaches" — the single most important control for the whole direction/motor-factorization line, and B makes it the headline rather than a guard.
- **The precise delta vs. the registered fallback:** the fallback's BCall anchor "leaves the motor profile unconstrained on crossed expert states," whereas B constrains motor on the very state where heading changes [OBS:context/selection_line_queue.md]. This is the sharpest single design insight in either candidate and A only gestures at it.
- **The oracle-coordinate localization ceiling** (proposal 2) and the **exact-restore clone-branch + same-state-slot-label + dose-matched-coverage controls** (proposal 3, instantiating the deferred P-DSEL) — rigorous discriminators A does not supply.
- Correct avoidance of G-0004/G-0012 (no feature exchange, no 7×7 identity classifier) is stated.

## Head-to-head (≤5 lines)

Both are honest, numerically accurate, and non-fabricating, and both correctly pick the direction/motor-factorization fix as #1. **A is more useful for the next step:** it fulfills the stage's cited-closest-work requirement accurately and surfaces PSG/ReGuide as newly-mandatory baselines (a CHARTER obligation B entirely omits), offers a near-free inference-time first probe, and is appropriately conservative about the unaudited E-0010. B's edge is experimental-design craft — the slow-reach control, the crossed-state motor-constraint delta, and the oracle ceiling — which should be grafted into A's Solution 1 to harden it. Ideal synthesis = A's portfolio + literature, with B's controls as the gating comparisons; drop B's rank-2 placement of the destination-prediction proposal pending a G-0011 localization check.

```verdict
preferred: A
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```