I reviewed the three diagnostics for C-0043, the hypothesis that the deployed BCall student inherited its sensitivity to perturbed starting poses from its π0.5 teacher. [OBS:knowledge/claims.jsonl] The matched-state command comparison and the paired nominal-versus-perturbed rollouts are worth retaining. [INFER] The main flaw is that the proposed decision rules treat similar commands as evidence of causal inheritance and a clean opening command as evidence against later pose-induced failure. [INFER]

## Fatal flaws

1. **Command agreement cannot establish inheritance.** Proposal 1 calls a near-zero increase in teacher–student action divergence, combined with teacher under-correction, decisive. The divergence can stay constant even when the models issue substantially different commands on both starts, and a scene average can hide opposing changes. Even close agreement on the same error is compatible with both models responding independently to the same difficult geometry. Proposal 3 repeats the causal overreach by treating training coverage as proof of inheritance and missing coverage as proof of the coverage mechanism. Check absolute agreement and the signed error on each pair, then trace the original teacher labels, checkpoint and sampling records where available. Without evidence that connects the error to the supervision BCall actually received, the result supports a shared behavioral signature. [INFER]

2. **The decision rules overinterpret an opening-command probe.** The candidate treats a clean first chunk as evidence for C-0040, the hypothesis that intrinsically hard scenes explain the deficit. A pose perturbation can instead affect a later replan, arm clearance or the time available to complete placement. The ledger calls for repeated nominal and perturbed rollouts with failure stages recorded to distinguish these explanations. Proposal 2 should therefore have independent diagnostic value even when Proposal 1 finds no opening error. The prediction table also gives the same readouts for C-0039 (limited training coverage of starting poses) and C-0044 (limited student capacity or encoder precision), so the claimed four-way discrimination fails. [INFER] [OBS:knowledge/claims.jsonl]

## Evidence problems

- The queue describes `g360`, the planned π0.5 simulation on the 210 Spatial cells, at a native five-action execution window and zero delay. It does not establish that results, reset snapshots or multiple perturbed-start repeats are available. The existing `g338` BCall float simulation used a fixed two-control-step delay. The documented `g357` and `g361` runs concern crossed-object instruction tests and establish prior tooling use, not Robot-init replay readiness. Confirm the available artifacts, actual reset states and execution settings before counting them as reusable. [OBS:context/selection_line_queue.md]
- The charter’s 89.5% teacher headline is for the mixed 210-cell Spatial panel. Using it as a known answer for the 30 matched nominal starts can turn genuine task difficulty into a harness rejection. The literature matrix likewise describes the roughly 95%-to-below-30% range in a joint summary of camera and robot-start sensitivity. It does not establish the candidate’s Robot-init-only attribution or show that BCall’s realized training distribution excludes these poses. The bibliography entry is present, and I found no basis to suspect fabrication. [OBS:CHARTER.md] [OBS:knowledge/literature/matrix.csv] [OBS:knowledge/literature/refs.jsonl] [INFER]

## Fixable weaknesses and clarity

- Verify that each reset pair changes only the robot start, and check that opposite-sided offsets actually exist. Compare the same executable control interval in common units and coordinates, and document each model’s observation history and noise handling. Define the signed error and agreement tolerance before examining results. Use synthetic commands with known direction and magnitude to test the metric, and use within-model replay to check the harness. A competent nominal policy may need several decisions to reach grasp range. [INFER]
- Match repeats on both sides of the teacher rollout comparison or report the existing perturbed episodes as a single-run screen. Give the paired success difference, discordant counts and uncertainty alongside the manipulation stage at failure. Label the GPU-hour figures as planning estimates until a timed pilot establishes the cost. Explain that BCall has a 12-million-parameter action head and a separate 9.5-million-parameter vision encoder, and spell out the five- and eight-action execution windows wherever the comparison depends on them. [INFER] [OBS:CHARTER.md] [OBS:context/selection_line_queue.md]

## Unique value

Keep the split between **whether the teacher loses success when only the starting pose changes** and **whether both policies issue the same signed error from the same physical state**. The records check can establish whether the comparison is feasible, and reusing the parent thread’s student panel avoids duplicate runs. A repeatable teacher–student discrepancy would help the parent thread prioritize student-side explanations. A repeatable shared error would identify trajectories and training labels worth auditing. [INFER]

```verdict
fatal:
  - "Matched commands and training coverage cannot establish causal inheritance from teacher supervision."
  - "The opening-command decision rule cannot identify shared task difficulty or exclude later pose-induced failure."
fabrication_suspected: []
unique_value:
  - "Pair teacher rollouts by scene to measure the effect of restoring the nominal start."
  - "Compare signed teacher and student command errors on verified common reset states."
  - "Check training-label provenance and reuse the parent thread's student panel."
```