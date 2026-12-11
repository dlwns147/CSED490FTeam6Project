I have everything I need. This is a solo Stage D (Design) for thread **T06** (scope C-0017), covering three targets: C-0017 (hypothesis → discriminating test), C-0019 and C-0021 (solutions → minimal PoCs). No `prev/`, `experiment/`, or candidate files exist, so I write as a single author. Here is my result.

---

## Summary

I designed three sim-only preregistrations (no Pi/board — the Pi is occupied by E-0029 per the latest directive). The lead experiment **E-0030** is a seed-replication calibration that directly settles my thread's hypothesis C-0017: whether the single-seed P-MIX reset-redirection result (C-0018: closed-loop named-switch gain C 0.21 vs 0.02 control, +0.19 [0.10, 0.29]) is an artifact of training-seed variance or a reproducible effect. **E-0031** is the minimal PoC for the factorized-reach solution (C-0019); **E-0032** is the minimal PoC for the slot-position-penalty solution (C-0021). Because both solutions exist only to preserve/improve the reset redirection that E-0030 tests, I gate them with `Depends on: E-0030`, so no training compute is spent preserving a redirection effect until E-0030 confirms it is not seed noise. Confidence: the designs are discriminative (each alternative predicts a different outcome) and reuse existing banks/protocols; the main risk is per-seed closed-loop rollout cost, which I cap at ≤12 GPU-h per ticket by using a reduced crossed-cell panel.

## Analysis

**What C-0017 is really asking, and why it gates the thread.** C-0018 (the observation my thread is built on) is a *single-seed, unaudited* simulation: one fitted P-MIX head (25% decorrelated rho=0 expert stream, early-weighted, episode-correct history) produced 82% name-directed first windows on crossed cells but converted only 32/82 to named first lifts, with later windows decaying 56/50/39/24% and nominal placement dropping to 0.74 vs 1.00 for frozen BCall [OBS:experiments/E-0010/results/gate2_p_mix.txt]. A fine-tuning run's behavior is known to vary run-to-run, and the headline gain's interval (+0.19 [0.10, 0.29]) was computed over *resets*, not over *training seeds* [INFER]. C-0017 says the across-seed component was never folded in, so both the reset advantage and the (already weak) start-to-lift association may shrink toward the matched control once you re-fit independently. This is the cheapest high-leverage question in the thread: three downstream claims (C-0019 factorization, C-0021 penalty, C-0022 weight-redistribution) all assume the reset redirection is a real target worth preserving. **E-0030** answers it by re-fitting the exact E-0010 recipe across ≥4 seeds plus matched rho=1 controls and treating seed as a resampling level in the interval.

**The discriminating structure of each experiment** (if every alternative predicted the same outcome I would drop it):
- **E-0030 (C-0017):** "seed variance inflates" predicts a shrunk across-seed mean gain with wide between-seed spread and a weakened within-cell start→lift association; "effect is real" predicts the gain and association reproduce with tight between-seed spread. Distinct outcomes.
- **E-0031 (C-0019):** "factorization works" predicts an unconditional named-first-lift gain in the hard swapped (1A) cell over a *post-clipping per-step planar-speed-matched, direction-preserving control* with nominal placement retained vs frozen BCall; "trivial speed explanation" predicts the speed-matched control gains equally (so the factorized gain collapses); "no effect" predicts neither gains. The speed-matched control is what makes this discriminative rather than a demo — it isolates target-choice supervision from mere motor slowing. This is **not** a revival of G-0005 (expert-only tuning, killed for motor collapse to 0.16–0.32 placement): C-0019 supervises the motor profile from *frozen BCall on the same state*, which is precisely the motor-retaining design G-0005 lacked.
- **E-0032 (C-0021):** "penalty helps" predicts a two-prompt directed-switch gain over a *matched β=0 decorrelated decision-frame-weighting control* with nominal retained; "reweighting suffices" predicts β=0 (the Group-DRO/JTT reweighting family, arXiv:1911.08731 / arXiv:2107.09044) matches it; "null / name-blind" predicts no switching. The β=0 arm is the trivial baseline the matrix flags. The primary metric is behavioral two-prompt switching, **not** decoder accuracy — this keeps it distinct from G-0014 (LUPI auxiliary position loss, killed because the readout changed but behavior did not).

**Why gate E-0031/E-0032 behind E-0030.** Both solutions are defined only to preserve (C-0019) or amplify (C-0021) the reset redirection. If E-0030 shows that redirection is seed noise, spending ~10 GPU-h each training factorized/penalized heads to preserve a phantom is wasted. `Depends on: E-0030` lets both wait for the calibration result; at my A stage I analyze E-0030 first and cancel the two PoCs (via `queue-ops`) if the premise collapses, or let them run otherwise. This is the information-per-GPU-hour-optimal ordering.

## Open questions (could not settle at design time; cheapest check named)

1. **How many seeds are enough to bound the seed-variance component?** Three is the floor; between-seed SD is poorly estimated at n=3. Cheapest check: E-0030 uses ≥4 (target 5) and reports the between-seed SD so a later ticket can decide if more are warranted.
2. **Does the reset→lift decay reflect the same mechanism across seeds, or different ones?** Not settled here; E-0030 reports the per-seed later-window decay profile (the 56/50/39/24% curve) so A can see whether decay is stable.
3. **Will a sim PoC transfer to the board?** Unknown and out of reach this iteration — the Pi is occupied by E-0029 and the directive forbids scheduling Pi jobs. A board transfer ticket for whichever PoC passes is deferred to a later D once the Pi frees.
4. **Net-heading vs per-step heading construction for C-0019.** The claim notes both are possible; E-0031 fixes the *per-step planar-heading* construction and the speed-matched control tests exactly that construction, so the result is unambiguous for one construction only.

## Ranked shortlist (most informative first)

1. **E-0030 — P-MIX seed-replication calibration (C-0017).** Cheapest experiment that can collapse or solidify the entire P-MIX reset-redirection line that C-0018/C-0019/C-0021/C-0022 rest on. Highest value per GPU-hour.
2. **E-0031 — factorized-reach PoC (C-0019).** Tests the leading solution with a speed-matched control that rules out the trivial motor-slowing explanation and directly targets the nominal-placement loss (0.74 → ≥0.95 vs BCall). Gated on E-0030.
3. **E-0032 — slot-position-penalty PoC (C-0021).** Tests whether removing the slot feature beats reweighting (β=0); distinct from the killed LUPI loss because its metric is behavioral. Gated on E-0030.

## Knowledge updates

No claim status changes at D (a discriminating test/PoC only queues; status moves at A, and only with reviewer endorsement). No new citations were located this session, so no `refs-jsonl`/`matrix-csv` additions. Concept diagrams for the three experiments follow.

```concept
%% E-0030 (C-0017): seed-variance calibration of the P-MIX reset redirection
flowchart LR
  S["training seeds k=1..K (changed)"] --> P["P-MIX head: 25% rho=0 expert, early-weighted"]
  S --> C["rho=1 matched control head"]
  P --> R[reset C_plan on init 35-49]
  C --> R
  P --> L[closed-loop named first lift, init 60-64]
  C --> L
  R --> D["across-seed mean + between-seed SD"]
  L --> D
```

```concept
%% E-0031 (C-0019): factorized pre-close reach PoC
flowchart LR
  X[pre-close state] --> H["planar heading label: rho=0 expert (changed)"]
  X --> M["motor profile: frozen BCall, same state"]
  H --> F[factorized head]
  M --> F
  F --> NL["unconditional named first lift (1A cell)"]
  F --> NP[nominal-A placement vs frozen BCall]
  F --> DISP[first-8 commanded displacement]
  SP["speed-matched direction-preserving control"] --> NL
```

```concept
%% E-0032 (C-0021): slot-position penalty PoC
flowchart LR
  D["BCall recipe + decorrelated (rho=0) data"] --> B0["beta=0 matched reweighting control"]
  D --> BP["head + slot-position penalty beta>0 (changed)"]
  B0 --> SW[two-prompt directed switch rate]
  BP --> SW
  B0 --> N[nominal placement]
  BP --> N
```

---

~~~prereg
# Preregistration — E-0030: P-MIX seed-replication calibration

**In plain words:** The one "motor-retaining mixture" head that gave us our best crossed-object name-switching result was trained once. We retrain the exact same recipe from several independent random seeds (and the matched slot-correlated control), and ask whether the reset-frame name advantage and the start-to-lift link reproduce, or whether they were a lucky single run. The answer decides whether the whole redirection line is worth building solutions on.

- Type: discriminative
- Target claims: C-0017 (seed variance inflates the P-MIX reset redirection and its start-to-lift link), C-0018 (the single-seed observation under test)
- Depends on: none
- Question (one sentence): Do independently re-fitted P-MIX heads reproduce the single-seed reset C_plan advantage and the closed-loop named-switch gain over the matched control, or do both shrink once training-seed variance is in the interval?

## Machine-readable predictions
```predictions
- claim: C-0017
  metric: acrossseed_closedloop_switch_gain_lb
  group: treatment
  direction: below
  threshold: 0.10
  why: "The seed-level 95% lower bound of the closed-loop named-switch gain (P-MIX minus rho=1 control). Falling below the original single-seed +0.10 lower bound means across-seed variability inflated C-0018 (supports C-0017); staying above reproduces it (refutes C-0017)."
- claim: C-0017
  metric: acrossseed_start_to_lift_assoc_lb
  group: treatment
  direction: below
  threshold: 0.0
  why: "Seed-level lower bound of the within-cell association P(named first lift | name-directed reset start) - P(named first lift | slotward start). A bound at/below 0 means the start-to-lift link does not reliably survive re-fitting (supports C-0017)."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0017 (seed variance inflates) | Across-seed mean switch gain shrinks toward the control; seed-level LB ≤ +0.10; large between-seed SD; start-to-lift association LB ≤ 0 | Across-seed mean gain LB > +0.10 with tight between-seed SD; reset C_plan advantage reproduced on every seed; start-to-lift association LB > 0 |

## Design
- Manipulated variable: training random seed (≥4 independent seeds, target 5), crossed with arm ∈ {P-MIX (25% rho=0 decorrelated expert stream, early-weighted — the exact E-0010 recipe: r1+r2+bcall_Ob data, same instructions, iterations, expert bank g348 init 20-29), rho=1 early-weighted matched control}.
- Controlled variables: data mass and total expert share, early-weight schedule, optimizer/iterations/tuning allowance, evaluation panels, bootstrap seed (20261201), action indices, episode-exit handling. Everything except the training seed and rho is held fixed between the two arms.
- Strongest simple baseline: rho=1 early-weighted head at identical data mass, weights, seeds and tuning (the slot-correlated matched control, so any gain is attributable to decorrelation, not to the extra expert data). Reference: frozen deployed BCall for nominal placement.
- Model / data (smallest that can answer the question): the 12M Object action head only (vision encoder frozen); reset panel init 35-49 (float plan scoring, no rollout); closed-loop panel a reduced crossed-cell set (6 tasks × 2 layouts × 2 names × 4 = 96 resets per seed-arm on fresh init 60-64) to keep rollout cost within budget.
- Seeds: ≥4 training seeds per arm (target 5); evaluation bootstrap resamples seeds (random effect) × 10 task clusters × resets, 20k draws, seed 20261201.
- Known-answer / sanity test: (a) a name-shuffled scorer (break the name→target map) must drive the directed-switch score to chance on every seed; (b) the rho=1 control must land in its known 0.00–0.06 prior band; (c) inject a synthetic +0.08 per-seed offset into the scoring stream and confirm the hierarchical estimator recovers it inside its CI.

## Metrics
- Primary (diagnostic): across-seed mean and seed-level 95% CI of the closed-loop named-switch gain (C_PMIX − C_control); between-seed SD of that gain; across-seed CI of the within-cell start-to-lift association.
- Secondary: per-seed reset C_plan on init 35-49 (both layouts); per-seed later-window decay profile (the 56/50/39/24% curve) to show whether decay is seed-stable; per-seed nominal placement vs frozen BCall.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Across-seed gain LB ≤ +0.10 AND between-seed SD large; start-to-lift assoc LB ≤ 0 | Single-seed C-0018 inflated by seed variance | Propose C-0017 → supported; C-0018 noted as seed-limited | A → then cancel E-0031/E-0032 if the redirection is the phantom they preserve |
| Across-seed gain LB > +0.10 with tight SD AND reset C_plan reproduced every seed | Redirection is a reproducible effect | Propose C-0017 → refuted; C-0018 corroborated across seeds | A → let E-0031/E-0032 proceed |
| Mixed (reset reproduces, closed-loop gain LB spans +0.10) | Partially seed-sensitive | C-0017 stays open; add seeds | A → decide per-PoC |

## Budget
- Max GPU-hours: 12
- Max wall-clock: 24 h

## Pseudocode
```
for seed in seeds[:>=4]:
    h_pmix[seed]  = train_object_head(recipe=E0010_pmix, rho=0_stream=0.25, early_weight=on, seed=seed)
    h_ctrl[seed]  = train_object_head(recipe=E0010_pmix, rho=1,            early_weight=on, seed=seed)
for seed, arm in product(seeds, {pmix,ctrl}):
    Cplan[seed,arm] = score_reset_plan(head, panel=init_35_49)                  # float, no rollout
    roll            = rollout_crossed(head, panel=init_60_64_reduced)           # sim
    C[seed,arm]     = named_switch_score(roll); assoc[seed,arm] = start_to_lift_assoc(roll)
gain = C[:,pmix] - C[:,ctrl]
report hierarchical_bootstrap(gain, assoc, levels=[seed, task_cluster, reset], n=20000, seed=20261201)
assert sanity_name_shuffle(score)==chance and in_band(C[:,ctrl],0.00,0.06) and recover_injected(0.08)
```
~~~

~~~prereg
# Preregistration — E-0031: factorized pre-close reach PoC (heading from rho=0 expert, motor from frozen BCall)

**In plain words:** Our best name-switching head reaches toward the named object but reaches too far/fast and stops placing objects reliably (placement fell from 1.0 to 0.74). This PoC splits each pre-close reach into two separately supervised parts — *where to go* (planar heading) from the decorrelated expert, *how to move* (speed, height, yaw, gripper) copied from the frozen deployed policy on the same state — and asks whether that recovers placement while still lifting the named object more often than a control that is merely slowed to the same speed.

- Type: poc
- Target claims: C-0019 (factorized-reach solution), supporting C-0003, C-0018, C-0006
- Depends on: E-0030 (do not spend training compute preserving the reset redirection until E-0030 shows it is not seed noise; if E-0030 refutes C-0017 the premise holds and this runs, if it supports C-0017 this ticket is cancelled at A)
- Question (one sentence): Against a post-clipping per-step planar-speed-matched, direction-preserving control, does factorizing heading (rho=0 expert) from motor profile (frozen BCall, same state) raise unconditional named first lifts in the hard swapped (1A) cell while restoring nominal placement and cutting the excess first-8 commanded displacement?

## Machine-readable predictions
```predictions
- claim: C-0019
  metric: named_first_lift_gain_1A
  group: treatment
  direction: above
  threshold: 0.10
  why: "Paired 1A named-first-lift rate of the factorized head minus the speed-matched control, counting all 1A episodes including no-lifts. A lower bound above +0.10 is the promised material gain; an upper bound below +0.10 excludes it."
- claim: C-0019
  metric: nominal_A_placement_diff_vs_bcall
  group: treatment
  direction: above
  threshold: -0.05
  why: "Nominal-A placement of the factorized head minus frozen BCall. Lower bound above -0.05 means nominal competence is retained (the thing the plain P-MIX mixture lost at 0.74 vs 1.00)."
- claim: C-0019
  metric: first8_commanded_displacement_mm
  group: treatment
  direction: below
  threshold: 290
  why: "First-8 commanded planar displacement. Falling from the mixture's ~362-403 mm to <=290 mm removes >=half the excess toward BCall's ~181-230 mm, confirming the motor profile is actually inherited from BCall."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0019 (factorization works) | 1A named-lift gain ≥ +0.10 over speed-matched control; nominal-A placement LB vs BCall > −0.05; first-8 displacement ≤290 mm; reset C_plan gate retained | Speed-matched control gains equally (trivial speed explanation), OR no gain over control, OR nominal placement not retained |

## Design
- Manipulated variable: supervision factorization — treatment supervises planar heading from the rho=0 decorrelated expert across the whole pre-close phase and the motor profile (planar speed/magnitude, z, yaw, gripper) from frozen BCall on the SAME state; control keeps the same heading but matches only post-clipping per-step planar speed (direction-preserving), isolating heading-source supervision from motor slowing.
- Controlled variables: heading source, frames, flow noise, speed targets, update count, tuning allowance, data mass, expert bank (g348), evaluation panel and bootstrap seed — identical between treatment and control.
- Strongest simple baseline: the post-clipping per-step planar-speed-matched, direction-preserving control (compute- and tuning-matched); plus frozen BCall as the nominal-placement reference.
- Model / data: 12M Object head (encoder frozen); 1A swapped-cell panel for the primary unconditional lift (all episodes incl. no-lifts); init 35-49 for the reset C_plan gate retention check.
- Seeds: ≥3 training seeds per arm; paired task-cluster bootstrap over 10 clusters, 20k, seed 20261201; missed lifts count as failures.
- Known-answer / sanity test: (a) frozen BCall replayed through the factorization pipeline with identity heading must reproduce BCall's own displacement and placement (pipeline adds no artifact); (b) plant a synthetic +0.12 named-lift effect in one arm's rollout labels and confirm the paired estimator recovers it.

## Metrics
- Primary: paired unconditional 1A named-first-lift difference (treatment − speed-matched control); nominal-A placement vs frozen BCall; first-8 commanded planar displacement.
- Secondary: reset C_plan on init 35-49; later-window toward-named decay; pooled C across layouts.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| 1A lift gain LB > +0.10 AND nominal LB > −0.05 AND displacement ≤290 mm AND reset gate held | Factorization works and is not a speed artifact | Propose C-0019 → supported | A → design board transfer when Pi frees |
| Speed-matched control gains equally | Gain is motor slowing, not heading factorization | Propose C-0019 → refuted (trivial explanation) | A → P |
| No gain over control, or nominal not retained | Factorization does not help / breaks placement | Propose C-0019 → refuted | A → P (or graveyard) |

## Budget
- Max GPU-hours: 12
- Max wall-clock: 24 h

## Pseudocode
```
for seed in seeds[:>=3]:
    h_fact[seed] = train(head=12M, heading_label=rho0_expert(whole_preclose),
                         motor_label=frozen_BCall(same_state), seed=seed)
    h_sm[seed]   = train(head=12M, heading_label=rho0_expert, motor=speed_match_perstep(dir_preserve), seed=seed)
for seed,arm in product(seeds,{fact,sm}):
    roll = rollout_1A(head, all_episodes=True)                 # sim, incl no-lifts
    lift[seed,arm]=named_first_lift(roll); place[seed,arm]=nominal_A(roll); disp[seed,arm]=first8_disp(roll)
    cplan[seed,arm]=score_reset_plan(head, init_35_49)
report paired_bootstrap(lift[:,fact]-lift[:,sm], place vs frozen_BCall, disp, clusters=10, n=20000, seed=20261201)
assert identity_heading_replay(frozen_BCall)~=BCall and recover_injected(0.12)
```
~~~

~~~prereg
# Preregistration — E-0032: slot-position-penalty PoC (behavioral switching vs matched reweighting)

**In plain words:** The policy follows the trained-slot shortcut instead of the object name. One fix is to add a training penalty that discourages the policy's commands from being predictable from the trained-slot position, rather than just re-weighting the decorrelated examples. This PoC asks whether that penalty actually makes the policy switch targets when the name changes — measured by its behavior under two prompts, not by a decoder — beating a reweighting-only control at the same data and tuning, without breaking normal placement.

- Type: poc
- Target claims: C-0021 (slot-position-penalty solution), supporting C-0003
- Depends on: E-0030 (same gating rationale as E-0031: do not spend training compute until the reset redirection is shown not to be seed noise)
- Question (one sentence): At matched data, weights, seeds and tuning, does a specified slot-position penalty (β>0) raise the behavioral two-prompt directed-switch rate over the β=0 decorrelated decision-frame-weighting control while retaining nominal placement?

## Machine-readable predictions
```predictions
- claim: C-0021
  metric: two_prompt_switch_gain_vs_beta0
  group: treatment
  direction: above
  threshold: 0.10
  why: "Directed two-prompt command-switch rate of the penalty head (β>0) minus the matched β=0 reweighting control. A lower bound above +0.10 shows the penalty beats reweighting (supports C-0021); an upper bound below +0.10 shows reweighting already suffices (refutes it)."
- claim: C-0021
  metric: nominal_placement_diff_vs_beta0
  group: treatment
  direction: above
  threshold: -0.05
  why: "Nominal placement of the penalty head minus the β=0 control. Lower bound above -0.05 means the penalty did not break placement or produce a name-blind policy."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0021 (penalty helps) | Two-prompt switch gain ≥ +0.10 over β=0 with nominal retained | β=0 matches it (reweighting suffices), OR policy becomes name-blind / nominal breaks (null) |

## Design
- Manipulated variable: slot-position penalty dose β ∈ {0 (matched decorrelated decision-frame-weighting control), β* (one specified, pre-chosen dose)}; the penalty discourages the action/hidden state from being linearly predictable toward the trained-slot position on decision frames.
- Controlled variables: training data, example weights, seeds, optimizer/iterations, tuning allowance, decoding (greedy/fixed-noise), evaluation panel and bootstrap seed — identical between β=0 and β*. Decoding is held fixed (adversarial decoding and geometric jitter are explicitly NOT bundled here — separate interventions per the claim note).
- Strongest simple baseline: the β=0 matched decorrelated-weighting head — this is the reweighting family (Group DRO arXiv:1911.08731, JTT arXiv:2107.09044) the penalty must beat by removing the feature rather than reweighting examples. Frozen BCall as nominal reference.
- Model / data: 12M Object head (encoder frozen); P-XINST two-prompt switch panel (same state, both names, factual command reproduced first); init 35-49/60-64 for nominal.
- Seeds: ≥3 training seeds per β; paired task-cluster bootstrap, 10 clusters, 20k, seed 20261201.
- Known-answer / sanity test: (a) a name-shuffled scorer must give chance switching for both β (no spurious switching); (b) a β set absurdly high must collapse to a name-blind / degenerate policy, confirming the penalty actually bites; (c) plant a synthetic +0.12 switch effect and confirm recovery.

## Metrics
- Primary: behavioral two-prompt directed-switch rate (β* − β=0), same-state paired; nominal placement (β* − β=0 and vs frozen BCall).
- Secondary: reset C_plan; whether switching is from genuine command reversal vs relative-rank selection (report both, since relative-rank selection would defeat the structural guarantee per the claim note).

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Switch gain LB > +0.10 over β=0 AND nominal LB > −0.05 | Penalty beats reweighting without breaking placement | Propose C-0021 → supported | A → design board transfer when Pi frees |
| β=0 matches (gain UB < +0.10) | Reweighting already suffices; penalty adds nothing | Propose C-0021 → refuted (trivial-baseline matches) | A → P |
| Name-blind or nominal breaks | Penalty at this dose degrades the policy | Propose C-0021 → refuted; park the dose | A → P |

## Budget
- Max GPU-hours: 12
- Max wall-clock: 24 h

## Pseudocode
```
for seed in seeds[:>=3]:
    h0[seed]  = train(head=12M, decorrelated_weighting=on, beta=0,     seed=seed)
    hb[seed]  = train(head=12M, decorrelated_weighting=on, beta=beta*, seed=seed)   # slot-position penalty
for seed,arm in product(seeds,{beta0,betaStar}):
    sw[seed,arm]   = two_prompt_switch(h, panel=P_XINST, fix_noise=True, reproduce_factual=True)
    place[seed,arm]= nominal_place(h); cplan[seed,arm]=score_reset_plan(h, init_35_49)
report paired_bootstrap(sw[:,betaStar]-sw[:,beta0], place diff, clusters=10, n=20000, seed=20261201)
assert name_shuffle(score)==chance and degenerate(beta=huge) and recover_injected(0.12)
```
~~~

---

~~~brief
**What changed.** We now have a concrete plan to test whether our best crossed-object name-switching result (one training run showing the policy begins toward the named object 82 times in 100 but only lifts it 32 times) is real or just a lucky seed, before we invest compute in fixes that assume it is real.
**Question.** Does the single-run "move the reach toward the named object" effect, and the two proposed fixes for it, survive proper controls?
**Result.** Three simulation experiments are queued. The first (E-0030) retrains the same recipe from several independent random seeds plus a matched control and folds seed-to-seed variation into the confidence interval. The second (E-0031) tests splitting each reach into "where to go" (from the decorrelated expert) and "how to move" (copied from the deployed policy), against a control that is only slowed to the same speed, aiming to restore reliable placement (which had dropped from 100% to 74%). The third (E-0032) tests a penalty that discourages the policy from using the trained-slot shortcut, against a plain re-weighting control.
**Why we think so.** Reasoning only so far; these are preregistered designs, not results. Each uses a control that rules out the cheapest non-explanation (seed luck, mere slowing, plain re-weighting).
**What would prove it wrong.** E-0030: if the across-seed advantage lower bound drops below the original +0.10, the first result was inflated by seed luck. E-0031/E-0032: if the matched control performs just as well, the fix adds nothing.
**Disagreements.** None yet — the other model reviews these at the design gate.
**Next.** Run E-0030 first (~12 GPU-hours, simulation only; the Pi is busy with the paraphrase job, so no board step). The two fix experiments are held until E-0030 confirms the effect is not seed noise.
~~~

---

Next stage: the three preregs enter the queue. E-0030 is the cheapest test of the uncertainty the whole thread rests on (is the P-MIX reset redirection real or seed noise); E-0031/E-0032 are gated behind it. There is no new idea work worth more than waiting for E-0030's result, so I vote to analyze when it returns. I propose raising this thread to high priority because E-0030 can cheaply confirm-or-collapse a line that three downstream claims (C-0019, C-0021, C-0022) build on.

```vote
next: A
focus: [C-0017]
reason: "Queue E-0030, which retrains the best crossed-object name-switching recipe across several seeds to test whether its reset redirection is real or seed luck (C-0017); then analyze its result. Two fix PoCs (E-0031 factorized reach C-0019, E-0032 slot-position penalty C-0021) are queued but held behind E-0030."
est_cost_gpu_h: 12
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```