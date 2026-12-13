**K2 — REJECT, moderate.** The revision fixes the original dominated-recipe counterexample. It introduces a different decisive problem by selecting between action history and cached visual history offline, while requiring closed-loop comparisons that the proposed runs cannot produce.

### Objection-by-objection adjudication

| Earlier objection | Revised clause | Judgment |
|---|---|---|
| “The method WIN can select a dominated recipe.” | “best history arm − max(C′, A, K1) ≥ +10 pp” | **Resolved for C′, A and K1.** The original counterexample now correctly rejects K8. |
| “H and A receive additional optimization from C initialization.” | “every arm is fine-tuned from C with identical extra steps” | **Resolved.** Continued training is now a genuine competitor. |
| “Executed history can encode velocity, grasp continuity and handoff posture.” | “K8 reduces held-out label loss at boundary states ... relative vs K1” | **Still open.** Longer execution history can improve prediction through accumulated physical state without resolving stage ambiguity. |
| The original OR gate lets handoff failures qualify. | “Stage-0 gate, mandatory (AND)” | **Partially resolved.** The logical OR is removed. The execution rival can still satisfy every mandatory clause. |
| The teacher/student probe comparison confounds feature dimensions. | “The label-loss measure needs no probe” | **Resolved as a probe objection.** The replacement creates a separate identification problem. |
| Cached encoder features could be a cheaper winning recipe. | “C′, A, K1 and the best of K8/Fh” | **Still open.** Fh is introduced offline but does not receive a guaranteed closed-loop comparison against K8. |
| Precision, training cost and C's interface are unverified. | “Read C's input spec” and “Total ≈6–8 GPU-h ... unverified” | **Still open.** These are planned measurements. The revised budget also omits evaluations required by its decision rules. |
| A loss cannot retire memory heads generally. | “history is retired for ≤20M students on L10” | **Still open.** The stage-0 conclusion has narrowed appropriately, but the stage-1 conclusion remains broader than the tested intervention. |

### Decisive counterexamples

**1. Created by this revision — the cheaper alternative can still win unseen.**

The changed clause is “the best of K8/Fh” in the four-arm closed-loop evaluation.

Consider the following possible results, all within the latency ceiling.

| Arm | Offline boundary-loss reduction | Closed-loop successes | Relative head latency |
|---|---:|---:|---:|
| C′ | — | 126/210 | 1.00× |
| A | — | 130/210 | 1.00× |
| K1 | Reference | 132/210 | 1.01× |
| K8 | 15% | 158/210 | 1.08× |
| Fh | 12% | 168/210 | 1.04× |

Suppose the K8 gains are distributed across all ten tasks with no adverse discordances against K1. K8 clears the success and uncertainty requirements. The offline selector chooses K8, and the proposed method contest advances it to the board.

Fh would instead deliver ten additional successes at lower latency. Its closed-loop outcome is never observed. Nothing in the question establishes that held-out flow loss preserves closed-loop rankings.

**This is the single objection that independently blocks adoption even if every other objection is fixed.** The stated field decision includes choosing between these two information sources, and the proposed schedule cannot determine that choice.

**2. Still open — execution continuity can satisfy the revised mechanism rule.**

Consider a student whose current representation identifies the correct subtask perfectly. At placement boundaries, its recent execution history nevertheless encodes accumulated grasp displacement, contact history or settling dynamics that the last action and instantaneous velocity omit. The teacher reads their visual consequences.

K8 can then reduce boundary loss by 15%, reduce non-boundary loss by 3%, lose its gain under shuffling and outperform K1 by ten points. Failed grasps can also produce repeated-subtask attempts. Every stage-0 clause can pass without stage ambiguity.

Further, the candidate calls K1 and K8 “an input-matched comparison where K1 and K8 differ only in history length.” Its own arm definitions contradict that assertion. K1 supplies last action and velocity, while K8 introduces a GRU and auxiliary loss. Held-out losses of differently parameterized predictors do not identify irreducible teacher-label conflict.

**3. Created by this revision — the required outcomes exceed the registered evaluation schedule.**

The causal read requires “K8 − K8s ≥ +7” on the closed-loop endpoint. Stage 1 schedules neither K8s nor both history alternatives.

Using the candidate's own projections:

| Evaluation scope | Episodes | Projected simulation cost |
|---|---:|---:|
| Registered four arms | 840 | 2–4 GPU-h |
| Both history alternatives | 1,050 | 2.5–5 GPU-h |
| Both alternatives and shuffled K8 | 1,260 | 3–6 GPU-h |

Adding the projected 2–3 GPU-hours of offline work gives **5–9 GPU-hours** for the complete six-arm comparison before any missing teacher-label generation. The projection therefore does not establish cap infeasibility. The defect is that the proposal requires outcomes from runs it omits. Actual cached-label availability and arm-level costs remain missing in the packet.

**4. Created by this revision — incompatible adoption rules.**

The rule “history − max(...) < +10” retires history, while an effect “within [+5, +10]” is inconclusive. An observed +8 pp with an interval of [−1,+17] simultaneously triggers retirement and no decision. Likewise, +12 pp with [3,21] meets the method WIN and the interval-crossing inconclusive clause.

The previously claimed ±9 pp half-width is a planning assumption. If it held, an estimate of +10 pp would already have a positive lower bound. There is no derived requirement for a +12 pp effect under the stated WIN rule.

### Novelty and value

The new cached-feature comparator has close published precedents.

- [CondenseVLA, §5.3 and Fig. 4](https://arxiv.org/html/2610.25927v1) caches historical visual features and condenses them into decoder inputs. Its Simpler ablation reports 70.8% versus 58.4% for the baseline under the original evaluation protocol. This establishes a serious visual-history alternative.
- [TemporalFlow-VLA, §§III–IV, Tables II–III](https://arxiv.org/html/2608.26821v1) shows that temporally encoded physical execution evidence matters. Its RoboTwin ablation reaches 85.5%/84.2% with flow supervision versus 83.2%/83.6% without it. This strengthens the execution-history rival.
- The previously examined [ActMem-VLA, Table I](https://arxiv.org/html/2609.37307v1) already establishes task-dependent benefits of action memory against a trainable history-free expert.

None settles action versus cached visual history for an equally optimized 12M Pi student on Plus LIBERO-10. The revised question retains **moderate value** because it could determine which information pathway merits deployment investment. Its broader compression-induced stage-aliasing claim remains unidentified.

This is the last repair. No correction preserving the registered four closed-loop arms and run count can supply both missing history outcomes and the shuffled-history comparison. Consequently, `accept_if` is empty.

```gate
gate:
- id: "K2"
  verdict: REJECT
  class: moderate
  pattern: "strawman-rival; association-as-mechanism"
  parent: ""
  missing: ""
  searched: "2026-12-13 reused searches.jsonl:209 'LIBERO-Plus long-horizon progress conditioning, perceptual aliasing, action-history memory and student-state velocity distillation', :296 copycat problem and action-history conditioning, :305 'past-token prediction long-context robot policy history diffusion policy fails to use history', :309 ActMem-VLA, :310 'DAgger imitation gap student weaker perception than teacher partial observability history helps student memoryless expert distillation robot 2026'. Reused prior internal records and ActMem-VLA implementation review. New searches for revision only: 'robot VLA LIBERO cached visual feature history vs action history memory ablation policy 2026', 'robot flow matching loss offline validation policy selection closed loop manipulation imitation learning action history 2026', 'VLA last action history continuity action chunk previous action conditioning LIBERO 2026'. Opened arXiv:2610.25927v1 and 2608.26821v1 methods and ablations."
  nearest: "arXiv:2610.25927v1 §5.3 Fig. 4 cached visual history; arXiv:2608.26821v1 §§III–IV Tables II–III physical execution history; arXiv:2609.37307v1 §IV-C.1 Table I and official PhaseVLA README; arXiv:2505.09546v1 §III-A Algorithm 1; C-0054 / E-0032 audited HOLD, E-0042 p0 done for N only."
  shown: "CondenseVLA's original Simpler ablation improves 58.4% to 70.8% with cached visual history on an A100. TemporalFlow-VLA's controlled RoboTwin ablation improves 83.2/83.6 to 85.5/84.2 with physical flow supervision at fixed query capacity. ActMem-VLA reports 55.0% versus 40.6% without execution memory on LIBERO-Mem T6–T8, with the no-memory arm winning T8. CritiQ addresses conflicting supervision under information mismatch. E-0032 measures C at 60.0%, R at 58.1% and base at 58.1% on 105 Plus L10 cells. No cited result resolves the revised Pi-cost comparison."
  open: "Whether longer executed-action history beats equally optimized continued training, auxiliary-only training, short execution continuity and cached visual history on native Plus L10 at matched Pi cost, and whether the gain reflects compressed stage information."
  reason: "The revised max(C′, A, K1) and equal further training answer the original dominated-A and extra-optimization objections. Created by this revision and independently decisive: 'the best of K8/Fh' receives the sole history evaluation slot. With C′=126, A=130, K1=132, K8=158 and Fh=168 successes out of 210, K8 can win offline ordering and exceed the strongest evaluated comparator by 12.38 pp with a positive clustered lower bound, while unobserved Fh is superior and cheaper at 1.04× versus 1.08× latency. The proposed rule selects the wrong board candidate. Still open: boundary-specific accumulated execution state can satisfy the loss, shuffle and success clauses without stage ambiguity. K8 also changes architecture and auxiliary supervision relative to K1. Created by this revision: closed-loop K8s is required but omitted, and the retirement and inconclusive intervals overlap. Still open: the interface, cached teacher labels and paired variance are unverified. Six required closed-loop evaluations project to 3–6 GPU-hours plus 2–3 offline before missing teacher-label costs. This projection does not justify rejection on cap grounds. The actual rejection follows from the unavailable decisive comparisons."
  contribution: "An adequately discriminating comparison would tell edge-policy designers whether storing executed actions buys more long-horizon success than retaining visual features or improving a memory-free student at the same deployment cost, while a precise loss would retire the tested action-history recipe."
  repair: "Evaluate both K8 and Fh against the equally trained alternatives on the primary closed-loop endpoint, include K8s if retaining the closed-loop mechanism criterion, and make the execution-continuity rival distinguishable from stage information. Align the adoption and retirement rules with uncertainty and limit negative conclusions to the tested recipes. These repairs require additional registered evaluations, so the last-repair same-run exception cannot apply."
  accept_if: ""
```

```searches
searches:
- query: 'robot VLA LIBERO "cached" visual feature history vs action history memory ablation policy 2026'
  where: "Web and arXiv"
  found: ["arXiv:2610.25927", "arXiv:2608.26821"]
  conclusion: "Cached visual features are an established alternative to action history. Neither inspected paper determines their ranking at matched Pi cost."
  date: "2026-12-13"
- query: 'robot "flow matching loss" offline validation policy selection closed loop manipulation imitation learning action history 2026'
  where: "Web"
  found: []
  conclusion: "No retrieved result establishes that held-out flow-matching loss preserves closed-loop ranking between the proposed history modalities."
  date: "2026-12-13"
- query: 'VLA "last action" history continuity action chunk previous action conditioning LIBERO 2026'
  where: "Web and arXiv"
  found: ["arXiv:2608.26821"]
  conclusion: "Temporally extended physical execution evidence is a substantive rival to stage information. Last-action conditioning does not exhaust that rival."
  date: "2026-12-13"
refs:
- id: "arXiv:2610.25927"
  title: "CondenseVLA: Learnable History Condensation for Efficient Multi-Frame VLA"
  url: "https://arxiv.org/html/2610.25927v1"
  verified: true
  checked_at: "2026-12-13"
- id: "arXiv:2608.26821"
  title: "TemporalFlow-VLA: Learning Physically Grounded Execution History for Long-Horizon Robot Manipulation"
  url: "https://arxiv.org/html/2608.26821v1"
  verified: true
  checked_at: "2026-12-13"
papers:
- id: "arXiv:2610.25927"
  title: "CondenseVLA: Learnable History Condensation for Efficient Multi-Frame VLA"
  date: "2026-10"
  result: "§5.3 Fig. 4 reports 70.8% versus 58.4% in the original Simpler ablation protocol. With six slots and twenty history frames, latency is 3.8% below dense conditioning at the corresponding history length on A100."
  assumption: "Cached historical visual features can be condensed into a bounded set of decoder-conditioning slots."
  endpoint: "Simpler closed-loop success under the original 24-rollout-per-task ablation protocol and GPU policy-forward latency."
  open: "Whether cached feature history outperforms executed actions on a small distilled Pi student at matched head latency."
  added: "2026-12-13"
- id: "arXiv:2608.26821"
  title: "TemporalFlow-VLA: Learning Physically Grounded Execution History for Long-Horizon Robot Manipulation"
  date: "2026-08"
  result: "§IV-C Table III reports RoboTwin Clean/Randomized success of 85.5/84.2 with two flow-supervised temporal queries versus 83.2/83.6 without flow supervision. Table II reports LIBERO Long 96.60 ± 0.87%."
  assumption: "Ordered temporal evidence about physical execution can improve control beyond raw multiframe conditioning."
  endpoint: "RoboTwin online component ablations and standard LIBERO success; separate RTX 4090 server-side cache profiling."
  open: "Whether execution continuity accounts for action-history gains at native Plus L10 subtask boundaries in a compressed student."
  added: "2026-12-13"
```