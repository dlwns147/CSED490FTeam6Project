I've read the observations. Now I'm testing the two stage-1 gaps against them and writing up the result.

**Stage-1 entry 1 (NPU artifact versus policy): mostly undercut by our own data; kept only in a repaired, conditional form.**
- **C-0028 caps the gain.** On the same 210 cells, board minus sim is only −1.0 overall. If the sim screen runs the float encoder, recalibrating the HEF can recover at most about 1 point overall. One fact decides this and I can't verify it from here: whether the sim screen runs the float or an int8-emulated encoder.
- **The board-versus-sim disagreements match the noise floor.** 28 of 210 cells (13%) disagree between board and sim. That is within the 3–17% of cells that flip across three board repeats (E-0025), and sim itself is not deterministic (E-0027). So these disagreements are not evidence that the artifact matters.
- **The original +5 pp per-family threshold can't be resolved.** With 30 cells per family and about 15% discordance, the 95% half-width is about ±14 pp.

What is left is a staged, conditional test that stops cheaply.

**Stage-1 entry 2 (does the student inherit the teacher's robustness?): moved to leads.**
- **Not novel.** SECANT (2021) already trains a student on corrupted inputs against a clean expert's labels, and DMD synthesizes perturbed views with expert relabels.
- **Little to repair.** E-0024 shows no Robot-init pose penalty in sim (60/84 in both arms). The whole board gap to π0.5 on these cells is about 10 of 210 cells. E-0029 found that paraphrase training spreads only 8 cells across six other families.
- **The counterexample survives.** Plain augmentation could make arm A beat arm B on held-out families. Repairing that needs an augmentation-matched arm C, and then the remaining headroom falls below the margin the cells can resolve.

**Alternatives I checked from the observations, and why each failed:**
- **LIBERO-10 deficit (62.9 vs 81.0):** the K1 screen says board contests there need effects of at least 15 pp. The per-task spread in E-0032 (−23 to +29) fits noise at about 10 cells per task.
- **Dynamic F3 failures:** the obvious levers (release commitment, velocity input, foresight heads) are on the do-not-re-propose list.
- **Energy per success against TurboVLA:** this would be a measurement, and the follow-on "give up at the cap" rule would be a heuristic.

```gaps
gaps:
- title: "Does the int8 Hailo-8L artifact, not the policy, carry the Pi student's loss on photometric LIBERO-Plus families?"
  root_question: "For a CNN visuomotor encoder compiled to int8 on a Hailo-8L, does the compiled artifact (its calibration rows) cost closed-loop success on photometric perturbation families, so that recompiling at zero latency cost (rather than retraining) is the fix, by at least 5 pp on those families?"
  contribution: "If WIN: the calibration-state effect reported for Hailo-8/Edge TPU control (21% vs 97%) extends to visuomotor manipulation on a Pi-class NPU. Deployers would audit and calibrate each compiled artifact on family-diverse, student-visited frames, and sim screens on a float encoder would understate board loss on exactly those families. If KILL: for attention-free CNN encoders on Hailo-8L, the int8 artifact is not where Pi-class robustness is lost (G-P2 closed at this scope); robustness work goes to training."
  source_type: "lit-lit, plus a bridge to our board-versus-sim records"
  source: "NeurIPS2026-WS-170031 (Hailo-8: only the calibration states changed, success 96.6% vs 21.4%, 7 of 8 policies; at opt levels 0-1 the first 64 rows set the ranges). Removing it removes the hypothesis. arXiv:2611.32718 (CNN student on Hailo-8L, chip replay vs float Pearson 0.99995; emulator false alarm). Removing it removes the rival's same-chip evidence and the 'replay on chip, not emulator' design of step 1. arXiv:2508.19600 (diverse calibration does not reliably improve robustness). Removing it removes the rival's prediction for step 2. C-0028 (board-minus-sim −1.0 overall, 28/210 cells discordant). Removing it removes the ceiling check at step 0. E-0025 / E-0027 (board repeat flips 3-17%; sim not deterministic). Removing them removes the noise floor used for precision."
  first_pass: "stage-1 entry 1. The observations bound the recoverable gain (C-0028) and show that per-family 30-cell contrasts cannot resolve 5 pp. Repair: a staged design with a step-0 ceiling check and an on-chip replay gate before any board contest; the endpoint is pooled over the predicted families."
  thesis: "G-P2 (sim-to-board gap of π0.5 to NPU-CNN distillation); new: whether the deployment-instance account holds for CNN visuomotor encoders"
  hypothesis: "The Hailo-8L int8 ranges are set by 64 clean calibration frames. Lighting, background and noise perturbations push early-layer activations outside those ranges, so clipping and saturation corrupt features. Prediction: on-chip error per family (HEF vs float encoder features, and the first-chunk action error of the same head) is at least 2x larger on {light, background, noise} than on {clean, language, robot-init}. Recompiling the same graph with 64 rows drawn across families and student-visited states recovers at least 5 pp of board success on those 3 families (90 cells)."
  rival: "The benign-int8-CNN account (2611.32718, Go1 int8 ≈ fp32) plus the coverage account (Ash, RageVLA): on-chip error is small and flat across families, and the family losses are the policy's, present identically on the float encoder. Counterexample: the rival is true, but step-2 board arms differ by +6 pp on the 3 families through repeat noise (E-0025 flips up to 17%). The WIN excludes this because it also requires step 1 to show localized error (≥2x, ≥0.1 action std) before step 2 runs, and a paired lower bound above 0 at two draws per cell. Under the rival step 1 is flat, so WIN cannot fire. Second counterexample: the error is localized but behaviour does not change (2508.19600). Step 2's upper bound below +5 pp then gives KILL for the recalibration recipe, recorded as 'real error, no behavioural effect'."
  estimand: "Paired board success difference, recalibrated HEF minus current HEF, pooled over the light, background and noise cells of the Q-Pi39 panel (task-cluster bootstrap)"
  poc: "Step 0 (no run, feasibility): confirm whether the sim screen runs the float or the int8-emulated encoder. If float, read per-family board-minus-sim from the C-0028 data. If no predicted family shows board−sim ≤ −7 pp, KILL here (the ceiling is below the margin). Step 1 (≤1 board-h): 64 frames per family × 7 families from the panel cells, current HEF on the chip vs float encoder, feature cosine and head first-chunk action error in units of action std. Step 2 (only if step 1 localizes, ≤ about 6 board-h): the same graph recompiled with family-diverse / student-visited calibration rows (same 64-row count, same opt level). 90 predicted-family cells × 2 draws × 2 arms on the fast chain, paired by cell and seed, plus 120 other cells × 1 draw per arm as a no-harm check. No GPU training; under 1 CPU-h to compile."
  win_kill: "WIN: step 1 localized (≥2x error ratio and ≥0.1 action std on the predicted families), AND step 2 gives recalibrated − current ≥ +5 pp on the pooled 3 families with a 95% lower bound above 0, AND no worse than −3 pp on the other cells. Then the recalibrated artifact becomes the method in use, and the sim screen gains a per-family on-chip replay check. KILL: step 0 ceiling below 7 pp, or step 1 flat, or step 2 upper bound below +5 pp. Then the current HEF is kept, G-P2 closes for CNN encoders on Hailo-8L, and D1 effort goes to training. Basis for 5 pp: the smallest per-family change that moves the board panel past the incumbent's margin (187/210 vs 172/210 in E-0029 was +7 pp). Inconclusive (interval spans 0 and +5) is allowed and reported as such."
  arithmetic: "Both arms: the same 9.5M-parameter int8 graph, 8 bits per weight and activation, the same Hailo-8L latency (27-32 ms per decision including the head), the same 12M head, NFE 4. Precision: about 15% discordance (borrowed from E-0025 board repeats and the C-0028 board-sim discordance on Spatial cells), 180 paired episodes, half-width ≈ 1.96·sqrt(0.15/180) ≈ 5.6 pp unclustered; with only 3 family clusters a cluster bootstrap is unstable, so pair by cell with task clustering (10 tasks). Board time: about 30-40 s per Spatial episode (not verified) × (360 + 240) ≈ 5-7 h. Within the 12 board-h cap."
```

leads:
- Teacher-labelled perturbation distillation transferring to held-out families: dropped. SECANT and DMD are precedents. The headroom against π0.5 is about 10 of 210 cells, E-0029 showed thin spillover, and an augmentation-matched arm would likely tie.
- Robot-init: in sim our student shows no pose penalty (E-0024, 0.00 pp), while LIBERO-Plus models trained on perturbed data stay at 21–42%. G-PSMR (Entropy 28:975) attributes Robot-init loss to the proprio token. Open question: does a small distilled student escape it by depending less on proprioception? Protocols differ (warning P2); the fact needed is whether our head takes proprio input at all.
- C-0028 / E-0025: whether the 13% board-versus-sim cell disagreement is the same cells repeatedly (artifact) or random cells (nondeterminism) can be read from repeat data. Risk: the gate may count it as evaluation defence.
- F3 dynamic: in 38 of 49 failures the release comes within 0.5 s of a receptacle reversal, with no speed-proportional lag. The levers are fenced (release commitment, velocity input).

```searches
searches:
- {query: "DAgger on perturbed observations versus image augmentation held-out visual perturbation generalization imitation learning policy distillation 2026", where: "web / arXiv", hits: ["arXiv:2603.04845 DRAIL", "Diffusion Meets DAgger (DMD)", "arXiv:2110.07668 SECANT", "arXiv:2411.04919 Stem-OB"], open: "no head-to-head of on-policy teacher relabelling under perturbation vs augmentation on held-out perturbation families"}
refs:
- {id: "arXiv:2110.07668", title: "SECANT: Self-Expert Cloning for Zero-Shot Generalization of Visual Policies", url: "https://arxiv.org/pdf/2110.07668.pdf", checked: "2026-12-13"}
- {id: "arXiv:2603.04845", title: "DRAIL (region-aware augmentation for diffusion-policy controllers)", url: "https://arxiv.org/html/2603.04845", checked: "2026-12-13"}
papers:
- {id: "arXiv:2110.07668", title: "SECANT: Self-Expert Cloning for Zero-Shot Generalization of Visual Policies", date: "2021-06", result: "expert on clean observations, student on heavily corrupted ones imitating the same actions; zero-shot transfer to unseen visual environments", assumption: "action labels are invariant to the visual corruption", endpoint: "return / success in unseen visual environments", open: "no on-policy perturbed-state labelling; no robot-init / layout families", contradicts: ""}
```

**What I could not verify:**
- Whether the sim screen runs the float or an int8-emulated encoder.
- The per-family board-minus-sim numbers behind C-0028.
- Board time per Spatial episode.
- The full methods of the NeurIPS workshop paper; I read only its abstract page, which doesn't say what kind of calibration states were used.
- DMD's date and venue.

Sources:
- [Same Policy, Different Artifacts (NeurIPS 2026)](https://neurips.cc/virtual/2026/170031)
- [Seeing to Drive on a Single Board (arXiv:2611.32718)](https://arxiv.org/html/2611.32718v1)
- [YOLO INT8 calibration study (arXiv:2508.19600)](https://arxiv.org/html/2508.19600v2)
- [SECANT (arXiv:2110.07668)](https://arxiv.org/pdf/2110.07668.pdf)
- [DRAIL (arXiv:2603.04845)](https://arxiv.org/html/2603.04845)
- [Stem-OB (arXiv:2411.04919)](https://arxiv.org/pdf/2411.04919)
