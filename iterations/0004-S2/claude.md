I now have everything I need: the full project state, the active experiment (E-0010 / P-MIX with history fix), the knowledge ledger and graveyard, and verified external literature. This is the independent S2 (problem-discovery) phase with the **boundary exploration** lens. Writing my analysis to stdout.

---

# S2 — Problem discovery (lens: boundary exploration)

## Summary

I looked for extremes — of horizon, data regime, distribution shift, scale, and timing — where the project's current methods stop working, and tried to separate *fundamental* boundaries from *engineering* ones. The sharpest finding is that the entire instruction-grounding line keeps hitting the same wall in three distinct ways, and two of them may be ceilings the recipe cannot cross. Concretely: (1) name-directed object choice is a **reset-frame transient** that decays monotonically over the approach horizon and never recovers; (2) the crossed-cell grounding failure looks like it may be **inherited from the π0.5 teacher**, in which case no imitation recipe can exceed it; (3) the **Robot-init** perturbation family is the quietly weakest, is undiagnosed, and is *not* a distillation or quantization artifact (a 216M baseline fails it equally). I am fairly confident (1) and (3) are real and cheap to pin down; (2) is the highest-leverage question and is nearly free to test. I deliberately do not propose methods here (S2 rule). Where the active solution claims C-0019/C-0020 (factorized / inference-time grounding) are headed, problems B1 and B2 below question whether they are fighting a ceiling.

A useful **negative boundary** to record up front: int8/Hailo quantization is *not* a boundary here. E-0013 showed the NPU (HEF) features preserve the learned name response to ≤0.008 in C_plan and Q-Pi39 showed board−sim = −1.0 points [−5.7, +3.8] family-weighted [OBS:context/latest_results.md][OBS:context/selection_line_queue.md]. So quantization-robustness is correctly out of scope as a problem, and every problem below reproduces in float sim (cheap to study).

---

## B1 — Closed-loop grounding is a reset-frame transient that decays over the approach horizon

**1. Statement / kind.** On crossed (name≠trained-slot) cells, a decorrelated head chooses the *named* object at the reset frame but that choice decays monotonically over the approach and is never regained, so reset-frame grounding does not convert to a grounded closed-loop lift. Kind: **observation → problem** (horizon boundary). Relates to C-0005, C-0018, and the open mechanism hypotheses C-0013/C-0014/C-0015.

**2. Evidence (tagged).** In E-0010 (P-MIX with episode-correct history, `--hist_fix 1`, the active experiment; the "UNP" ρ=0 head), the share of crossed-cell 8-step windows headed toward the named object falls across windows 0–48 as 0.82 → 0.56 → 0.50 → 0.39 → 0.24 → 0.15 [OBS:experiment/results/gate2_trajectories.txt]. Of 82 crossed starts that began toward the named object, 32 first-lifted it, 14 the slot occupant, 9 another object, 27 nothing [OBS:knowledge/claims.jsonl C-0018]. **No slotward start ever recovered to the named object (0 of 188 across all three arms)** [OBS:prev/synthesis.md]. The reset-plan probe (C_plan) was 0.847/0.813 for this head (both layouts pass the ≥0.60 gate), yet closed-loop paired switch gain was only C=0.21 vs 0.02, and the head missed the closed-loop gate [OBS:experiment/results/gate1_p_reach.txt][OBS:experiment/results/gate2_p_mix.txt]. The external closest work reports the *static* version of this gap — instructions are linearly decodable from the representation yet rarely determine target selection — but does not characterize its horizon structure [FACT:arXiv:2610.06235].

**3. Why it matters scientifically.** Every grounding recipe we have tried (ρ=0 decorrelation, P-MIX, P-PHASE) passes the reset-plan gate and fails the closed-loop gate for exactly this reason [OBS:context/selection_line_queue.md]. That makes the reset-plan metric an **evaluation gap**: C_plan measures a quantity (reset-frame choice) that systematically overcounts the deployable quantity (sustained named lift). Understanding whether grounding has an intrinsic horizon — a characteristic decay length of ~8–16 control steps here — is a general question for language-conditioned closed-loop policies, not a LIBERO quirk.

**4. Fundamental vs engineering.** Likely **fundamental to behavior cloning over observation histories**: once motion/history reveal the slot-occupant target (a copycat cue, C-0013), the name is no longer the marginal cue and the slot prior dominates — a mechanism predicted by copycat-in-BC-from-histories [FACT:arXiv:2010.14876 (ledger-verified)]. The *size* of the usable horizon, and whether it can be extended, is the empirical boundary.

**5. Closest existing work.** "Encoded but Not in Control" [FACT:arXiv:2610.06235] shows the encoded-vs-expressed grounding gap but treats it statically (open-loop target selection), not as a horizon decay; it does not resolve *when* in the rollout the signal is lost. "Fighting Copycat Agents…" [FACT:arXiv:2010.14876 (ledger-verified)] names the history-shortcut mechanism but not in a language-conditioned, slot-prior setting. Our own C-0013/C-0014/C-0015 propose motion-substitution / coverage / slot-proximity mechanisms but all remain `hypothesized`.

**6. What would make it a non-problem.** If the decay is explained entirely by an execution/geometry failure that an *oracle* selector also suffers — i.e., even perfect per-step named headings cannot produce named lifts — then the "horizon of selection" framing is wrong and the real problem is motor (that collapses B1 into B3's motor story). It is also a non-problem if the decay is an artifact of window-eligibility changing across the approach rather than a true reversion [OBS:knowledge/claims.jsonl C-0018].

**7. Cheapest experiment.** Zero training. Re-run the closed-loop P-XINST on the same fresh crossed cells (init 60–64, seed 9500) with frozen BCall as the motor policy but **override the commanded planar heading at every replan with the geometric unit vector to the named object** (an oracle selector; heading rotation of BCall increments is already an implemented operation per C-0020). Measure how long named lifts are sustained and the named-placement rate. If oracle headings sustain named lifts, the bottleneck is the *learned selector decaying* (B1 is real and selection-limited); if they do not, the bottleneck is motor/geometry (redirect to B3). **≈ 2–3 GPU-h sim.** A ≈0 GPU-h first pass is to regress the existing per-step toward-named indicator in g363 traces on slot-distance, incoming-motion cosine and time, to discriminate C-0013/C-0014/C-0015.

---

## B2 — Is crossed-cell grounding a teacher/capacity *ceiling* rather than a recipe problem?

**1. Statement / kind.** The crossed-cell name-following failure may be a ceiling imposed by the π0.5 teacher (and/or by model capacity), in which case an imitation/distillation recipe — which is all the grounding line uses — cannot exceed it. Kind: **question** (scale / data-generation boundary). Relates to C-0002, C-0003, C-0018, and the whole P-CONF/P-MIX/P-PHASE line.

**2. Evidence (tagged).** The teacher π0.5 itself largely fails position-swap grounding on the same benchmark family: on LIBERO-PRO Object under position perturbation it reaches the correct object only 22.0% and succeeds 16.6% (training-free amplification raises these to 52.6/40.8) [FACT:arXiv:2611.32206 (ledger-verified)]. Our distilled 12M head shows the same slot bias: crossed-cell first lifts go to the trained-slot occupant ~70% of the time (C-0002) [OBS:knowledge/claims.jsonl C-0002]. Across our dose sweep, stronger grounding has always come bundled with lost nominal competence — expert-only fine-tuning closes the gripper a median 6.4 cm from the nearest object (BCall 0.5 cm) with nominal-A success 0.16/0.32 vs 1.00 [OBS:context/selection_line_queue.md]; E-0010's P-MIX reaches closed-loop C=0.21 (+0.19 [0.10, 0.29]) but drops nominal-A to 0.74 vs BCall 1.00 [OBS:experiment/results/gate2_p_mix.txt]. Efficient-VLA work frames this as a budget tension: shrinking the backbone to fund the action head strips instruction-conditioning capacity [FACT:arXiv:2509.04996].

**3. Why it matters scientifically.** If the teacher cannot do crossed-cell grounding, then ρ=0 decorrelation is asking a student to *exceed* its teacher by imitation of relabeled teacher actions — which is the one thing pure distillation cannot guarantee. This would reframe the entire focus portfolio (C-0019 factorized supervision, C-0020 inference composition, C-0021 slot penalty, C-0023 learner-state relabeling): several of them would be fighting a ceiling, and the only escape would be a signal that is not the teacher's behavior. This is the highest-leverage boundary in the project.

**4. Fundamental vs engineering.** Testing which: a teacher ceiling is **fundamental to the data-generation choice** (distill π0.5); a capacity ceiling is **fundamental to the 12M/int8 budget** [FACT:arXiv:2509.04996]; a recipe ceiling is **engineering**. B2 is designed to tell them apart.

**5. Closest existing work.** "Seeing Is Not Reaching" [FACT:arXiv:2611.32206 (ledger-verified)] establishes the teacher-side shortcut and a *training-free amplification* fix, but on the full π0.5 model, not a distilled int8 edge head, and it does not ask whether a student can exceed the teacher. CAST [FACT:arXiv:2508.13446 (ledger-verified)] does label-level decorrelation (our ρ=0 is the same idea) but omits motor retention and does not test the capacity/teacher ceiling. FLOWER [FACT:arXiv:2509.04996] documents the backbone-vs-action-head capacity tension but for a 950M model, three orders larger than our head.

**6. What would make it a non-problem.** If the π0.5 teacher *does* follow the name on our exact crossed cells (high named-first-lift and placement) while our 12M head does not, the ceiling is neither teacher nor inherent — it is distillation/capacity we are losing, and recipe work is justified. Likewise if a larger student (e.g., the 216M TurboVLA we already deploy) achieves both grounding and placement where the 12M cannot, the boundary is capacity, not teacher.

**7. Cheapest experiment.** No training. (a) Run the π0.5 teacher (remote, native E5, zero delay — already the plan for the Q-Pi40 teacher reference g360) on the same crossed Object cells (init 50–64) and record named-first-lift and named-placement [OBS:context/latest_results.md]. (b) Run the existing 216M BC-TurboVLA on the same crossed cells in sim. Compare the three capacities on one axis (named-first-lift vs nominal placement). **≈ 2–4 GPU-h sim, zero training**; the strong prior from arXiv:2611.32206 means even a null-ish teacher result is informative.

---

## B3 — Robot-init is the weakest perturbation family, undiagnosed, and not a distillation/quantization artifact

**1. Statement / kind.** Of the seven LIBERO-Plus perturbation families, **Robot init** (perturbed initial robot configuration) is tied-weakest and is the only such family with no diagnosis in the ledger; it is not explained by distillation or quantization because a 216M baseline fails it equally and board≈sim. Kind: **problem** (distribution-shift boundary at t=0). No existing claim addresses it.

**2. Evidence (tagged).** On 210 fresh LIBERO-Plus Spatial cells (30 per family, init 0, seed 5000), board Robot-init = 20/30, sim = 19/30 — the weakest non-Language family on both, and the Language gap is now understood as a text-vocabulary issue (B4), leaving Robot-init as the weakest *un-understood* family [OBS:context/selection_line_queue.md]. The 216M BC-TurboVLA scores 18/30 on Robot-init on the Pi — no better than our 12M [OBS:context/latest_results.md]. Board−sim is −1.0 overall and int8 preserves features, so neither the CPU/NPU path nor quantization is responsible [OBS:context/latest_results.md].

**3. Why it matters scientifically.** The charter's success criterion is a board-confirmed improvement on a *harder* benchmark [OBS:CHARTER.md §7], and Robot-init is where headroom is largest and attribution is cleanest (capacity is ruled out). Initial-state covariate shift that compounds over the rollout is a canonical imitation-learning failure (DAgger's premise) [FACT:arXiv:1011.0686 (ledger-verified)], but it is specifically under-studied in the modern VLA-generalization benchmark literature — the 14-axis COLOSSEUM benchmark, for instance, does **not** include a robot initial-pose/initial-state axis at all [FACT:arXiv:2402.08191].

**4. Fundamental vs engineering.** Probably **fundamental** (covariate shift at t=0 compounding, model-size-invariant here), but could be engineering if it is simply that a few Robot-init task instances are harder for unrelated reasons. B3 settles this.

**5. Closest existing work.** COLOSSEUM [FACT:arXiv:2402.08191] perturbs object color/texture, lighting, distractors, camera pose, backgrounds, physics — its largest drops come from distractors/color/lighting, and it omits robot-init entirely, so our 20/30 is a gap it would not surface. DAgger [FACT:arXiv:1011.0686 (ledger-verified)] addresses compounding covariate shift generically but not the initial-configuration slice specifically or on an edge VLA.

**6. What would make it a non-problem.** If the 10 Robot-init failures are the *same* base tasks that fail in other families (i.e., hard tasks, not init-shift), or if failures do not concentrate at init states far from the training init distribution, there is no distinct init-shift boundary — just overall task difficulty.

**7. Cheapest experiment.** **≈ 0 GPU-h**: classify the existing g338/g339 Robot-init failures by mode (no-lift / wrong-object / mid-rollout drift / timeout) and test whether they concentrate at initial states far from the BC training init distribution versus being uniformly hard tasks. If init-shift is implicated, a ≈2 GPU-h sim follow-up sweeps a controlled init-noise magnitude on frozen BCall to produce a robustness-vs-init-shift curve.

---

## B4 — The frozen text pathway imposes a referring-expression boundary that may be uncloseable within the int8/12M budget

**1. Statement / kind.** The entire Language-family gap is instruction *understanding*, and the frozen CLIP-RN50 text table cannot cover the referring-expression distribution; no board-eligible off-board canonicalizer closes it, so it is open whether *any* representation within the int8/12M budget can. Kind: **problem/question** (scale/representation boundary). Note: policy-side paraphrase training is already the active next step, so this is partly in motion.

**2. Evidence (tagged).** On the board, with its own training command the deployed 12M head solves every fresh Language variant — Canonical 30/30 vs Raw 24/30 (net +6, 0 losses) — so the gap is not perception or control [OBS:context/latest_results.md]. But the deployable MiniLM retrieval arm failed (23/30, net −1) [OBS:context/latest_results.md], and on 390 variants **no** off-board canonicalizer reached the ≥0.95 bar: bge-base 0.79 [0.66, 0.90], a 7B instruction-tuned LLM-as-chooser 0.72 [0.52, 0.89], all-MiniLM 0.63 [OBS:context/latest_results.md]. The failure mode is specific: paraphrases change the *referring expression* ("dark rounded container on the cooking appliance") while the candidate commands differ only in the *spatial relation*, so similarity/choice-based methods confuse relations [OBS:context/latest_results.md]. Related VLA work confirms vision overriding language and the counterfactual-failure family [FACT:arXiv:2602.17659 (ledger-verified)][FACT:arXiv:2508.13446 (ledger-verified)].

**3. Why it matters scientifically.** It is a clean case where a *fixed* language representation's coverage is outrun by a compositional referring-expression distribution — the boundary is the vocabulary/similarity geometry, not the policy. It also matters because it is the cheapest route to closing a real board gap to π0.5/TurboVLA (both 29/30 Language) within budget [OBS:context/latest_results.md].

**4. Fundamental vs engineering.** The *diagnosis* is settled; the open part — whether paraphrase robustness is reachable within the int8/12M budget — is a **fundamental budget question** (text capacity vs board eligibility), echoing the backbone-vs-head tension [FACT:arXiv:2509.04996].

**5. Closest existing work.** "When Vision Overrides Language" [FACT:arXiv:2602.17659 (ledger-verified)] and CAST [FACT:arXiv:2508.13446 (ledger-verified)] address language-overriding and counterfactual language but on larger models and without the board-eligibility (≥0.95, int8) constraint that kills every canonicalizer here. None resolves the referring-expression-vs-spatial-relation confusion under an edge budget.

**6. What would make it a non-problem.** If the forthcoming policy-side paraphrase training (the Q-Pi31 recipe on the 240/120/30 split, g375) generalizes to the held-out paraphrases and the board Language cells, the boundary is closeable in-budget and this reduces to execution [OBS:context/latest_results.md]. It is also a non-problem if the Language gap does not actually cost board success beyond its 30-cell family (it is 1/7 of the panel).

**7. Cheapest experiment.** **≈ 0 GPU-h**: quantify the exact coverage boundary of the deployed frozen CLIP-RN50 text table (nearest-command accuracy on the 390 variants, embeddings already in hand) and whether the errors are the relation-confusion mode. The policy-side fit (Q-Pi31 recipe, already started as reversible prep) is the small existing next step, not a new cost.

---

## B5 — The async-execution delay penalty on dynamic tasks is unexplained and not from target displacement

**1. Statement / kind.** On moving tasks the policy loses 9–11 points to a 2-step delay, and this penalty is *not* explained by target displacement during the delay; its true cause (stale action chunks during placement/release timing) is unidentified. Kind: **question** (real-time/horizon boundary). The obvious method angles (1-step flow G-0001, deadline scheduling G-0002, delay-compensated labels G-0003) are already in the graveyard; this is the residual *open question* those closures left behind, not a re-proposal.

**2. Evidence (tagged).** P-DCAD: on a 10 cm/s belt, delay-0→2 costs the control arm 72→63 and the treatment 70→59 of 100 (both ≈9–11 points), and delay-compensated labels did not reduce it; failures are almost all *after* pickup (lift ≥96%) [OBS:context/selection_line_queue.md]. The geometry argues a large gain was never likely: over 2 steps the belt moves the target ~1 cm against a first-close error scale of ~5.7 cm, so the penalty "must come mostly from something other than target displacement" — the explicit open question at P-DCAD's closure [OBS:context/selection_line_queue.md]. On the Pi, CPU head-time jitter (median 31.2 ms, p90 38.9) drives 24.5% (LIBERO-10) to 39.6% (Spatial) two-step decisions and is unpredictable pre-dispatch (lag-1 autocorr −0.01), which closed the deadline-scheduler angle [OBS:context/selection_line_queue.md]. On-device fast-motion VLA work exists but does not treat async chunk-staleness/delay degradation [FACT:arXiv:2602.18813].

**3. Why it matters scientifically.** "Moving / perturbed tasks" are explicitly in scope [OBS:CHARTER.md §3], and async action-chunk execution under edge-CPU jitter is a real deployment regime that recent on-device VLA work optimizes throughput for but does not characterize for staleness failure [FACT:arXiv:2602.18813]. Locating *where* in the rollout staleness bites (placement/release vs reach) is a prerequisite before any further method.

**4. Fundamental vs engineering.** Open; likely a **fundamental** stale-chunk/closed-loop-timing effect during fine placement, but possibly an engineering artifact of the specific chunk length / solver.

**5. Closest existing work.** Habilis-β [FACT:arXiv:2602.18813] targets high-frequency on-device control and sustained reliability (PRP/TPH/MTBI) but its abstract does not address async staleness or delay degradation. Our own P-NFE/P-DCAD/P-DEADLINE (graveyard G-0001/G-0002/G-0003) bounded specific fixes without explaining the residual penalty.

**6. What would make it a non-problem.** If the penalty is simply a small uniform cost with no concentrated failure point — or if it does not reproduce once the reset-index harness bug fix (C-0010) is applied to the belt rollouts — there is no distinct boundary to study [OBS:knowledge/claims.jsonl C-0010].

**7. Cheapest experiment.** **≈ 0 GPU-h**: on the existing g351 belt rollouts, correlate per-decision queued-prefix length (realized delay) with the onset of the post-pickup failures, and localize whether staleness bites at placement/release vs reach. Only if a concentrated, conditionable failure point appears does a method become worth designing (and the deadline-scheduler graveyard entry would need its revive_if met first).

---

## Ranking

Ranked by (significance × P(real)) / cost-to-verify, all costs are tiny so significance and leverage dominate:

1. **B2 (teacher/capacity ceiling)** — highest leverage: a ≈2–4 GPU-h, zero-training measurement of the teacher (and a 216M student) on our crossed cells could show the whole grounding portfolio is chasing a ceiling, redirecting or killing several focus solutions; strong prior it is real [FACT:arXiv:2611.32206].
2. **B1 (grounding is a reset-frame transient)** — very high P(real) (directly observed across all arms), central to every closed-loop failure, and the oracle-selector test (≈2–3 GPU-h) cleanly splits selection-limited from motor-limited; also exposes the C_plan evaluation gap.
3. **B3 (Robot-init distribution shift)** — near-zero cost, high P(real), novel (COLOSSEUM omits the axis), and charter-aligned with harder benchmarks; lower significance for the *active* grounding goal, which is why it sits below B1/B2.
4. **B4 (text referring-expression boundary)** — certain and important but already in motion (policy-side paraphrase training started), so its marginal information gain from a new thread is lower; the ≈0 GPU-h coverage-boundary quantification is still worth doing.
5. **B5 (async delay penalty)** — real and cheap to probe but off the main thread and with the obvious method angles already in the graveyard; include only the ≈0 GPU-h localization before any method work.

## Parking lot (out of scope / notes)

- **Teacher-exceeding grounding via non-imitation signal.** If B2 shows a teacher ceiling, the only escapes are signals beyond π0.5 behavior (e.g., the training-free grounding-amplification of arXiv:2611.32206 adapted to an int8 head, or reward/preference signal) — these edge toward out-of-scope "new objectives" and should be raised only after B2 [SPEC].
- **Multi-object / compositional referring expressions at test time** (beyond the 10-command LIBERO-Plus vocabulary) is a natural harder-benchmark extension of B4 but exceeds the current Spatial/Object panels [SPEC].