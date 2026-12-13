## K1

**Original field decision.** The decision is how to repair dynamic placement for a small distilled head: re-weight how it uses proprioception (GAP or state-free training), change how async chunks are scheduled or handed over, or add foresight. The rival that makes it consequential is stale or geometric execution. In that account the head releases when its plan says so, and a chunk planned before the reversal (E8 executes up to 0.4 s of it) lands 12–16 cm off target. That matches the measured 10–16 cm offset without any self-motion cue.

**The new evidence (E-0042) removes the original contrast.**
- **No base-rate excess.** 65 of the 119 first releases (54.6%) fall within 10 ticks after a reversal. A reversal about once per second makes a 10-tick window cover about half of all time, so there is no clear excess to explain.
- **B0 is zero.** In 0/19 eligible replay states, any arm released, and the truthful replay (my B0) was 0/19. My B0 ≈ 0.6–0.8 was wrong on these units, and the rollout-hazard design cannot estimate B0 − B3.
- **Staleness is unresolved.** 30 of the 65 releases came from requests made before the reversal, which is plain staleness. Early releases (1 tick after) are all pre-reversal-request, and releases 8–10 ticks after are all post-reversal-request.
- **Prefix is ineligible.** The deployed head has no action-prefix input (inpaint 0 in N's eval), so R2 and branch B4 are ineligible (REMAC is arXiv:2601.20130, not 2512.05964).
- **Velocity is observable.** The head sees two proprio frames, so it can see velocity (from tick r−1 to r, up to 9–10 ticks old).

**Replacement question (new, valued afresh).** On the post-reversal-request releases that actually occur, does the release chunk need the velocity carried by the earlier proprio frame, at fixed current pose, geometry and images? The decision stays the same. A yes selects the proprio-reweighting contest. A no retires H and leaves visual-alignment or stale-plan accounts.

I considered two mechanisms.
- **M1, a velocity-only edit.** Keep the current-frame pose and both images, and replace only the earlier state frame. This changes velocity at fixed geometry, which answers the terminal-position counterexample. I kept it.
- **M2, a position-alignment or image rule.** Swap the images and keep the state, which tests the visual-alignment rival. I kept it as a discriminator arm only, because the image swap alone moved the gripper dimensions by ≤ 0.021 in p2.
- **Prefix handling.** It is ineligible, so I did not develop it.

```gaps
gaps:
- title: "Is the velocity carried by the earlier proprio frame necessary for the release command of a static-trained head at a moving receptacle?"
  root_question: "At fixed current pose, geometry and images, does changing only the arm velocity the head sees remove the open command in the chunks that release after a target reversal, so dynamic-placement training should re-weight proprioception, or is the open command set by visual alignment / a stale plan, which re-weighting cannot fix?"
  contribution: "If the open command needs the velocity (proprio frame r−1): small static-trained heads release on a self-motion cue, and D2 training moves to reducing velocity reliance (GAP / state-free) at no Pi cost. If it does not: the self-motion account is retired for this head, and release errors go to visual alignment or stale execution."
  source_type: "bridge (our observation x a paper's account)"
  source: "(1) E-0042 p0/p1/p2 (not audited): two-frame proprio, no prefix, 119 first releases, 65 within 10 ticks after a reversal, 35 from post-reversal requests, p2 chunk gripper values 0.96–0.99 in 19 eligible dev states. Removing it removes the head inputs and the unit definition. (2) arXiv:2602.12032 (GAP): proprioception dominates in motion-transition phases, so it supplies the training remedy. Without it the decision has no published remedy to select. (3) E-0037 (not audited): 38/49 failures release within 0.5 s after a reversal; p1's 54.6% shows this may be base rate. Removing it leaves the question but not the reason to ask. REMAC arXiv:2601.20130 (corrected id) supplies R2, which is ineligible here (no prefix); it changes only the exclusion of B4."
  first_pass: "Stage-1 entry 1 / stage-2 K1. Changed: the contrast moves from rollout hazard after restoring before the reversal to a necessity edit on the release chunks that occurred; B0 = 1 by construction; B1/B2/B4/B5 dropped."
  thesis: "New (valued afresh): which input channel carries the release decision of a small distilled policy on dynamic placement. Bears on D2 and on the frontier row Goal C/D2 'what limits the leaders'."
  hypothesis: "H (M1): on post-reversal-request release chunks, setting only the earlier state frame r−1 so the finger and eef velocity match the pre-reversal carry (current pose held) removes the open command in ≥ 50% of units, while a same-norm perturbation that leaves the velocity unchanged (r−1 = r) removes it in ≤ 15%, and the image swap removes it in ≤ 15%. Rivals: (G, geometric alignment) the head opens when the current pose and image say 'over target': velocity edits remove ≤ 15%, the image swap removes ≥ 50%. (S, stale plan) the open command is already in the chunk planned before the reversal: handled by the census, which excludes those units. Under G, a terminal-position rule with no velocity dependence passes every velocity edit unchanged."
  rival: "G (terminal-position / visual rule, Codex's counterexample): velocity edits at fixed current pose change nothing (≤ 15% of units lose the open command). Outcome possible under G that my WIN excludes: the B-velocity arm 5/35, the B-image arm 22/35. Because pose and images are held fixed, this outcome fails the WIN clause 'velocity edit ≥ 50% and ≥ 25 pp above the control'. S (stale plan): units from pre-reversal requests are excluded by the provenance census (open command generated from a request whose frame is after the reversal, with the 2-frame rule)."
  estimand: "Per-unit paired change in the open command of the release chunk (gripper-channel minimum over the first 10 ticks crosses the open threshold) under the velocity edit, vs the control edit, vs the image swap."
  poc: "Step 0 (logs only, ~1 GPU-h of reading): the permutation base rate. Shift reversal times and recompute the share of first releases within 10 ticks after a reversal for all 119 releases, for failures and for successes. If observed ≤ null + 10 pp: the reversal link is base rate; stop and report. Step 1, one code read: confirm the edit is implementable (the state tensor's r−1 slot). Main: N's 35 post-reversal-request releases (24 under the 2-frame rule) from E-0035, plus the base head if available. For each, restore the request-tick observation, hold the noise seed, and run the chunk forward only (no rollout) under: A original; B velocity edit (frame r−1 only); C control edit of the same norm, velocity unchanged; D image swap; E both frames identical; 8 noise seeds each. Cost: about 18.5 GPU-s per pair, so 35 × 5 arms × 8 seeds ≈ 10 GPU-h upper bound, well under the cap; it runs in 2–3 h on several lanes. Endpoint: the open command (yes/no) per unit and seed."
  win_kill: "WIN: B removes the open command in ≥ 50% of units (a 25-unit minimum), the paired difference B−C ≥ 25 pp with a unit-cluster exact interval excluding 10 pp, and D ≤ 25%. Action: queue the matched-cost contest on F3 (GAP-style and state-free head vs the base head and N, 400 cells, +8 pp margin). KILL: B−C upper bound < 10 pp, or D ≥ 50% (visual rule): retire self-motion for this head; the next test is the alignment account. INCONCLUSIVE: fewer than 20 units after the census, or the interval crosses 10–25 pp: do not train; name the census as the binding fact. If the replay reproduces the 0/19 release outcome (A shows no open command), the edits cannot be scored: dropped."
  arithmetic: "Both arms run the same 12M head, so no matched-cost difference in the test; the later contest (GAP / state-free) has zero added Pi cost. Precision: 35 units give an exact binomial half-width about ±16 pp at 50%; 24 units give about ±20 pp, so the 25 pp paired margin is resolvable only for large effects (pairs ≥ 20 discordant). The 8 noise seeds average within-unit noise but do not add units. Borrowed numbers: none from GAP (abstract gives none); counts from E-0042 (not audited, development cells)."
```

**Counterexample test and recipes.**
- **Terminal-position rule (Codex).** Velocity edits at fixed pose change nothing, so B−C < 10 pp and KILL fires. WIN does not.
- **Any edit lowers release (R_ood).** The same-norm control C removes the open command as often as B, so the B−C clause fails.
- **Stale plan.** It cannot satisfy WIN because only post-reversal requests are used.
- **Third recipe serving both settings.** A GAP-style head trained with a velocity-dropout term would help under H and cost nothing under G. That is a method contest to run only after WIN.
- **Cheaper qualified recipe.** The geometric-alignment rival is already covered by arm D.
- **The estimate is underpowered.** With 24–35 units, an effect below about 25 pp cannot be resolved. That ends in INCONCLUSIVE, and nothing ships.

```repair
repair:
- {id: "K1", answers: ["terminal-position rule (Codex strawman-rival) -> arm B edits only frame r-1 at fixed current pose, control C, image swap D, and the G outcome 5/35 vs 22/35 is excluded by the WIN clauses", "B1/B5 unconstrained, counting all releases lets suppression win -> only existing releases from post-reversal requests are scored; B0 = 1 by construction; arms B1/B2/B5 dropped", "velocity observability unknown (Claude missing fact) -> two-frame proprio confirmed by E-0042 p0; no prefix, so R2/B4 ineligible", "provenance census and stale-plan rival -> units limited to open commands from requests whose frame is after the reversal (35, 24 under the 2-frame rule)", "B5 changes delay and horizon together -> dropped", "precision priced -> 35 units give about ±16 pp, 25 pp margin, INCONCLUSIVE below 20 units", "REMAC citation -> corrected to arXiv:2601.20130"], changed: "the contrast moves from rollout hazard after restoring before the reversal to chunk-level necessity edits on actual release chunks; a base-rate permutation step 0; new question, valued afresh", dropped: ""}
```

```searches
searches:
- {query: "REMAC masked action chunking intra-chunk inconsistency Wang ICLR 2026 arXiv", where: "web", hits: ["arXiv:2601.20130 Real-Time Robot Execution with Masked Action Chunking"], open: "no prefix conditioning in our deployed head, so REMAC's prefix-preserved sampling does not apply; its training-time masking is the only transferable part"}
refs:
- {id: "arXiv:2601.20130", title: "Real-Time Robot Execution with Masked Action Chunking", url: "https://arxiv.org/abs/2601.20130", checked: "2026-12-13"}
papers:
- {id: "arXiv:2601.20130", title: "Real-Time Robot Execution with Masked Action Chunking", date: "2026-01", result: "names intra-chunk inconsistency as a second failure beside inter-chunk discontinuity; masked training plus prefix-preserved sampling raise completion rates and can combine with RTC (numbers not extracted)", assumption: "delay mismatch between observation and executed actions", endpoint: "completion rate and task speed", open: "no gripper-event or moving-target analysis; no model without a prefix input", contradicts: ""}
```

**Could not verify.** The E-0042 numbers are unaudited development facts. I did not check the head's code, the 8-seed replay determinism, or how many of the 35 units are in N rather than the base head.

Sources:
- [arXiv:2601.20130](https://arxiv.org/abs/2601.20130)
