**K1 — REJECT, class strong.** The revision successfully converts the original causal question into a consequential method comparison. Its new stopping and selection rules can still retire the better method or deploy the wrong one.

### What the revision fixes

| Earlier objection | Revised clause | Judgment |
|---|---|---|
| “Every WIN clause fires without proportional lag.” | “This is a method contest. The cause is a secondary read.” | Resolved. A terminal-timing improvement now legitimately counts toward the method’s value. |
| “Fixed latency cannot establish independence.” | “No independence claim is made.” | Resolved. |
| “A fixed image-shift loss cannot retire velocity feedback.” | “Stage C: C1 upper bound < +10 pp. Velocity information is retired…” | **Still open.** C1 tests one privileged input under one label construction. |
| “The claimed throughput crossover does not follow.” | “The margin is tied to the pi0.5 success gap … [the projection] is not part of WIN.” | Resolved for the success endpoint. The throughput projection remains unverified. |
| Contest a deployable forecast against commitment and coverage. | “I1, I2, I3, C2 and C1, with a Pi microbenchmark.” | The full comparison addresses the intended rival. The reduced-budget fallback and cost criterion remain problematic. |

### New evidence and novelty

The E-0036 probe establishes that RC actually intervened. It fired 147 times, with 126 lifted releases beyond the E8 prefix. Its success difference was −2.5 pp. From the supplied ten paired task differences, the task-level standard error is 4.49 pp, giving an approximate 95% t-interval of **−12.7 to +7.7 pp**. This weakens a large commitment rescue on the development population. It does not establish that release timing has no effect. The 151 postponed E8 openings also contradict the revision’s summary that releases are not postponed.

The new components have substantial precedent.

- [Flare, §3 and Figure 1](https://arxiv.org/pdf/2101.01857) explicitly computes and fuses latent temporal differences with latent embeddings for reinforcement learning. This verifies the previously uncertain paper ID.
- [Privileged Foresight Distillation](https://arxiv.org/html/2604.25859v1) transfers the teacher’s future-conditioned denoising correction into a current-only adapter. Its teacher uses actual future information. K1 instead obtains labels from a counterfactual extrapolated render.
- [MotionVLA](https://arxiv.org/html/2606.08288v1) retrieves motion evidence from past trajectory fields under geometric supervision. It establishes the importance of motion representation without establishing the proposed cached-difference recipe.

Together with the previously checked KRA and WM4VLA results, these papers establish the components’ plausibility. They leave open the practical decision between lead-labelled distillation with cached history and the strongest eligible coverage or commitment recipe on F3 at Pi cost. **The revised question retains strong value.**

### Deciding objections

**1. Created by this revision — the deployment rule can select a method that fails its own margin. This is the independent blocker.**

> “If I3 captures more than half of the gain, ship I3 instead.”

Suppose each of the ten tasks has the following outcomes on its 20 fresh cells.

| Arm | Success | Gain over incumbent |
|---|---:|---:|
| Best incumbent | 10/20 | — |
| I3 | 12/20 | +10 pp |
| C2 | 13/20 | +15 pp |

C2 clears WIN with a positive task-cluster lower bound. I3 captures two-thirds of its gain. The rule ships I3 despite I3 missing the deployment margin, while C2 consistently wins by 5 pp and meets the latency requirement.

This reverses the named deployment decision. Even perfect precision, known training costs and valid preliminary gates would leave this defect intact.

**2. Created by this revision — Stage A is not a ceiling.**

> “A velocity route can recover at most S_mov x 50 pp.”

That inequality requires every rescuable failure to have a steady-motion release under the incumbent. The intervention changes the trajectory before release.

For example, suppose all 50 incumbent failures reach the receptacle just after a reversal or during a rest. Earlier motion-aware corrections could make 20 of them arrive accurately before reversal. Then \(S_{\rm mov}=0\), yet the gain is 20 pp. Stage A retires a winning method. Existing release strata cannot establish the required counterfactual restriction.

**3. Created by this revision — teacher success is not a necessary condition for useful labels.**

> “Stage B: pi0.5 F+ - C < +10 pp. The lead-label route is retired.”

A 68%-successful teacher could gain only 5 pp from extrapolation because it already compensates during most approaches. Its changed actions on difficult student-visited states could nevertheless rescue 15 pp for the 50%-successful student. The teacher’s own rollout distribution and the E-0035 training-state distribution are different. This gate would discard a potentially winning student.

**4. Still open — the negative conclusion exceeds the tested intervention.**

> “C1 upper bound < +10 pp. Velocity information is retired for <=20M single-frame students at <=10 cm/s.”

Signed instantaneous velocity is no information-theoretic ceiling on a latent difference. History can encode robot motion, closing progress and recent reversals. Conversely, a biased extrapolated teacher can make C1 ineffective even when velocity would help with current-state labels. A loss retires the specified recipe on F3 v10. It cannot eliminate velocity-aware policies across this model class and speed range.

**5. Created by this revision — the decisive comparison has unresolved resource requirements.**

> “If it exceeds the cap, run only C2 vs I3 vs best incumbent.”

I2 contains two distinct execution recipes. The full comparison therefore requires six evaluated configurations, or 1,200 episodes on 200 cells, before any extension.

The measured E-0036 probe consumed \(351\times4/3600=0.39\) allocated GPU-hours for 80 episodes. At that observed rate, the full evaluation projects to **5.85 GPU-hours**. This is a projection from the probe, including its startup costs. If Stage B consumes its projected 2–4 GPU-hours under the same 12 GPU-hour experiment cap, approximately **2.15–4.15 GPU-hours** remain for label generation and training. Their measured costs are missing in packet.

The reduced comparison requires an independently established strongest eligible incumbent. Otherwise, dropping the better coverage or commitment recipe could manufacture a WIN. Dropping C1 also removes the registered KILL comparison.

For precision, the assumed 25–35% discordance gives approximate independent-cell half-widths of 6.6–7.9 pp at a 15 pp effect over 200 cells. The C2 paired task variance remains unknown. I do not reject on precision.

`accept_if` is empty because correcting the decision rules alone would leave the full comparison’s resource feasibility unresolved. The last-repair condition requires a correction that meets every objection within the existing budget.

```gate
gate:
- id: "K1"
  verdict: REJECT
  class: strong
  pattern: "cannot-fail"
  parent: ""
  missing: ""
  searched: "2026-12-13 reused round-1 searches 'VLA dynamic manipulation moving target placement velocity history anticipation action chunking moving receptacle benchmark', 'VLA moving target placement failure single-frame velocity history frames dynamic manipulation 2026', and 'privileged future observation oracle ablation moving target lag compensation visuomotor policy placement moving receptacle forecast vs replanning rate 2026', together with previously opened HISTORY, claims, graveyard, outcomes, experiment index and frontier. Reused revision searches on PFD and MotionVLA. New live queries 'site:arxiv.org FLARE latent flow differences features reinforcement learning previous frame' and 'VLA latent differences motion cached feature delta moving target distill privileged foresight robot policy December 2026'. Opened the primary methods of arXiv:2101.01857, 2604.25859v1 and 2606.08288v1."
  nearest: "arXiv:2101.01857 §3 and Fig. 1 latent differences, arXiv:2604.25859v1 foresight residual construction, arXiv:2606.08288v1 motion-history interface, arXiv:2611.41679 §3.5 and Table 1, arXiv:2612.17132 App. B.5 Table 12. E-0034 HOLD/inconclusive, E-0035 running, E-0036-p1b probed on 40 development cells per arm, unaudited."
  shown: "Flare already fuses latent differences, PFD distills future-conditioned corrections into current-only inference, MotionVLA uses past trajectory fields, and KRA compensates predicted displacement. None establishes the proposed F3 comparison at Pi cost. E-0036 RC versus E8 is 19/40 versus 20/40 with three discordances, task-paired approximate 95% t interval -12.7 to +7.7 pp. E8 postponed 151 openings and RC produced 126 lifted extended releases."
  open: "Can extrapolated teacher labels with cached latent differences improve F3 v10 success by 15 pp over the strongest coverage or commitment incumbent under the Pi deployment contract, and does the history-equipped recipe justify its cost against label-only training?"
  reason: "Created by this revision, independently decisive: 'If I3 captures more than half of the gain, ship I3 instead' selects I3 at 60% over a qualifying C2 at 65% against a 50% incumbent, even with identical gains across all ten tasks. Created by this revision: Stage A can retire a 20 pp rescue when earlier corrections prevent releases at reversals despite S_mov=0. Stage B can retire a winning student because teacher rollout gains do not bound label utility on student states. Still open: C1 with extrapolated labels cannot retire velocity information generally. Created by this revision: six evaluated configurations require 1200 episodes, projected 5.85 GPU-h from measured probe allocation, leaving 2.15-4.15 GPU-h after projected Stage B under the common cap. Training and relabelling costs are missing in packet. The fallback can omit the strongest incumbent or the registered KILL arm."
  contribution: "A valid win would establish whether inexpensive temporal information and lead-labelled distillation justify replacing commitment or state coverage for a small deployed moving-placement policy. A valid loss would retire that concrete deployment recipe on F3 v10."
  repair: "Make Stages A and B descriptive diagnostics without retirement authority. Require the selected deployable arm itself to clear the common incumbent margin and latency contract. Compare C2 directly with I3 before attributing practical value to history. Restrict losses to tested recipes and F3 v10. Establish the combined teacher-query, training and evaluation allocation from measured costs within 12 GPU-h while retaining the strongest incumbent and every contrast used for a decision. A failed cost check leaves feasibility unresolved."
  accept_if: ""
```

```searches
searches:
- {query: "site:arxiv.org FLARE latent flow differences features reinforcement learning previous frame", where: "Web and primary arXiv PDF, §3 and Figure 1", hits: ["arXiv:2101.01857 Reinforcement Learning with Latent Flow"], open: "Explicit temporal latent differences are established in pixel RL. Their incremental value with extrapolated teacher labels on moving-receptacle placement under Pi cost remains unresolved."}
- {query: "VLA latent differences motion cached feature delta moving target distill privileged foresight robot policy December 2026", where: "Web and primary arXiv methods", hits: ["arXiv:2604.25859 Privileged Foresight Distillation", "arXiv:2606.08288 MotionVLA"], open: "No verified result settles the combined cached-difference and extrapolated-label comparison on F3 against coverage and commitment at matched Pi cost."}
refs:
- {id: "arXiv:2101.01857", title: "Reinforcement Learning with Latent Flow", url: "https://arxiv.org/pdf/2101.01857", checked: "2026-12-13"}
papers:
- {id: "arXiv:2101.01857", title: "Reinforcement Learning with Latent Flow", date: "2021-01", result: "Flare computes differences between latent encodings of successive frames and fuses them with latent embeddings for downstream reinforcement learning.", assumption: "Temporal differences in learned visual features provide useful motion information.", endpoint: "Pixel-based reinforcement learning performance.", open: "No matched-cost comparison of cached latent differences with extrapolated teacher labels for a small moving-receptacle manipulation policy.", contradicts: ""}
```