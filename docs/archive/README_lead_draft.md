## What this project shows (2026-11-22, independently reviewed before publication; the claims table has the evidence)

1. **A whole robot policy runs at ~45 ms per decision on a Pi 5 + Hailo-8L (≈ $130-150).**
   - It is a 9.5M NPU encoder plus a 12M flow head.
   - The chip's time per frame follows compiled bytes: ≈ 0.6 ms per MB, r = 0.998 over 7 CNNs, predicted before measuring twice. A ViT-B misses the rule by ~30%.
   - On the same board, SmolVLA (450M) needs 30 s per decision as run (FP32 on the CPU, unoptimised), or ~21 s even with its ViT on the NPU.
   - TurboVLA (216M) needs 1.18 s CPU-only, and an estimated ~0.35-0.4 s with its vision on the NPU. Its DINOv3 backbone would not compile for the Hailo.

2. **In this moving-object benchmark, being fast mattered much less than it first appeared.** The simulated belt keeps pushing a bowl after the gripper has closed on it, so a policy that pauses to think can lose the bowl to the belt. On a *release belt*, which lets go once the gripper closes, with no exclusion:
   - **TurboVLA at 1.2 s per decision** (CPU-only, stop-and-think; fresh belt seeds; ours = shipped seed 0): **no significant difference.** 10 cm/s random belt −2.0 [−10.0, +6.0]; 5 cm/s back-and-forth +3.5 [−4.5, +12.0].
   - **TurboVLA at ~0.35 s** (10 cm/s, original seeds, ours pooled over 3 training seeds): **ours trails**, −5.8 [−11.2, −0.3] (pre-registered arm, p = 0.04; per arm −7.4 [−13.3, −1.8]). It is not significant after Holm over an earlier 7-comparison family (p = 0.075), but that family was fixed after this result. 5 cm/s was not run on the release belt.
   - **Our own delay** (async, i.e. keeps moving; 10 cm/s, shipped seed, one cell, no pre-registered rule): raising it from 0.1 s to 0.4 s costs −5.0 [−10.0, −0.5] points (−3.5 per arm). The stop-and-think cells are pending [g124c].
   - The large latency effects reported earlier (our "fast beats big" margins, the latency-law fit) were measured on the standard belt and are contaminated by this artefact. How much of them it explains is pending g124c.
   - The TurboVLA CPU-only contrast (15% on the standard belt → 60% here) also changes seed set and normalisation stats, so it is not a clean measure of the artefact.

3. **The one robust baseline win is against SmolVLA, and it is a checkpoint comparison, not a speed one.** SmolVLA (`smolvla_libero` as released; 73% on still Spatial bowls) was given zero latency and every-step replanning.
   - **Release belt** (fresh seeds, no exclusion, shipped seed): ours leads by +20.5 [+13.0, +28.5] at 10 cm/s and +16.5 [+9.5, +23.5] at 5 cm/s. Earlier release-belt runs on the original seeds gave +23 to +28 from 2.5 to 10 cm/s.
   - **Standard belt** (8 seeds, per-arm exclusion): +26.7 at 5 cm/s, +20.1 at 10 cm/s.

4. **MINERVA (0.54M, run at our delay; its Pi time was not measured):** release belt 10 cm/s +3.0 [−1.5, +7.5], 5 cm/s back-and-forth +12.0 [+6.0, +18.5]. The pre-registered win (CI > 0 at both speeds) is **withdrawn**. On the standard belt the margin was mostly our training recipe.

5. **What size and language buy on LIBERO:**
   - Among the 4 policies tested, size does not predict success. MINERVA beats ours on LIBERO-10 by 11 points (−11.3 [−19.0, −4.1]); neither its data weighting nor its execution explains why.
   - Rewording the instruction breaks ours (92 → 37%) and SmolVLA (74 → 9%). TurboVLA holds 86% and relies on the text much less: 73.5% with a blank instruction.
   - A 33M sentence encoder that maps a rewording to the nearest known task gets 34/40 on a fresh blind set. That puts ours at an estimated ~79% (arithmetic, not run closed-loop), below its 85% kill line.
   - No strong large VLA (π0, OpenVLA-OFT) was run.

6. **Training results** (all on the standard belt; each needs a release-belt check):
   - Moving-belt self-imitation helps ours: +11.0 [+0.1, +21.8] at 10 cm/s vs. no self-imitation (g91). On the unseen axis at 5 cm/s it gives +8.4 [+3.7, +13.5], while the trained-axis random cell in the same test gives only +2.7 (n.s.).
   - One round on TurboVLA: +4 / +5 over a demo-only fine-tune of equal budget, n.s.
   - Training at the board delay did not matter.
   - Beyond self-imitation, each further 10 cm/s fix gave < +5 points (S2 mode 2's interval reaches +10.9): co-motion, a privileged close gate, a forced close, a missed-grasp retry, more self-imitation rounds and data weighting.

**Lesson for the benchmark.** We found this late.
- The release belt was built on 2026-11-18, and the SmolVLA comparison was checked on it then (still ahead).
- The TurboVLA, MINERVA and latency comparisons were only re-run on it from 2026-11-21 (g117p) and 2026-11-22 (g121, g124).
- Latency studies on conveyor tasks should report results both with and without release at the grasp. Whether a real belt drags a closed but unlifted object depends on grip and friction, which this simulation does not validate.
