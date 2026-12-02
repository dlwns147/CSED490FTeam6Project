I have read the charter, process, directives, state, the full knowledge ledger (claims + graveyard + refs), the selection-line queue, the E-0005 prereg/lock, and both candidates. Both answer Stage S3 for the focus claims C-0005/C-0006 (why the decorrelated head's name-directed reach at the reset frame fails to survive closed-loop execution). Here is my blind review.

---

# Phase B — Blind review (S3: competing hypotheses)

## Candidate A

**1. Fatal flaws.** None. The six hypotheses are genuinely mechanistically distinct (training-label content / state coverage / inference-time history shortcut / visual-geometry attractor / language-path utilization / artifact), a boring hypothesis is present (H6), the discrimination table and a named top measurement are both delivered, and no architecture change is designed (solutions confined to one-line "opens"). Main conclusions stand.

**2. Evidence problems.** No fabrication: all six citations are in the project's verified ledger [OBS:knowledge/literature/refs.jsonl] and A explicitly declines to re-fetch or add outside it. Numbers check out against the bundle: first-window toward-named 0.32 vs ρ1 0.10 / BCall 0.14, later windows 0.22/0.19/0.24, 15/32 named starts lost, 0/162 recovery, C_UNP−C_ρ1 = +0.02 [0,+0.05] [OBS:E-0004]; L1 plan switch 0.10→0.46 and expert-styled 382–430 mm [OBS:E-0005]; dose arithmetic 12.5% / 1.56% [OBS:selection_line_queue round 23]. One loose practice: A uses `[OBS:E-0004]` as a catch-all for facts that come from *other* runs in the same line (e.g. the 3-seed replication is P-DOSE/g355, not E-0004; the named-start→lift 7/22 vs 0/28 table is the P-MIX paired table). The facts are right; the ref id is imprecise — fixable, not fatal.

**3. Fixable weaknesses.** (a) The named "single highest-discrimination measurement" is the *already-running* gate-2 (M_g2); calling an experiment that will happen regardless "≈0 marginal GPU-h" is defensible but dodges the spirit — A's genuinely new discriminators (M_hist amnesiac replay, M_dec latent decoder) are stronger answers to the stage's actual question and are buried as follow-ups. (b) H6 is largely pre-refuted by A itself (P-DOSE 3-seed robustness, the hit→lift association), so as the mandatory boring hypothesis it is nearly dead on arrival. (c) H1 is double-labeled (both "= C-0006" and "provisional C-0011"); a synthesis applying IDs would double-count. (d) A has **no** hypothesis for "selection persists but grasp/capture fails" — see B's H3.

**4. Unique value (must survive synthesis).** H5 (identity *present but under-utilized* through the frozen language path, split from "identity lost" by a near-free latent decoder at reset vs mid-approach) and H4 (visual location-prior attractor) are mechanisms B lacks. M_hist (inference-only "amnesiac" history re-padding) and M_dec are novel, cheap, *interventional* separators that resolve precisely the history-vs-coverage fork. Explicit identification of H1 (label content) vs H2 (on-policy coverage) as the deepest tension, with literature grounding (causal confusion, copycat, DAgger, Group-DRO, forgetting) that aligns with the "theoretical backgrounds" directive.

---

## Candidate B

**1. Fatal flaws.** None. Five mechanistically distinct hypotheses with a boring hypothesis present (H4, heading-score inflation — an evaluation artifact), discrimination table, a named top measurement, and no architecture change. Main conclusions stand.

**2. Evidence problems.** No fabrication — B cites no external papers at all, so no citation risk, but also no literature grounding (a thoroughness gap vs the directive, not an error). Numbers are exact and well-sourced to specific files: 0B named-start 22→7, 1A 10→0 with the 5/3/2 breakdown [OBS:E-0004]; nominal 50/50; +0.02 [0,+0.05]; 0.10→0.46 and 382–430 mm [OBS:context/selection_line_queue.md]; the board 1/20 anchor [OBS:knowledge/claims.jsonl, C-0002]; expert-only fit/motor split [OBS:E-0007]. B's tagging is actually tighter than A's. Minor: H3 as stated ("the name *continues* to redirect horizontal commands, only capture fails") is in mild tension with the aggregate later-window decay (0.32→0.22→0.19→0.24), but B scopes H3 to "a subset of failures," so no contradiction.

**3. Fixable weaknesses.** (a) Narrower space: B has no "identity present-but-unused / language-capacity" fork and no explicit visual-geometry mechanism (both folded into confounds), so it cannot split "signal absent" from "signal present but unexploited." (b) B's own single measurement is conceded to be incomplete — "replay alone cannot distinguish history dependence from poor state coverage" — and B offers no cheap second step to break that tie (A's M_hist/M_dec do exactly this). (c) H2's distinguishing test ("physically valid incoming histories from different directions at a fixed current state") may be hard to construct validly; feasibility is not flagged. (d) No graveyard check stated (A did one).

**4. Unique value (must survive synthesis).** H3 — **selection stays correct, grasp execution (height/overshoot/close-timing) fails and a neighbor is captured** — is a mechanistically distinct failure mode A entirely omits, and it is the natural explanation of the "other-object lift" subset. The sharp 0B(7/22) vs 1A(0/10) asymmetry as the central datum. The board link (CHARTER's primary evidence). And the cleanest single discriminator: a *counterfactual same-state A/B prompt-swap* at reset **and** at the first executable pre-close replan after frame 7 (= Codex round-23's proposal), which is interventional and un-confounded by elapsed steps — better than A's correlational M_rev, and it localizes the first divergence (reset→H4, replan→pre-grasp, persistent reversal+missed capture→H3) in one near-free pass.

*Shared, non-discriminating note:* neither engages CAST (arXiv:2508.13446, counterfactual labels for VLA instruction-following), the closest methodological work in the ledger — defensible for an S3 "don't design the solution" stage, but worth flagging for S4/S5.

---

## Head-to-head (which is more useful for the next step)

Both are error-free and converge on the same decisive fork; the choice is between breadth+grounding and focus+a sharper discriminator. A is the more complete S3 map: it adds two valid mechanisms B lacks (geometry attractor; identity present-but-unused, latent-decodable) and two genuinely new near-free *interventional* separators (amnesiac history replay, mid-approach identity decoder) that resolve exactly the history-vs-coverage ambiguity B concedes its single replay cannot, plus literature that satisfies the "theoretical backgrounds" directive. B is tighter, board-anchored, and uniquely contributes the selection-intact/grasp-fails mechanism (H3) and a cleaner counterfactual replan-replay. On "information gain per GPU-hour" A offers a sequence of near-free forks where B offers one (acknowledged-incomplete) measurement — so A hands synthesis more correct, separately-testable material. Prefer A narrowly; B's H3, the 0B/1A framing, and the fixed-state prompt-swap replay must survive into synthesis.

```verdict
preferred: A        # A | B | tie
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```