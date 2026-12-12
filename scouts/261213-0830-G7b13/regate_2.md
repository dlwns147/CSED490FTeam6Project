**K2 — REJECT, moderate.** The revision removes the original one-sided workspace-clipping counterexample. It leaves a more general execution-error rival that satisfies the revised WIN and reverses the proposed research allocation. This is the last repair, and no correction confined to the existing measurements resolves that objection.

## 1. What the revision resolves

| Earlier objection | Revised clause | Judgment |
|---|---|---|
| “Workspace clipping satisfies WIN without anchoring.” | “Every displaced position is first verified reachable with a margin, and the release error must flip sign across the mirror.” | **Resolved for the original counterexample.** A fixed one-sided boundary cannot explain inward errors on both sides within its verified reachable region. |
| “Intervene on the learned destination prior independently of deployment geometry.” | “Mirror +d / -d about nominal at the same physical reach, with π0.5 as a teacher check.” | **Still open.** The mirror changes physical coordinates while holding the learned prior fixed. Matching reachability does not isolate the prior. |
| “At a 30 pp paired effect discordance must be at least 30%.” | “The primary endpoint is the continuous release-offset slope β, with success secondary.” | **Resolved for the original arithmetic.** The replacement introduces a separate problem in translating slope into success. |
| The other gate required post-re-grasp measurements and nominal coordinates. | “On post-re-grasp hover points, where the receptacle is static, fit β per axis and per task.” | **Procedurally addressed, empirically open.** No measured slopes, coordinate extraction or trace-field verification are supplied. |
| Across-belt error compromises the cosine pre-test. | “I score axes separately instead of by cosine.” | **Partially resolved.** Separate axes remove the cosine limitation, but an axis needs variation in destination displacement to identify its slope. |
| Compare a remedy against N at matched cost. | “Position-coverage fine-tune ... matched frame count to N.” | **Partially resolved.** The proposed contest has a relevant comparator. Its results are conditional future work and cannot validate the preceding causal attribution. |

## 2. The surviving decisive objection

**Still open — execution error can reproduce the complete mirror signature.**

Consider a controller that estimates the displaced destination perfectly. Its physically realized release coordinate undertracks its intended lateral displacement because the arm has a finite response time and the gripper opens before the corrective motion settles.

Let \(x_0\) denote nominal position and \(d\) the signed displacement. Suppose

\[
x_{\rm intended}=x_0+d,\qquad
x_{\rm release}=x_0+0.6d.
\]

There is no learned destination bias in the intended action. The execution process nevertheless produces

\[
e=x_{\rm release}-x_{\rm target}=-0.4d,
\qquad \beta=0.4.
\]

| Displacement | Realized displacement | Release error |
|---:|---:|---:|
| −12 cm | −7.2 cm | +4.8 cm |
| −8 cm | −4.8 cm | +3.2 cm |
| +8 cm | +4.8 cm | −3.2 cm |
| +12 cm | +7.2 cm | −4.8 cm |

Every destination can be comfortably reachable. Errors always point toward nominal. The slope exceeds the required threshold on both mirror sides. Repeated attempts can reproduce the same error. A teacher with better terminal tracking can satisfy the teacher eligibility check.

Under an illustrative 4 cm placement tolerance, the 12 cm displacements fail and the 8 cm displacements succeed. With equal weighting and successful nominal placements, that produces a 50 pp loss. The tolerance is hypothetical. The counterexample demonstrates the identification problem even if the success predicate is subsequently verified.

This rival has relevant published support. [Between Policy and Controller, §2](https://arxiv.org/pdf/2612.09961) measures discrepancies between commanded and realized motion and tests a correction with a frozen SmolVLA. On 300 matched LIBERO-Spatial bowl-placement episodes under deliberately reduced controller gain, correction raises success from 195/300 to 215/300, +6.67 pp. That result does not establish execution error in F3. It establishes a concrete alternative capable of generating systematic placement error without changing the learned destination distribution.

**Decision reversed:** K2 would prioritize position-coverage training and retire timing-related recovery interventions. Under this counterexample, the relevant intervention concerns terminal tracking and release synchronization. Position-coverage training could leave the failure untouched.

This objection alone blocks adoption even if every feasibility issue is resolved.

## 3. Objections created by the revision

### Predicted success loss is unidentified

**Created by this revision.** The changed WIN requires “The predicted success loss from β and the success radius is at least 30 pp.”

A regression slope identifies an average displacement response. It does not determine the probability of crossing a success boundary.

For example, at a 12 cm displacement, consider two execution distributions with the same mean inward error of 4.8 cm and a hypothetical 4 cm tolerance.

| Distribution | Mean error | Failure probability |
|---|---:|---:|
| Every release misses by 4.8 cm | 4.8 cm | 100% |
| 80% miss by 3 cm, 20% by 12 cm | 4.8 cm | 20% |

Both imply \(\beta=0.4\). Both have inward-pointing errors. Their failure probabilities fall on opposite sides of the research allocation threshold.

Actual 60-second success additionally includes subsequent attempts. E-0037 already records 16 student successes following an earlier release. A release-level predicted failure probability therefore cannot establish the episode-level loss.

**Decision reversed:** the same slope can authorize or disqualify position coverage depending on the error distribution and retries. The existing paired environment-success observations could repair this particular defect.

### Step 0 can retire the hypothesis without testing it

**Created by this revision.** The new gate requires “sign agreement ≥75% per axis” and states that “Step 0 itself fails → anchoring is retired.”

For any axis \(a\), the displacement-response slope requires variation in \(d_a\). If the logged F3 receptacle translates exclusively along the belt relative to its nominal starting coordinates, then \(d_{\perp}=0\) and the across-belt slope is unidentified. Across-belt release error does not supply across-belt destination variation.

Whether the logged coordinates contain sufficient independent variation is missing in packet. A lack of variation cannot retire anchoring.

Furthermore, the Step 0 population consists of selected post-re-grasp states. A genuine position prior on clean placements could coexist with substantial post-failure pose errors that obscure the directional signature.

**Decision reversed:** Step 0 could terminate the position-coverage investigation before the controlled mirror intervention has tested the relevant hypothesis.

### Teacher success is an inappropriate geometry filter

**Created by this revision.** The revision excludes positions where “π0.5 itself fails to place on (in under 50% of ≥5 episodes)” while retaining the prediction that a high teacher slope establishes inherited bias.

A physically feasible destination at which both policies suffer from a strong inherited prior is particularly informative. Filtering by teacher success preferentially removes precisely those destinations. Conversely, teacher success cannot establish that a compact policy realizes its intended motion accurately.

**Decision reversed:** this filter can incorrectly retain teacher-label supervision as the preferred coverage source by excluding locations where the teacher's supervision is unreliable.

## 4. Precision and resource accounting

The original 28% discordance error is gone. The revised calculation has two new discrepancies.

- **Episode count.** The fully crossed design specifies 100 initial cells, two axes, two displacement magnitudes and two signs. This gives \(100(1+2\times2\times2)=900\) student episodes. The stated 300 requires each initial cell to receive just one assigned axis–distance mirror pair. That allocation is unspecified.
- **Slope precision.** Under the stated 3 cm between-task spread, interpreted as the standard deviation of task-level signed displacement errors at 10 cm, the corresponding slope standard deviation is 0.30. Ten independent tasks give an approximate 95% half-width of \(2.262(0.30)/\sqrt{10}=0.215\). At 8 cm and 12 cm the analogous projections are 0.268 and 0.179. The actual paired mirror covariance could improve them. It is missing in packet.

At the candidate's projected rate, 900 student episodes alone cost approximately 7.5 GPU-hours. Keeping even the proposed 5 GPU-hours for Step 2 gives 12.5 GPU-hours before additional teacher eligibility checks or snapshot overhead. A proportionally expanded teacher panel would cost more.

These are projections, insufficient grounds for an independent precision rejection. The causal objection already determines the verdict.

## 5. Novelty, value and related objections

The closest new published result is [Active Noise Maps, §§3–4 and Table 1](https://arxiv.org/html/2612.08215v1). AIMS-VLA fits demonstration-derived noise interventions for approach and alignment, then resumes ordinary sampling. On dense feasible object-placement grids, it reaches 82.70% overall success, +56 pp over frozen π0.5 and +21.34 pp over FlowDAgger, with fewer than six additional demonstrations per task on average.

That result makes spatial generalization a credible research allocation. It leaves open whether a compact policy's destination-tracking error arises from a learned prior during placement.

The earlier evidence remains applicable.

- [LIBERO-MAX](https://arxiv.org/html/2609.36518v1) establishes losses after persistent online events. Its paired comparison does not isolate clean displaced destinations.
- [Seeing Is Not Reaching](https://arxiv.org/html/2611.32206v1) establishes an instruction shortcut through pathway interventions in relocated-object reaching. Similar release slopes across teacher and student cannot establish transmission of that shortcut.
- E-0035's audited HOLD establishes an inconclusive +7 pp [−2,+16] for N against base. It leaves the matched-frame position-coverage contest open.
- E-0037's unaudited observations motivate a stationary recovery investigation. They do not establish the mechanism.

The K1 objections also remain relevant to the proposed consolidation. The conditional teacher-on-snapshot arm does not reproduce K1's N-generated, full-panel intervention under the original clock. It cannot establish net rescue while accounting for displaced spontaneous successes. Neither [RoboRecover](https://arxiv.org/html/2609.28952v1), [Kintsugi-VLA](https://arxiv.org/html/2609.31048v1), E-0027 nor E-0032 supplies that missing comparison. Folding this arm into K2 does not clear K1's feasibility condition or its teacher-capacity and timing interpretation limits.

**Value remains moderate.** The original candidate asked whether position coverage or recovery-state coverage should receive priority. The revision narrows that question to learned destination bias versus physical reach. Establishing that distinction would still change research allocation. A mirror-response curve alone leaves the decisive causal distinction unresolved.

**Last-repair assessment:** `accept_if` is empty. Using observed paired success, removing the teacher-success filter and correcting the mirror allocation would improve the existing design. None independently changes the learned prior or separates intended destination from execution error. A correction that solves every objection would require a different decisive intervention or endpoint.

```gate
gate:
- {id: "K2", verdict: REJECT, class: moderate, pattern: "association-as-mechanism", parent: "", missing: "", searched: "2026-12-13 reused searches.jsonl 187 'LIBERO-Dynamic moving target success confounded distance from training location memorization vs latency 2026', 220 'Seeing Is Not Reaching VLA direct instruction path training location small policy', 236 'imitation policy retry loop after failed placement goal position out of training distribution memorized goal location visuomotor 2026', 237 'LIBERO-MAX benchmark relocation dynamic VLA query cadence', and prior internal E-0035/E-0036/E-0037 and graveyard searches. Newly searched 'robot VLA LIBERO placement mirror displacement undershoot gain spatial generalization goal receptacle symmetric offsets dec 2026'. Opened arXiv:2612.08215v1 approach, distance and Table 1 passages and arXiv:2612.09961 §2 controller-gain method.", nearest: "arXiv:2612.08215 §§3–4 Table 1, arXiv:2612.09961 §2, arXiv:2609.36518 Fig.3 §§4.1–4.2, arXiv:2611.32206 §§3–5. E-0035 audited HOLD, E-0037 done unaudited, E-0036 abandoned. G-0003 concerns delay-compensated labels on a different comparison.", shown: "Active Noise Maps achieves 82.70% overall success on dense feasible object grids, +56 pp over frozen π0.5 and +21.34 pp over FlowDAgger, via demonstration-derived approach interventions. Position Correction improves frozen SmolVLA on three LIBERO-Spatial bowl-placement tasks under reduced controller gain from 195/300 to 215/300. LIBERO-MAX establishes persistent-event losses. PSG establishes a pathway mechanism for relocated-object reaching. E-0035 N versus base gives +7 pp [-2,+16] on 200 F3 cells with unchanged release offset. None establishes a learned placement prior on these units.", open: "Whether inward release errors at reachable displaced destinations follow the learned nominal destination independently of execution tracking and post-failure state, and whether position coverage beats N at matched training and deployment cost.", reason: "Still open and independently blocking: the earlier requirement to intervene on the learned prior independently of geometry is unanswered. Mirror positions remove the original one-sided clipping example. A controller with correct intended destination x0+d but realized release x0+0.6d due to finite tracking and early release yields beta 0.4, perfect mirror sign reversal and, with an illustrative 4 cm tolerance and equally weighted 8/12 cm shifts, 50 pp success loss. It satisfies WIN while favoring execution correction over coverage. Created by this revision: beta plus radius cannot determine 60 s success, teacher-success filtering removes informative shared-bias locations, and a per-axis Step 0 KILL can retire anchoring when across-axis displacement lacks variation. The fully crossed specification implies 900 student episodes versus 300 budgeted. The assumed 3 cm task spread at 10 cm implies approximately 0.215 slope half-width before paired covariance is measured. These feasibility concerns do not determine the rejection.", contribution: "A causal separation of learned destination bias from execution error and recovery-state dependence would decide whether to prioritize placement-position coverage over timing or recovery supervision. The revised observational slope cannot make that allocation reliably.", repair: "Independently manipulate the learned destination prior at fixed physical test coordinates or directly distinguish intended placement from realized tracking under an intervention that gives the execution rival a different prediction. Require observed paired episode success for the allocation threshold, retain geometry-verified teacher failures, and compare the resulting remedy with N at matched cost. The decisive change exceeds the permitted same-arm, same-endpoint last repair.", accept_if: ""}
```

```searches
searches:
- {date: "2026-12-13", query: "robot VLA LIBERO placement mirror displacement undershoot gain spatial generalization goal receptacle symmetric offsets dec 2026", where: "Web and primary arXiv methods", found: ["arXiv:2612.08215", "arXiv:2612.09961"], conclusion: "Spatial approach steering and controller-error correction are established alternatives. Neither establishes that symmetric inward release errors identify a learned destination prior independently of execution tracking."}
refs: []
papers: []
```