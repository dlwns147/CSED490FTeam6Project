I have everything I need: the supported plan-level mechanism (C-0003), the two unaudited-but-strong closed-loop deficits from E-0010 (C-0018), and five verified citations located this session. Writing the S4 output.

---

# Stage S4 — Mechanism-driven solutions (iteration 2)

## Precondition and conservatism note

[OBS:knowledge/claims.jsonl] The S4 guard is met by **C-0003** (`status: supported`): at the plan level (first 8 actions at reset), name-directed plans require **both** a training distribution where the slot rule carries loss (ρ=0, name⊥slot) **and** decision-frame supervision; UNP-early ρ=0 heads switch on 0.83–0.86 of fresh plan frames across 3 seeds with the history fix, ρ=1 heads 0.00–0.14 [OBS:context/latest_results.md][OBS:experiment/results/gate1_p_reach.txt].

Two honesty flags, so I stay conservative:
1. **C-0003 is plan-level only.** The *closed-loop* extension — the two deficits my solutions target — comes from **E-0010 / C-0018, which is not yet audited** [OBS:knowledge/claims.jsonl line 18]. I therefore tag E-0010 numbers as `[OBS:...]`, not `[FACT]`, and treat the deficit decomposition as a strong working model, not settled.
2. C-0003's own note records *"E-0009 audit failing on provenance only"* [OBS:knowledge/claims.jsonl line 3]. The mechanism direction is robust; the exact audit state is a caveat the reviewer should weigh.

No exploration exception is invoked.

## The mechanism these solutions act on

The deployed Object head reaches the trained **slot** instead of the **named** object when name and slot are crossed [OBS:C-0002]. E-0010 produced the first material closed-loop switch gain but failed to promote, and localized **two separable deficits** [OBS:experiment/results/gate2_p_mix.txt][OBS:experiment/results/gate2_trajectories.txt]:

| Deficit | Evidence (E-0010, UNP arm `hmu`) | Causal reading |
|---|---|---|
| **M1 — later-replan reversion** | per-8-step window share heading to the named object on crossed cells: **0.82 → 0.56 → 0.50 → 0.39 → 0.24**. The name decides the first chunk, then it decays. | [INFER from C-0003] Replans after frame 8 are supervised almost entirely by BCall's slot-consistent pool (demos + original DAgger, ρ≈1). On those frames the slot rule again has ~zero loss, so the name stops being used. P-PHASE, which removed that pool pre-close, *sustained* 50/46/55% [OBS:context/latest_results.md]. |
| **M2 — motor cost of up-weighting** | both trained arms (ρ-independent) lose nominal-A placement **0.74 vs BCall 1.00** (−0.26 [−0.42,−0.10]) and command **362–403 mm** over the first 8 steps vs BCall **181** (expert ~450) [OBS:experiment/results/gate1_p_reach.txt]. | [INFER] The decision frames are up-weighted using the expert's **full action chunk** — direction *and* speed/height/yaw/gripper. Up-weighting imports the expert's motor profile, which is wrong for this low-latency distilled head. |

[INFER] Both deficits have the **same root**: the recipe couples *what to go to* and *how to move* into one supervised target, then up-weights it only at reset. The lever is to **decouple the direction/target signal (take from the decorrelated ρ=0 expert, across the whole pre-close phase) from the motor profile (take from frozen BCall, which already scores 1.00 nominal)**. This is the fallback that P-MIX's prereg named but never ran [OBS:context/selection_line_queue.md line 141]. The four solutions below act on this lever in increasingly different ways; costs are in the E-0010 regime (≈0.5 GPU-h fit + ≈3 GPU-h sim rollout; board gated separately).

Shared diagnostics I will report for every PoC (not just success %): **C_plan** (reset directed-switch), **per-window toward-named share** (M1), **commanded first-8 |d| in mm** (M2), **nominal-A placement** (retention, lower bound vs BCall > −0.05), **closed-loop C** (first certified named lift), and the **named-start → first-lift conversion table** per crossed cell 0B/1A (separates selection from capture, C-0012).

---

## Solution 1 (minimal — loss reweighting) · *Direction/magnitude-factorized co-training* · proposed C-0019

**1. Mechanism targeted & causal chain.** Both M1 and M2. Split each pre-close action chunk into a **direction channel** (unit net-xy heading, or per-step unit direction) and a **profile channel** (magnitude, z, yaw, gripper). Supervise the direction channel from the decorrelated (ρ=0) expert over the **whole pre-close phase**; supervise the profile channel from **frozen BCall on the same states**. [INFER from C-0003] Removing the expert's magnitude from the loss removes the cause of M2; routing *every* pre-close replan's direction target (not just reset) to the decorrelated expert removes the slot-consistent pull from the direction channel that causes M1, while BCall still owns magnitude/grasp.

**2. Minimal form.** No new architecture. Replace the P-MIX expert stream's full-chunk loss with `L = λ_dir·(1 − cos(net first-K xy, ρ0-expert heading)) + λ_prof·‖profile − BCall(state)‖` on pre-close frames; post-close unchanged (BCall pool). Smallest version: reuse the E-0010 pipeline verbatim, flip the loss, single seed, 8k updates.

**3. Strongest baseline + trivial explanation.** Must beat **P-MIX UNP full-chunk** (C 0.21, nominal 0.74) *and* **frozen BCall** (C 0.05, nominal 1.00) — i.e., move up-and-right on the C-vs-nominal plane, not along it. **Trivial confound:** the gain is just "less expert influence." Guard: run a **dose sweep** of plain P-MIX and show the factorized head beats the dose-matched Pareto point; ablate the BCall anchor to prove it carries the retention (not mere down-weighting).

**4. Closest prior work (located this session) + delta.** [FACT:arXiv:2609.38616] *Correcting WHERE, Preserving HOW* (ReGuide) frames exactly WHERE-vs-HOW for VLAs but as a **test-time** wrapper using semantic+geometric **rebinding to external demonstration-supported configurations**; ours is a **training-time factorization of the action vector itself**, needing no external geometry. [FACT:arXiv:2508.13446] CAST improves instruction following by **counterfactual relabeling** of language — it decorrelates at the *label/data* level (what our ρ=0 stream already does); the delta is that CAST does not address the *motor-retention* half, which is our binding constraint M2. [FACT:arXiv:1905.11979] Causal Confusion names the "more information → worse" pathology (here: the slot cue is the nuisance correlate); its fix is targeted intervention/queries, not an action-channel split.

**5. Expected effect & diagnostic.** [SPEC] per-window share flat ~0.6–0.8 across all four windows (vs decay to 0.24); **nominal-A recover to ≥0.95**; **|d| back to ~180–230 mm**; **closed-loop C ≥ 0.35** (vs 0.21/0.05). Headline (named placement) is secondary; the window-share curve and |d| are the mechanism read.

**6. Failure modes / what we learn.** If direction and magnitude are not separable in the flow head's output: either nominal recovers but C stays low (direction washed out) → need an architectural split, or C high but nominal still drops (anchor ineffective) → magnitude is entangled with target. If the reach arrives at the named object but the gripper closes at slot depth/timing → **capture failure after correct selection** (C-0012): the grasp sub-policy is slot-tied, a newly-localized target.

**7. Cost.** ≈0.5 GPU-h fit + ≈3 GPU-h sim rollout + the (replay-cheap) P-REACH plan gate ≈ **~3.5 GPU-h**; +2–3 GPU-h if the dose-sweep confound guard is run. Board gated.

---

## Solution 2 (qualitatively different — inference-time composition) · *Compositional heading steering of frozen BCall* · proposed C-0020

**1. Mechanism targeted & causal chain.** M2 fully, M1 at every replan. Keep **BCall frozen** (nominal 1.00 by construction — M2 cannot occur). At each pre-close decision, sample BCall's chunk, then **rotate/project its xy heading toward the decorrelated UNP head's named direction while preserving BCall's magnitude, z, yaw, gripper timing**. [INFER] The name signal we proved exists in the ρ=0 head's *plan direction* (C-0003) is injected without ever letting the ρ=0 head touch the motor profile.

**2. Minimal form.** **Inference-only composition of two existing checkpoints** — `t2_obj_hmix_unp.pt` (direction) + frozen BCall (profile) — zero training. One scalar steering gain α; evaluate α∈{0.5,1.0} in sim. Direction head need only run on pre-close frames.

**3. Strongest baseline + trivial explanation.** Frozen BCall (C 0.05) and the UNP head alone (C 0.21, nominal 0.74). **Trivial confound:** steering silently scales the reach up (reproducing the expert-like |d| that *itself* lifts switching) — guard by **holding |d| = BCall's** and showing C rises with |d| unchanged.

**4. Closest prior work (located this session) + delta — this is the strongest overlap, stated plainly.** [FACT:arXiv:2611.32206] *Seeing Is Not Reaching* introduces **PSG (Pathway-Separated Guidance)**, a **training-free** method that amplifies the grounding pathway and suppresses the instruction shortcut in **π₀.₅ on LIBERO-PRO Object under Position perturbations**, raising target-reaching 22.0→52.6% and success 16.6→40.8% — the *same teacher, same failure, same benchmark family* as us. [FACT:arXiv:2506.13922] DynaGuide steers diffusion policies at denoising time via an external dynamics model, off-the-shelf base. **Delta:** PSG/DynaGuide operate on a large model's internal attention pathways / a denoising dynamics model; **our target is the deployed 12M flow head on a frozen int8 Hailo-8L encoder, where the grounding pathway may not have survived distillation** (precisely why C-0002 holds). We steer at the **action-heading level** with a cheap learned direction, and the novel contribution is **board-measured real-time feasibility**, not the steering idea. Honest consequence: **PSG/ReGuide are now proper baselines** the CHARTER demands — but neither runs on the Hailo head unmodified, so the on-board comparison is still open.

**5. Expected effect & diagnostic.** [SPEC] nominal = BCall's 1.00 exactly; |d| ~181 mm; C rises to ~0.2–0.4 **iff** the UNP heading transfers off its expert-like states. If it only transfers near reset, per-window share decays like P-MIX → M1 is *coverage*-bound (C-0014), not supervision-bound.

**6. Failure modes / what we learn.** If composed C ≈ BCall: the UNP direction is valid only on expert-covered states (C-0014) or BCall's magnitude overrides the correction mid-approach → a direct coverage result. Two-head latency may break the Pi control deadline — a deployment finding (PoC is sim, so this is flagged not tested).

**7. Cost.** Inference-only on existing checkpoints: **~3 GPU-h sim** rollout, near-zero fit. Cheapest full test.

---

## Solution 3 (qualitatively different — root-cause objective) · *Slot-position invariance / worst-cell penalty* · proposed C-0021

**1. Mechanism targeted & causal chain.** Attacks the *premise* of C-0003 (ρ=0 is needed because at ρ=1 the slot rule has zero loss). Instead of out-competing the slot rule with decorrelated data, **structurally raise its loss**: a gradient-reversal/invariance penalty making the pre-close heading representation uninformative about the trained slot's absolute position, or slot-occupant position-jitter augmentation so slot stops being predictive. [INFER] If the head cannot read slot, it must fall back on the name.

**2. Minimal form.** Add one adversarial slot-position predictor with a gradient-reversal layer (weight β) to the existing recipe; or jitter the slot occupant's xy in the ρ=0 stream. Smallest: β-sweep, single seed, same 8k updates.

**3. Strongest baseline + trivial explanation.** Plain ρ=0 mixing at matched dose (P-MIX/P-DOSE). **Trivial confound:** the penalty collapses to merely up-weighting crossed cells — which is **P-CONF, whose dose-response was flat** (C₀−C₁ = 0 [0,0]) [OBS:context/selection_line_queue.md]. Guard: show the invariance penalty does something the ρ-reweighting did not, at matched crossed-cell weight.

**4. Closest prior work + delta.** Group DRO (arXiv:1911.08731) and JTT (arXiv:2107.09044) — both **ledger-verified, refs.jsonl, iter 0** (not re-fetched this session) — reweight worst-group/high-loss examples; our penalty removes the *feature* the shortcut rides, rather than reweighting examples. [FACT:arXiv:1905.11979] Causal Confusion is the mechanism this directly implements (remove the nuisance correlate), via an invariance objective rather than the paper's intervention/query fix.

**5. Expected effect & diagnostic.** [SPEC] Two informative outcomes: either plan-level C_plan at ρ-matched data **exceeds** plain ρ=0 (invariance adds signal), or — more likely given P-CONF — a **null**, which teaches us the slot shortcut is not an exploitable-feature problem removable by invariance, strengthening the "need a positive decorrelated signal" reading over "remove slot info."

**6. Failure modes / what we learn.** Invariance can degrade nominal placement (slot geometry is legitimately needed for correct-cell grasps) → learn the slot cue is dual-use, not pure nuisance. A flat result cheaply closes a whole branch.

**7. Cost.** New objective + β-sweep: **~4–5 GPU-h** (2–3 short fits + one rollout).

---

## Solution 4 (minimal — schedule/data) · *Phase-uniform decorrelated supervision (M1 isolator)* · proposed C-0022

**1. Mechanism targeted.** M1 only, via **scheduling**. Keep P-MIX's full-chunk expert labels but replace early-weighting (`early_w 8,0.5`, half the mass on frames 0–7) with **uniform weight across all pre-close replan frames**, so every replan is a decision frame.

**2. Minimal form.** A one-flag change to the E-0010 training command; nothing else.

**3. Strongest baseline + trivial explanation.** P-MIX UNP (early-weighted). **Trivial confound:** uniform weighting is just a different effective dose → report matched effective expert share.

**4. Closest prior work + delta.** Decision-/keyframe-focused imitation weighting (noted by Codex round 23 as Wen 2020/2021 — **unverified recollection, not fetched this session**, so not in the refs block). Delta: we spread the weight *across the whole pre-close phase* rather than concentrating on keyframes.

**5. Expected effect & diagnostic.** [SPEC] Later-window shares sustained (~P-PHASE's 50/46/55%) but **nominal still ~0.74** (M2 untouched). This is its purpose: it is a **component isolator** confirming M1 and M2 are separable, not a standalone fix.

**6. Failure modes / what we learn.** If reversion persists under uniform weighting, M1 is not schedule-fixable and is instead the slot-consistent *label source* (supports Sol 1's whole-phase direction routing and P-PHASE).

**7. Cost.** **~3.5 GPU-h**. Can be folded as a cheap pre-check inside Solution 1.

---

## Ranking — by (expected information + significance of delta) / cost

| Rank | Solution | Why / delta significance | Cost (GPU-h) |
|---|---|---|---|
| **1** | **S1 Direction/magnitude-factorized co-training** | Directly implements the mechanism's prescribed fix; resolves *or cleanly localizes* both M1 and M2; delta is a training-time action-space factorization on an edge-distilled head, distinct from ReGuide (test-time, external geometry) and CAST (label-only). | ~3.5 (+2–3 guard) |
| **2** | **S2 Compositional heading steering** | Cheapest; qualitatively different; M2 impossible by construction; yields a board-deployable artifact if it works. Delta is penalized by strong recent overlap (PSG on the same π₀.₅/LIBERO-PRO), but the *distilled-edge, board-measured* axis is genuinely open and PSG/ReGuide become required baselines. | ~3 |
| **3** | **S3 Slot-invariance penalty** | Attacks the root shortcut; a flat result cheaply closes a branch (high info even when negative). Lower delta: adjacent to Group DRO/JTT, and P-CONF's flat dose-response is a cautionary prior. | ~4–5 |
| **4** | **S4 Phase-uniform schedule** | Minimal; high info-per-cost as an M1/M2 separability isolator; not a standalone solution (leaves M2). Best folded into S1. | ~3.5 |

[INFER] Recommended first move: **S1**, with **S4** as its built-in pre-check and **S2** as the near-free parallel inference-only probe; **S3** only if S1/S2 leave the shortcut's removability ambiguous. All four re-use the E-0010 harness and stay within the per-experiment ≤12 GPU-h sim default; any winner must clear the sim closed-loop gates, then HEF plan replay, then the 270-episode board test before it counts as CHARTER success.

## References (verified this session)

```refs-jsonl
{"id":"arXiv:2611.32206","title":"Seeing Is Not Reaching: Instruction Shortcuts Override Visual Grounding in Vision-Language-Action Models","verified":true,"checked_at":"2026-12-02","note":"PSG: training-free pathway-separated guidance; pi0.5; LIBERO-PRO Object/Position 22.0->52.6% reach, 16.6->40.8% success"}
{"id":"arXiv:2609.38616","title":"Correcting WHERE, Preserving HOW: Compositional Generalization for Vision-Language-Action Models via Referential Guidance","verified":true,"checked_at":"2026-12-02","note":"ReGuide: training-free test-time wrapper; semantic+geometric rebinding; frozen policy"}
{"id":"arXiv:2506.13922","title":"DynaGuide: Steering Diffusion Polices with Active Dynamic Guidance","verified":true,"checked_at":"2026-12-02","note":"inference-time steering of diffusion policies via external dynamics model; off-the-shelf base"}
{"id":"arXiv:2508.13446","title":"CAST: Counterfactual Labels Improve Instruction Following in Vision-Language-Action Models","verified":true,"checked_at":"2026-12-02","note":"counterfactual language relabeling; label-level decorrelation; does not address motor retention"}
{"id":"arXiv:1905.11979","title":"Causal Confusion in Imitation Learning","verified":true,"checked_at":"2026-12-02","note":"more info -> worse via nuisance correlate; fix by targeted intervention/queries"}
```

Also referenced from the project ledger (knowledge/literature/refs.jsonl, verified iter 0; not re-fetched this session): Group DRO (arXiv:1911.08731), JTT (arXiv:2107.09044). The keyframe-weighting prior (Wen 2020/2021) is an **unverified recollection** and is deliberately excluded from the refs block.

## Parking lot (out of scope / graveyarded — not proposed)

- **Explicit identity/destination decode-then-feed-forward** (P-SEL/P-ID G-0012, P-DEST-FF G-0011, P-USE G-0004) remains graveyarded; none of the four solutions decode an explicit identity, so no `revive_if` is claimed. S2 uses the ρ=0 head's *action heading*, not a feature-level identity readout — the distinction is deliberate and keeps it out of G-0004's failure.
- **Pi↔server hybrid execution** (G-0013) is PI-closed; not considered.