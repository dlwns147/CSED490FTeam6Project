# Re-gate of K2, revision 2 (the author's last repair)

**Verdict: REJECT, class moderate, with a correction in `accept_if`.** The method contest is now sound. The mechanism read still lets a rival satisfy it, but that can be fixed without adding any arm, unit or run.

## 1. Did the revision remove the round-1 reasons?

| Earlier objection (quoted) | Revision clause that answers it | Status |
|---|---|---|
| Mine (a): "the step-0 OR lets the handoff rival pass" | "Stage-0 gate, mandatory (AND)": (a)–(d) | **Removed** |
| Mine (b): "A pi0.5-vs-student probe gap is confounded by feature dimension" | The probe is replaced by held-out teacher-label loss "given the student's full input", with K8 compared to K1 on the same inputs | **Removed** in principle. See new objection N1 on the metric. |
| Mine (c): cached past encoder features "would change which recipe is adopted" | Fh arm, "ships over K8 only if it costs less head time" | **Removed** |
| Mine (d): "step 0 carries the kill" | Accepted and made explicit. The inconclusive band is named, and 210 episodes "cannot resolve below ≈12 pp" | **Removed** (stated honestly) |
| Codex: "The method WIN can select a dominated recipe" (C 126, H 150, A 162 out of 210) | WIN = best history arm − max(C′, A, K1) ≥ +10. In that counterexample A ships (H − A = −5.7) | **Removed** |
| Codex: "H and A receive additional optimization … C … receives none" | C′ gets identical extra steps, and "every arm is fine-tuned from C with identical extra steps" | **Removed** |
| Codex: "Executed history can encode velocity, grasp continuity and handoff posture … satisfying both seven-point contrasts" | K1 (last action + velocity) and the label-loss read | **Still open.** K1 controls only one-step continuity. See N2. |
| Codex: "Poor linear stage decoding does not demonstrate conflicting teacher actions conditional on all student inputs" | Held-out label loss conditional on the full input | **Removed** |
| Codex: precision and compute unverified | Stage 0 is priced at ≈2–3 GPU-h and stage 1 at ≈3–4 GPU-h, and both are called "unverified" | **Still open, not decisive.** Stage 0 measures cost before any closed-loop spend, and a cap overrun stops the experiment. |

## 2. What the revision adds

The new pieces are the label-loss estimand, the K1, C′ and Fh arms, and the max-comparator rule. None of them is a new published component. I reused the 2026-12-13 searches (searches.jsonl lines 296 and 305–310) and Codex's opened passages (ActMem Table I, CritiQ §III-A, PTP §4.1). I ran no new search.

## 3. Objections that decide the verdict

**N1. The 10% relative threshold sits on a loss with a large irreducible floor. Status: created by this revision.**
- Changed clause: "Conditional teacher-action conflict is the held-out flow-matching label loss … K8 reduces held-out label loss at boundary states … by ≥10% relative vs K1."
- The conditional flow-matching loss keeps a nonzero minimum even when the labels are fully realizable, because of the random source noise x₀ and the random time t. Fixing the teacher's noise seeds removes the label noise but not this floor.
- A real reduction in label conflict can therefore show up as a small fraction of the total loss. Gate (a) would then stop the experiment wrongly. This reverses the decision to spend on stage 1.
- The correction stays inside the same arms: score the error of the deterministic chunk (NFE-4 ODE with a fixed x₀) against the teacher chunk.

**N2. The donor rule for K8s does not separate stage information from multi-chunk execution continuity. Status: still open (Codex round 1: "Executed history can encode velocity, grasp continuity and handoff posture").**
- Eight chunks of executed actions also carry the time since the last gripper event and the shape of the approach. Predicate boundaries (±10 ticks) coincide with release events.
- So the continuity rival also predicts everything the candidate attributes to aliasing:
  - K8 lowers boundary loss relative to K1;
  - the gain concentrates at boundaries;
  - K8s ("history from another episode of the same task") loses it.
- Gates (a) and (b), and the secondary cause read (K8 − K8s ≥ 7 and K8 − K1 ≥ 7), can all pass with no stage aliasing at all. The contribution's mechanism, "a compressed student needs state its teacher lacks", would then be claimed wrongly.
- A donor rule with no new run fixes this. Take the history from the same task, a different episode, at the same time since the last gripper event, but from the other subtask stage. Continuity is kept and stage is swapped. Under aliasing the gain collapses; under continuity it survives.

**N3. Wording of the split. Status: created by this revision.**
- Changed clause: "task-held-out split so that no state in the test split shares a task-episode with training."
- A literal task-held-out split on 10 tasks measures generalization to unseen tasks and swamps the label-conflict signal. The split must hold out episodes within each task.

**Codex's adoption-rule objection is met.** With max(C′, A, K1) as the incumbent, the strongest history-free recipe can now beat H under the primary decision rule. The value split is gone: both gates rated K2 moderate.

**The single objection that would still block if the others were fixed: N2.** The shuffled-history control cannot tell stage information from multi-chunk gripper-event continuity, so the continuity rival satisfies the mechanism read and the stage-0 gate.

## 4. Value

The surviving question is the original one, now tested properly. It is a method contest of history against the best history-free recipe at matched training and Pi cost, with a mechanism read that makes a falsifiable prediction. It is not a choice among existing configurations. It stays **moderate**: it changes the LIBERO-10 recipe (D1) and the edge-distillation rule (add history or not), while the history-student principle is already established for students of privileged teachers.

```gate
gate:
- {id: "K2", verdict: REJECT, class: moderate, pattern: "", parent: "", missing: "", searched: "2026-12-13 reused: searches.jsonl:296 'copycat problem action history conditioning imitation learning gripper transition lag previous actions 2026 VLA chunk prefix', :305 'past-token prediction long-context robot policy history diffusion policy fails to use history', :306, :307, :308, :309 'ActMem-VLA abstract (arXiv:2609.37307)', :310 'DAgger imitation gap student weaker perception than teacher ...'; Codex round-1 opened passages (ActMem §IV-C.1 Table I, CritiQ §III-A, PTP §4.1); no new component, so no new search", nearest: "arXiv:2609.37307 §IV-C.1 Table I (memory 55.0% vs a trainable history-free expert 40.6% on LIBERO-Mem T6-T8; history-free wins T8), as cited by Codex; arXiv:2505.09546 §III-A (conflicting labels under aliasing; changes query selection, not student inputs); arXiv:2505.09561 (past-action auxiliary loss); internal E-0032 hold (C 60.0, R-C -1.9 [-10.7,+7.1])", shown: "Executed-action memory beats a history-free trainable expert on constructed-ambiguity tasks at ~3B, not uniformly; aliasing makes DAgger labels unrealizable when the gap comes from privileged teacher inputs; past-action loss alone can help", open: "On Plus L10, does K8 executed-action history beat max(C', A, K1) by >=10 pp at <=1.10x head latency for a 12M student distilled from memoryless pi0.5, and is the gain due to stage information rather than multi-chunk execution continuity", reason: "The method contest is repaired: the max(C', A, K1) incumbent removes Codex's dominated-recipe counterexample, and C' removes the optimisation confound. The mechanism read is not repaired. (N2, still open) The K8s donor (another episode of the same task) destroys stage and multi-chunk gripper-event continuity together. Boundaries (±10 ticks of a predicate) coincide with release events, so the continuity rival also predicts K8<K1 boundary loss, boundary concentration and K8s collapse. It passes gates (a)/(b) and the K8-K8s>=7 / K8-K1>=7 cause read, so the 'compressed student needs state its teacher lacks' claim can be made without any aliasing. (N1, created) A >=10% relative reduction in CFM loss is measured against a nonzero floor from x0 and t sampling that fixed teacher seeds do not remove, so gate (a) can stop a real effect. (N3, created) A literal 'task-held-out' split measures generalization to unseen tasks; it must hold out episodes within each task. All three can be fixed on the same arms, units, endpoint and budget.", contribution: "If history beats the equally trained best history-free recipe and a stage-swapped history control collapses its gain, a compressed edge student of a memoryless VLA needs stage memory its teacher lacks, and edge distillation should add a cheap action-history pathway instead of more DAgger rounds. If a history-free arm wins, it ships and memory heads are retired for <=20M students on Plus L10.", repair: "Apply the accept_if correction.", accept_if: "(1) Mechanism metric: replace held-out CFM label loss with held-out L2 error between the head's deterministic chunk (NFE-4 ODE from a fixed x0 per state) and the fixed-seed pi0.5 teacher chunk; gate (a) and the 1/3 ratios apply to this error. (2) K8s donor rule: take the 8-chunk history from another episode of the same task at matched time since the last gripper event but from the other subtask stage (continuity kept, stage swapped), replacing 'another episode of the same task'; the cause read and gate (b) use this control. (3) The held-out split holds out episodes within each task (all 10 tasks in train and test), not tasks. (4) Read C's input spec and time K1/K8/Fh on the Pi before any training; stop if p95 > 1.10x 26.6 ms or the stage-0 training cost projects stage 0 + stage 1 above 12 GPU-h."}
```

```searches
searches: []
refs: []
papers: []
```
