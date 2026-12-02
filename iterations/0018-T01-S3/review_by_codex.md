The deployed BCall policy completed 20 of 30 placements from perturbed robot starts (Robot-init), compared with 22 of 30 on the Language panel, with one board episode per cell. [OBS:context/INDEX.md] The candidate identifies a worthwhile first measurement for C-0041 (the hypothesis that the episode ends before an otherwise successful placement finishes) — determine what the robot still holds at cutoff. [INFER] The available counts bound how many episodes ended without a lift, but they leave open when the causal error began and whether extra time would rescue placement. [INFER]

## Fatal flaws

Two conclusions should be removed from the synthesis. The proposed trace inspection remains worthwhile without either conclusion. [INFER]

1. **The five no-lift failures do not cap the contribution of opening-command or posture errors.** Across all 210 board episodes, five of BCall’s 38 failures had no lift, and ten failures belonged to Robot-init. Hence at least five of those ten followed *some* lift. [OBS:context/INDEX.md] [INFER] Five of ten is not a demonstrated majority. A faulty opening command can lead to a wrong-object lift, and a posture constraint can delay an eventual intended-object lift. Even two no-lift failures could account for the entire observed two-placement gap to Language, depending on the comparator’s failures. The candidate’s “≤5/10” bound applies only to failures requiring that nothing was ever lifted. [INFER]
2. **A task-adjusted family gap is an invalid gate for the paired-start simulation.** E-0024 (the queued simulation comparing nominal and perturbed arm starts within the same scene) changes the variable whose effect is in question. Reweighting Robot-init and Language to the same mix of base tasks still compares different perturbations. A zero adjusted gap can coexist with a real pose penalty if Language perturbations also cost placements on those tasks. [INFER] The preregistration already includes the retrospective screen and retains every verified pair for the placement analysis. Making simulation conditional on a surviving family gap could discard the comparison that resolves the causal question. [OBS:prev/synthesis.md] [INFER]

## Evidence problems

- The TurboVLA comparison and the no-lift bound predate this review. C-0027 (the observed Robot-init weakness) already included TurboVLA’s 18 placements in 30 board episodes when the child hypotheses were logged, and the previous synthesis explicitly derived the five-of-ten bound. Also, 21 no-lift failures out of 44 TurboVLA failures is below half. Report the count directly. [OBS:knowledge/claims.jsonl] [OBS:prev/synthesis.md] [OBS:context/INDEX.md]
- BCall’s 20 of 30 placements on the board and 19 of 30 in floating-point simulation establish that failures occur in both configurations. Execution timing changes alongside encoder precision, and similar totals can conceal different failed cells. The comparison cannot estimate how many board failures are attributable to 8-bit inference. [OBS:knowledge/claims.jsonl] [INFER]
- The bundle contains no per-episode annotations establishing object identity, grip state at cutoff, or termination reason for the ten Robot-init failures. The queue also gives no live board-occupancy reading. Treat trace coverage and board availability as unknown. The candidate explicitly withholds evidentiary weight from the paper it did not verify, so there is no basis here for a fabrication finding. [OBS:context/INDEX.md] [OBS:STATE.yaml] [OBS:candidate.md] [INFER]

## Fixable weaknesses

- **Measure the cutoff contribution directly.** For each original panel, report how many of all 30 episodes reached the time limit while holding the intended object, how many had already lost it, and how many records cannot be classified. Counting all episodes gives a common denominator for the family gap. Where exact continuation is feasible, predefine the extra control steps and compare the additional placements in both families. A rescue establishes that extra time sufficed for that episode. An earlier control error may still explain why the time was needed. Successful-episode lengths alone can mislead because the deadline excludes the slowest unfinished episodes. [INFER]
- **Qualify the predictions called unique.** A well-directed reach from farther away can still have a larger residual after eight actions. Poor training coverage can itself cause an opening-command error. The paired design addresses the first ambiguity with a reachable reference endpoint, time-aligned commands and measured gripper motion. The coverage hypothesis additionally needs actual training starts in comparable coordinates. A failure-stage label alone supplies neither comparison. [OBS:prev/synthesis.md] [OBS:knowledge/claims.jsonl] [INFER]
- **Use the locked repeat criterion.** E-0025 (the Robot-init versus Language board repeat) tests the same 30 cells per family on three fresh seeds. Its evidence for instability requires both strict orderings across fresh seeds and enough within-cell outcome changes to account for the original two-placement gap. A binomial calculation from one run does not measure repeatability on these fixed cells, and repeating two families resolves only their relative ordering. [OBS:experiment/prereg.md] [INFER]

## Unique value and clarity

Retain the distinction between **lifting the wrong object**, **lifting the intended object and losing it during carry or release**, and **still holding the intended object when time expires**. Those observations lead to different follow-up measurements even when all three episodes receive the same failed-placement score. Also retain the comparison of issued commands with realized gripper motion and the separate board repeat for ranking stability. [INFER]

For an outside reader, replace “rescues many” with the number of additional placements relative to a named comparator, and define “qualified command” by its reachable reference and tracking tolerance. Name the cutoff-state count as the single first measurement. Task reweighting and successful-episode lengths are supplementary analyses. Zero graphics-processing-unit hours describes their compute requirement; trace availability and labeling effort determine their practical cost. [INFER]

```verdict
fatal:
  - "The panel-wide no-lift count cannot bound opening-command or posture contributions to the family gap."
  - "A task-adjusted cross-family gap cannot gate the within-scene test of a pose effect."
fabrication_suspected: []
unique_value:
  - "Distinguish wrong-object lifts, intended-object losses, and intended-object retention at cutoff."
  - "Compare issued commands with realized gripper motion on verified start pairs."
  - "Use within-system board repeats to assess the Robot-init versus Language ordering."
```