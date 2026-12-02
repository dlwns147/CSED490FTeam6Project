For each bge-base error item in the 360-item set where the role-reversed command is present among the ten candidates, determine whether the top-1 prediction is that role-reversed command. Report count / eligible_errors with 95% Wilson interval. Items where neither reversed-role command appears among the ten candidates are excluded from this count and reported separately.

**Object-phrase pattern (C-0033):**

For each bge-base error item, record the object noun phrase in the paraphrase and the object noun phrase in the top-1 predicted command. Flag items where the predicted command's object phrase belongs to a different lexical family than the paraphrase object phrase. Tabulate recurring patterns. This tabulation selects cases for matched-wording-edit comparisons in a future stage; it does not establish C-0033 by itself.

## Predictions

```yaml
predictions:
  - claim: C-0032
    metric: paired_held_out_accuracy_gain
    group: 120_test_items
    direction: interpret
    threshold: 0.0
    why: >
      95% CI lower bound > 0: the embedding contains the distinction; a better scoring rule recovers it, supporting
      C-0032. 95% CI upper bound ≤ 0.05: this scoring rule cannot recover it; bounds C-0032 for this readout only —
      does not exclude a different rule or a different encoder. Ambiguous CI: inconclusive.
  - claim: C-0034
    metric: inverse_choice_rate
    group: bge_error_items_with_role_reversal_candidate
    direction: ">"
    threshold: 0.1
    why: >
      Chance level for 10 candidates is 0.10; a rate consistently above this with tight CI is consistent with
      systematic role inversion and motivates controlled role-reversal-pair experiments. This triage cannot
      establish C-0034 on its own.
  - claim: C-0033
    metric: object_phrase_mismatch_count
    group: bge_error_items
    direction: interpret
    threshold: null
    why: >
      A high count relative to total errors motivates matched-wording-edit tests. This triage selects cases;
      it cannot diagnose C-0033 alone.
  - control: reproduce_original_accuracy
    metric: bge_exact_command_accuracy
    group: 120_test_items
    direction: "="
    threshold: 0.79
    tolerance: 0.01
    why: Confirms embeddings and item IDs correctly match E-0018 before testing alternatives.
```

## Execution procedure

1. Run all pre-run checks; halt on failure.
2. Reproduce original bge-base accuracy on 120-test items (control).
3. Compute per-task mean-centred cosine scores; evaluate on 120 test items; compute paired change.
4. Fit leave-task-out logistic scorer on 240-train; evaluate on 120 test; compute paired change.
5. For each bge-base error item (T03-verified records only): determine whether top-1 is the role-reversed command; tabulate object-phrase mismatches.
6. Report all metrics; flag T03-unverified items.
~~~

---

~~~prereg
# Preregistration — Image-assisted reader panel on ambiguous subset (E-0026)

**Experiment type:** diagnostic
**Thread:** T02
**Target claims:** C-0031 (scene resolves ambiguous reference), C-0035 (omission persists with clear scene)
**Depends on:** E-0024 (eligibility uses per-item outcome labels from E-0024)
**Estimated GPU-h:** ≤ 3
**Board-hours:** 0
**Maximum wall-clock time:** 6 h after E-0024 completes

## Eligibility and sampling

**Eligible items:** items classified Item-MK in E-0024 — all R readers marked ≥ 2 compatible commands and the key was in every reader's compatible set — AND a rendered scene image is confirmed available (see image check below).

Items that would qualify under a two-of-three rule but not unanimity are reported as "borderline" and treated as Item-X in the main analysis; they may be reviewed in a sensitivity check.

**Image availability check:** before assigning any readers, attempt to render the matching scene for each eligible item using the two-camera g345b dump procedure (identical to the Object study). Record eligible count, scenes-rendered count, scenes-unavailable count, and reason. If fewer than 10 scenes can be rendered, halt and return the image question to S1.

**Scene quality check:** an independent reviewer (not any E-0024 or E-0026 reader) confirms each rendered scene clearly shows the objects and landmarks needed to evaluate both the key and the competing alternatives identified in E-0024. Failed images are excluded and replaced from the eligible set if any remain; otherwise marked inconclusive and excluded from the paired analysis (reported separately with count).

**Sampling:** if eligible items with confirmed scenes > 120, sample exactly 120 items stratified by base task (proportional to task frequency in the eligible set) and by bge-base error status (maintain the same error/correct ratio), seed 20261202. Report: eligible count, scenes-rendered, scenes-excluded, sampled count, sampled error fraction.

## Reader assignment

No reader from E-0024 is reused. Fresh instances of R1/R2/R3 (same model families, same system prompt) are called with no memory of E-0024 judgments.

**Conditions (balanced):** for each sampled item, assign 3 fresh readers to text-only and 3 fresh readers to text+image. Counterbalance so each model family appears in both conditions across items (not nested by family). No reader sees an item in both conditions.

**Additional instruction for text+image readers who shift to unique-key:** "For each command you removed from your compatible list after seeing the image, name the specific visible object, landmark, or relationship in the image that rules it out."

## Controls (disjoint from the sampled items)

1. **Clear-text invariance control (10 items from E-0024's Item-U set):** items E-0024 classified as text-unique. Assign 3 fresh text-only readers. Expected: Item-U rate ≥ 0.70. A drop below 0.70 indicates fresh-reader regression that would inflate the apparent image benefit; report the magnitude of any drop alongside the main result.

2. **Planted scene-resolution control (5 synthetic items):** text-ambiguous items (two commands compatible) whose rendered scene contains only one valid referent for the described object. Expected: text-only arm multi-compat; image arm Item-U rate ≥ 0.80. Failure indicates the image arm cannot resolve when the scene warrants it; halt and return to S1.

3. **Planted scene-preservation control (5 synthetic items):** text-ambiguous items whose rendered scene contains valid referents for both commands. Expected: both arms show multi-compat (Item-MK rate ≥ 0.80 in both). Failure indicates the image arm is forcing resolution where none exists; halt and return to S1.

## Metrics

**Primary:**
- U_fresh_text = count(Item-U in fresh text-only arm) / sampled count
- U_image = count(Item-U in text+image arm) / sampled count
- Δ = U_image − U_fresh_text, with 95% bootstrap CI clustered by base task (10k draws, seed 20261202)

**Secondary:**
- Residual multi-compat rate in image arm: count(Item-MK in image arm) / sampled count
- Fraction of image-arm shifts to unique-key where all 3 readers name the same resolving scene fact
- Fraction of image-arm persistent-MK items where all 3 readers independently identify valid referents for ≥ 2 interpretations
- Report all counts relative to both the sampled denominator and the full 360-item denominator so coverage is visible

## Predictions

```yaml
predictions:
  - claim: C-0031
    metric: delta_U_image_minus_U_fresh_text
    group: sampled_eligible_items
    direction: ">"
    threshold: 0.0
    why: >
      C-0031 predicts scene information resolves references. A positive paired difference with 95% CI lower bound > 0
      is consistent with C-0031; a near-zero or negative difference weakens it on the tested items.
  - claim: C-0031
    metric: fraction_resolvers_name_same_fact
    group: image_arm_items_shifting_to_unique_key
    direction: ">"
    threshold: 0.70
    why: >
      Resolution is only scene-grounded if independent readers name the same visible feature. Coincidental
      agreement without a named fact is insufficient to support C-0031 on those items.
  - claim: C-0035
    metric: residual_multi_compat_rate_image_arm
    group: sampled_eligible_items
    direction: ">"
    threshold: 0.20
    why: >
      C-0035 predicts some items remain ambiguous even with a clear scene; a substantial persistent multi-compat
      rate is consistent with omission.
  - claim: C-0035
    metric: fraction_with_dual_verified_referents
    group: image_arm_persistent_MK_items
    direction: ">"
    threshold: 0.70
    why: >
      Persistent ambiguity counts as evidence for C-0035 only when readers independently identify a valid referent
      for each surviving interpretation. Unclear images or unsupported disagreement are inconclusive.
  - control: clear_text_invariance
    metric: Item_U_rate
    group: invariance_10_control
    direction: ">"
    threshold: 0.70
    why: Fresh readers should still resolve items E-0024 classified as text-unique; a large drop inflates apparent image benefit.
  - control: planted_resolution
    metric: Item_U_rate_image_arm
    group: planted_resolution_5
    direction: ">"
    threshold: 0.80
    why: Protocol check; failure halts analysis.
  - control: planted_preservation
    metric: Item_MK_rate_both_arms
    group: planted_preservation_5
    direction: ">"
    threshold: 0.80
    why: Protocol check; failure halts analysis.
```

## Execution procedure

1. Load E-0024 outcome labels; extract Item-MK items.
2. Attempt scene rendering; run quality check; record all counts. Halt if < 10 renderable items.
3. Sample up to 120 items (stratified).
4. Build control items (10 invariance from E-0024 Item-U; 5 synthetic resolution; 5 synthetic preservation).
5. Assign fresh readers to conditions (balanced across families and items). Verify no E-0024 reader reused.
6. Run readers. Verify forced-choice lock. Collect justifications and resolving-fact identifications.
7. Compute all metrics with bootstrap CIs. Run controls first; halt on control failure.
8. Report eligible, sampled, excluded, and evaluated counts against the full 360-item denominator.
~~~

---

```vote
next: S3
focus: [C-0031, C-0035]
reason: "Sharpen the mechanistic predictions of scene-dependent reference (C-0031) and omission persistence (C-0035) — the two hypotheses E-0026 will adjudicate — so their falsification conditions are precise before the reader panel results arrive, while E-0024 and E-0025 run in the queue."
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

<!-- rloop: format repair -->
~~~brief
**What changed.** We identified that E-0026 (image-assisted reader panel) should focus on C-0031 and C-0035 — the two mechanistic hypotheses about scene-dependent reference and persistent omission — rather than the broader embedding-scoring angle, to yield sharper falsification conditions before reader results arrive.

**Question.** Which of the competing mechanisms (scene-dependent reference resolution vs. persistent omission despite clear scenes) better explains the residual errors in paraphrase-to-command mapping, and what controlled experiments would distinguish them?

**Result.** A preregistered image-assisted reader panel (E-0026) on ambiguous items with rendered 3D scenes, comparing text-only vs. text+image readers across fresh model instances, designed to measure whether scene information resolves reference ambiguity (supports C-0031) or whether ambiguity persists despite visual clarity (supports C-0035).

**Why we think so.** The embedded predictions (C-0032, C-0034, C-0033) motivated case selection but were insufficient to isolate mechanism. E-0026 adds a direct manipulation — scene visibility — with strong controls: invariance checks on text-unique items, planted resolution and preservation items, and requirement that readers name the same scene fact to count as resolution. This reduces confounding from reader disagreement or image quality issues.

**What would prove it wrong.** (1) If fresh text-only readers drop below 0.70 on previously-confirmed text-unique items, the reader panel itself regresses. (2) If planted controls fail (resolution control < 0.80 image-arm unique-key rate, or preservation control < 0.80 multi-compat in both arms), the protocol cannot resolve ambiguity by design. (3) If both C-0031 and C-0035 show weak evidence (Δ ≤ 0.0 or residual multi-compat < 0.20), neither mechanism is supported and we return to S1.

**Disagreements.** None — the vote is unanimous on E-0026 design and the C-0031/C-0035 focus.

**Next.** Execute E-0026 (estimated ≤ 3 GPU-h, ≤ 6 wall-clock h after E-0024 completes) to test whether scene information resolves reference ambiguity. Sharpen mechanistic predictions of C-0031 and C-0035 in parallel (0 GPU-h, S3 work) so falsification thresholds are precise before results arrive.
~~~
