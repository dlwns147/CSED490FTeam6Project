## Bottom line

- **g325:** correctly invalidated; it provides no evidence.
- **g326:** correctly labelled non-informative by its registered rule. It supports only: *under a cold-start, synchronous-E8, 40-step continuation, the student finishes an unchanged placement but does not accommodate an 8 cm destination move*. It does **not** establish that the student “committed earlier,” nor yet a student-specific deficit relative to π0.5.
- **Follow-up:** **REVISE**, not accept as written. Use native execution protocols, preserve controller/history state, reject geometrically invalid interventions, and make moved-world success—not endpoint \(R\)—primary.
- **Q-Pi38 Object:** strongly says the board is not the cause. The source-side failure is largely teacher-bounded, but not completely: π0.5’s 5/30 target lifts leave weak student headroom over the students’ 0/30.
- **Method:** conditionally pursue a compact **causal destination-relative flow head**, trained on paired destination interventions and tested against equal-data counterfactual BC and π0.5.

## 1. P-DID-CARRY audit

**Observation.** The g325 autoreset bug replaced the terminal object pose with the reset pose precisely when a branch terminated. Discarding all g325 numbers was mandatory. The g326 repair is credible: it stops on termination, retains the pre-reset pose, and the two reported probes agree closely with ordinary continuations.

In g326, the student succeeds in 95–100% of unchanged branches but 0% of moved-destination branches, with \(R\approx-4\) to \(-6\) mm. Thus, within that assay, the plate move affects behaviour and the bowl does not move toward the new plate. But π0.5’s \(R\) CI includes zero in both strata, so the registered teacher comparison fails.

**Research Gap.** Three protocol ambiguities remain:

1. **Non-native replanning:** π0.5 was changed from native synchronous E5 to synchronous E8; the student was changed from native asynchronous E8/d2 to synchronous E8. The change is especially damaging to the slower teacher.
2. **History/controller reset:** if the clone discards queued actions, observation history, temporal caches, or replan phase, failure can be a cold-start/layout-prior effect. More importantly, a reset policy cannot demonstrate that its target was “fixed earlier.”
3. **Geometry:** the original criterion only required the bowl to be within 12 cm of the plate. An 8 cm perpendicular teleport can place the plate under or against the bowl, gripper, arm, or another object. No reported clearance/contact audit excludes a mechanical failure.

**Hypothesis.** The defensible hypothesis is narrower: *under native closed-loop execution from a physically valid late-carry state, π0.5 accommodates a moved destination more often than the student.*

The present claim “the target was fixed earlier” is unsupported. At most, g326 shows **no redirection within the artificial 40-step continuation**.

**Falsification.** Preserve policy/controller state and use a long enough native continuation. A student-specific destination deficit is supported only if π0.5 demonstrably solves the moved world and the student does not. If π0.5 also fails, the assay remains teacher-bounded; if both recover, g326 was a protocol artifact.

**Minimal PoC.** The revised long-horizon experiment below.

**Why not heuristic / incremental.** Extending the same synchronous-E8 run merely removes the timeout while retaining the more serious controller-state and geometry confounds. It cannot rescue the “fixed earlier” interpretation.

**Closest prior work.** The mechanistic question is motivated by methods that explicitly update object relations: FOCI represents interaction skills as relative object–object \(SE(3)\) motion, while Persistent Object Tokenization maintains role-indexed 3D object state for closed-loop action generation ([FOCI](https://arxiv.org/abs/2609.08743), [POT](https://arxiv.org/abs/2607.18016)).

## 2. Follow-up ruling: REVISE

**Observation.** Forty steps are sufficient for the student but not π0.5. Therefore the current endpoint difference confounds destination tracking with completion speed.

**Research Gap.** A fair outcome test must establish whether each deployed policy eventually places relative to the *current* destination, while retaining its own controller semantics.

**Hypothesis.** With enough time and native replanning, π0.5 will succeed after the plate move; the student will continue placing near the original destination.

**Falsification — exact revised protocol.**

- Reuse the 36 fixed g326 physical snapshots, with a deterministic validity filter applied before any policy outcome is observed.
- At the first **native policy-query boundary** satisfying the carry condition, save the environment, success evaluator, RNG, queued-action/replan phase, and any observation/action history or cache.
  - Student: native async E8, d2, NFE4.
  - π0.5: native sync E5, d0.
- If inspection shows a network consumes no history, document that; otherwise serialize and clone it. Do not cold-start one policy while preserving the other.
- Create d0, d1, and placebo branches. After moving the plate and calling simulator forward:
  - reject a snapshot if the plate has any new contact or penetration with the carried bowl, gripper, arm, or another object;
  - reject it if the plate leaves the valid tabletop/reachable region;
  - require the moved goal predicate to reference the plate’s actual new pose;
  - choose the seeded sign first, the opposite sign only if the first is geometrically invalid; discard if neither is valid.
- Run until task termination or 160 environment steps. Disable autoreset and retain the final pre-reset pose.
- Pair stochastic noise across d0/d1/placebo within a policy where controllable.
- **Primary readout:** success in d1 by 160 steps.
- Secondary: d0/placebo success, time to success, final bowl distance to the current and original plate positions, and terminal \(R\). The old \(R\) rule becomes secondary; changing the horizon changes its estimand, so it must not be reused as the primary confirmatory rule.

Pre-registered decision rule, separately in both prefix strata:

1. Informative only if \(n\ge15\), both policies have d0 success ≥70%, π0.5 has d1 success ≥50%, and each policy’s placebo-vs-d0 success difference is at most 10 points.
2. **Supported:** π0.5 minus student d1 success is at least 25 points and its task-cluster-bootstrap 95% CI lower bound is \(>0\), in both strata.
3. **Refuted:** both strata are informative and each 95% CI for student minus π0.5 lies wholly within ±10 points.
4. Otherwise **inconclusive**.

Even a supported result establishes a late closed-loop recovery deficit, not when the student first fixed its target. That stronger temporal claim would require interventions at several pre-registered carry phases.

**Minimal PoC.** At most \(36\times3\times2=216\) continuations, each capped at 160 steps.

**Why not heuristic / incremental.** Native protocols make this a policy-level test, not a manually standardized servo test. Success in the moved world directly measures the desired capability; endpoint displacement alone can reward motion that never completes the task.

## 3. Q-Pi38 Object audit

**Observation.** Across Object language, appearance, and swap, board and sim BCall have identical aggregate success and agree on 88/90 individual cells. Only two cells are discordant, one in each direction. That is strong replication, although not formal equivalence because no margin was registered.

On Object swaps:

- board BCall, sim BCall, and dagger2: 0/30 target lifts;
- π0.5: 5/30 target lifts and 4/30 successes.

Thus the board contributes no visible deficit. The error is source-side for these student policies, but π0.5 supplies the correct source behaviour only rarely.

**Research Gap.** Does 0% versus 17% mean a student-specific binding failure or inadequate teacher supervision?

**Hypothesis.** The dominant limitation is teacher/data bounded: π0.5 itself usually follows the familiar layout rather than the swapped source. A smaller residual distillation gap may remain because the student loses π0.5’s five correct pickups.

**Falsification.** A strong claim of a student-specific source deficit would require π0.5 to lift the target reliably on the same cells—well above 50%—and the student to remain near zero. These results fail that prerequisite.

**Minimal PoC.** No additional Object run is justified now. Treat π0.5’s 5/30 as weak headroom, not a sufficient training target. If source binding is revisited, use contact-certified committed grasps and a non-teacher grounding source.

**Why not heuristic / incremental.** Quantization fixes, more board tuning, or ordinary π0.5 BC cannot supply source-binding behaviour absent from most teacher trajectories.

**Closest prior work / baseline.** LIBERO-PRO was designed specifically to expose memorized scene/layout execution under object and initial-state changes, matching this failure mode ([LIBERO-PRO](https://arxiv.org/abs/2510.03827)). The proper baseline remains π0.5 on identical cells, not another student trained from the same weak teacher labels.

## 4. One method: Causal Destination-Relative Flow

This method should be attempted only if the revised carry assay establishes usable π0.5 headroom.

**Observation.** Spatial swaps show the student usually obtains the right bowl but fails at placement. Ordinary BC has no requirement that its action change causally when only the destination moves.

**Research Gap.** A compact policy needs a live, action-relevant destination representation—not merely another global visual embedding—and training must identify the derivative of action with respect to destination position.

**Hypothesis.** A **Causal Destination-Relative Flow (CDRF)** head will re-aim because its flow is conditioned on the currently observed carried-object–destination relation and is trained on paired destination interventions.

Architecture and loss:

- Use the existing spatial encoder map. An instruction-conditioned destination query produces a destination token and estimated destination position in robot coordinates.
- Condition the 12M flow head on
  \[
  e_t=\hat p_{\text{destination},t}-p_{\text{hand},t},
  \]
  re-estimated at every native replan. Late in carry, the hand is a deployable proxy for the rigidly held object.
- Predict the translational action trajectory in the current destination-relative frame, then express it in the normal robot action coordinates. Gripper/orientation outputs retain the existing representation.
- Train with ordinary flow/action loss plus:
  - auxiliary destination-position supervision from simulator poses during training only;
  - a paired causal loss using the same physical carry state rendered with d0 and a translated destination:
    \[
    L_\Delta=\left\|
      [\hat a(d1)-\hat a(d0)]_{xy}
      -[a_{\pi}(d1)-a_{\pi}(d0)]_{xy}
    \right\|_1 .
    \]
  The same flow noise is used across each pair.
- Keep the deployed action head at 12M parameters by reallocating existing hidden capacity; no detector, simulator pose, or teacher is used at inference.

This leaves source selection unchanged and targets only the destination-side failure.

**Falsification — cheapest decisive PoC.**

Prerequisite: the revised assay must give π0.5 d1 success ≥50% and a positive teacher–student gap.

Training data:

- 40 fresh, geometry-valid carry snapshots: 10 tasks × 4, balanced across π0.5/student prefix strata.
- At each snapshot, collect π0.5 native continuations for d0 and two seeded destination translations, with direction continuous and magnitude sampled in 4–8 cm; terminate or cap at 160.
- Two student arms start from the same BCall checkpoint and receive exactly the same frames, actions, teacher calls, iterations, seeds, and parameter budget:
  - **CDRF:** relational representation plus \(L_\Delta\);
  - **CF-BC:** ordinary monolithic flow BC on the identical counterfactual data, without relational coding or paired loss.
- π0.5 is evaluated as the teacher reference.

Evaluation:

- 40 fresh held-out snapshots, balanced across strata, with unseen seeded 8 cm directions.
- Each arm and π0.5 runs d0 and d1 under its native protocol to termination/160.
- Task-cluster bootstrap, 20k draws, seed 20261201.

Pre-registered pass rule:

1. π0.5 d1 success ≥50%.
2. Pooled CDRF − CF-BC d1 success ≥20 points with 95% CI lower bound \(>0\), with a positive point estimate in each prefix stratum.
3. CDRF closes at least 50% of the point-estimate CF-BC→π0.5 d1 gap.
4. CDRF loses at most one d0 success relative to CF-BC.
5. Its final distance to the moved destination is at least 3 cm smaller than CF-BC, with the paired 95% CI upper bound \(<0\).

If CF-BC matches CDRF, credit the counterfactual data rather than the method. If CDRF improves the probe but not later LIBERO-PRO Spatial swap evaluation, claim only intervention recovery—not a benchmark fix. After a sim pass, require head size ≤12M, median Pi decision time no more than 5 ms above BCall, and no more than a five-point increase in two-step decisions.

**Minimal PoC.** 120 teacher training continuations, two compact-head trainings, and 240 evaluation continuations. Only a passing arm proceeds to the 30-cell LIBERO-PRO Spatial swap and board timing check.

**Why not heuristic / incremental.**

- Shorter chunks, action blending, or a proportional “move toward plate” controller are inference heuristics and do not learn which object is the destination.
- More nominal BC/DAgger supplies no paired evidence that moving only the destination should alter the action.
- A deployment-time pose oracle would evade the perception problem and would not be a Pi-deployable RGB policy.
- Equal-data CF-BC directly tests whether the gain is merely from new intervention data.

**Closest 2025–2026 work / proper baseline.** FOCI is closest in representing manipulation through relative object–object motion; POT is closest in maintaining role-indexed object state for closed-loop control; SlotFlow is closest architecturally in combining semantic “what” with spatial “where” conditioning in a flow policy ([FOCI](https://arxiv.org/abs/2609.08743), [POT](https://arxiv.org/abs/2607.18016), [SlotFlow](https://arxiv.org/abs/2609.24155)). The scoped difference here is paired causal destination-intervention distillation in a fixed 12M RGB head, judged against identical-data BC and π0.5—not a claim that relational or object-centric policies are new.

| item | verdict | first experiment | cost |
|---|---|---|---|
| g325 invalidation | Correct; all results void | None | 0 |
| g326 interpretation | Non-informative; “no shift within 40 artificial steps” only; “target fixed earlier” unsupported | Native, history-preserving 160-step rerun | ≤216 continuations, ≤34,560 steps |
| Q-Pi38 Object | Board is not the cause; source failure largely teacher-bounded, with weak 5/30 teacher headroom | No new Object run | 0 |
| Long-horizon follow-up | **REVISE** | Moved-world success under native protocols, geometry checks, new rule | Same 36 snapshots |
| Causal Destination-Relative Flow | Conditional method candidate | Equal-data CDRF vs CF-BC vs π0.5 on held-out moved-destination continuations | 120 teacher train + 240 eval continuations; board only after pass |