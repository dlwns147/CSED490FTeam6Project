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
