## K1

- **title:** Does generic photometric calibration beat the vendor's strongest Hailo-8L compile recipe on photometric LIBERO-Plus families?
- **Original field decision.** A Pi-class NPU deployer has to choose where to spend the next effort on robustness, and it is a choice between two recipes. One is a compile recipe: a calibration source plus compiler optimization level, which costs no latency. The other is retraining. The rival that makes this matter is the one the gates named. Ordinary on-policy (student-visited) calibration, or the vendor's high-level recipe, may already remove the deficit. In that case family-diverse calibration is a known remedy, not a finding. This is a replacement question and gets valued afresh. It is no longer "is the artifact the cause". It is a method contest between compile recipes at matched latency.
- **root_question:** For a CNN visuomotor encoder on Hailo-8L, does adding generic photometric augmentation to the calibration rows beat the strongest test-independent vendor recipe (at least 1,024 student-visited rows, highest optimization level with fine-tuning) by at least 8 pp on photometric LIBERO-Plus families, at identical latency?
- **contribution:** If it wins, Pi-class deployers would calibrate on augmented student-visited frames and keep the retraining effort for other families. If the vendor recipe ties it, the practice is "use the vendor's strong recipe", and the 64-row clean build is retired as the incumbent. If neither beats the 64-row build, compile recipes are retired as a robustness lever for this checkpoint and panel, scoped to the recipes tested.
- **source_type:** lit-lit, plus a bridge to our records
- **source:**
  - NeurIPS2026-WS-170031: calibration states alone moved Hailo-8 control success from 21.4% to 96.6%, and the first 64 rows set the ranges at optimization levels 0–1. Removing it removes the premise that the recipe can matter.
  - arXiv:2611.30178 (LoopQ): on-policy calibration helps ultra-low-bit GR00T. Removing it removes the on-policy arm's grounding.
  - arXiv:2611.32718: a CNN on Hailo-8L matches float on in-distribution frames. Removing it removes the benign-int8 rival.
  - arXiv:2508.19600: mixed degraded calibration is unreliable in open-loop detection. Removing it removes the tie prediction for the augmented arm.
  - Hailo community and quantization-scheme pages: at optimization level 2 or higher the compiler expects at least 1,024 diverse rows, and fine-tuning defaults to a 2,048-row set and needs a GPU. Removing them removes the definition of the strongest eligible vendor recipe.
  - E-0031: 10.9 s per deployed episode on the fast chain, which sets the cost.
- **first_pass:** stage-1 entry 1, repaired.
- **thesis:** G-P2, as a method contest instead of a cause.
- **hypothesis:** The Hailo int8 ranges are set by clean rows. Photometric shift, such as brightness or contrast change, pushes early-layer activations beyond those ranges, so features are clipped. Predictions:
  - Adding photometric-augmented rows (brightness and contrast jitter only, the same total row count as the vendor recipe) cuts the clipped-activation fraction on the lighting and background families by at least half.
  - Board success on those families rises by at least 8 pp over the vendor recipe.
  - The noise family, which is a held-out shift type that this augmentation does not cover, does not improve.
- **rival:** Ordinary visitation mismatch plus vendor-grade compilation (2611.30178, 2508.19600). It predicts that arm B beats the incumbent A and arm D ties B, with no photometric-specific gain. Counterexample: the rival is true and D−A is +9 pp. The WIN does not fire, because the WIN compares D with B, and the recipe selected is B. Second counterexample: B and D both beat A by +6 pp. Then the margin on D−B is not met either, and the shipped recipe is whichever is cheaper to build.
- **estimand:** Paired board success difference, D minus B, pooled over the photometric Spatial cells. Secondary reads: B minus A (what the vendor recipe buys), and the clipped-activation fraction per family.
- **poc:**
  - **Arms (same graph, 8-bit, same latency):**
    - A: the incumbent 64-row clean build.
    - B: at least 1,024 student-visited rows from training-distribution frames (not LIBERO-Plus frames), highest optimization level with fine-tuning.
    - D: identical to B, but half the rows get generic photometric augmentation (brightness, contrast, colour jitter), drawn without reference to the Plus renderer.
  - **Step 0 (records, no run).** Three facts, each with its cheapest check. They are missing from the packet, so I could not check them.
    - What calibration set and optimization level the incumbent was built with. Read the build manifest.
    - Per-family board success on the lighting and background families from Q-Pi39.
    - Whether the encoder graph compiles at the higher level and fine-tuning on the existing compile setup.
  - **Step 1 (about 1 board-h plus about 1 CPU-h off-board).**
    - Off-board: compute the clipped-activation fraction per layer per family in float, using each build's ranges.
    - On the chip: compare A, B and D against the float encoder on 64 frames per family, using first-chunk action error in action std.
  - **Step 2 (board).** 210 Spatial cells × 2 draws × 3 arms = 1,260 episodes, about 3.8 board-h at 10.9 s each. Pair by cell and draw seed. Primary: the 90 photometric cells. No-harm check: the other 120 cells. No GPU training.
- **win_kill:**
  - **Gate.** Stop after step 0 if the photometric families show a shortfall against π0.5 below 8 pp, since there is nothing to recover. Stop after step 1 if on-chip error is flat across families, below 0.05 action std for A, B and D alike. A flat result leaves the contrast unrun and says nothing about behaviour. It is a feasibility result for this panel, not a finding.
  - **WIN:** D − B ≥ +8 pp on the photometric cells with a 95% lower bound above 0, and no worse than −3 pp on the other cells. D becomes the compile recipe, and augmented calibration rows become a build step with an on-chip replay check.
  - **Tie, B ≥ A + 5 and |D − B| < 8:** ship B, the cheaper recipe, and retire the 64-row incumbent and the family-diverse requirement.
  - **KILL:** B − A and D − A both with upper bounds below +5 pp. The 64-row build stays and compile-side recipes are retired as a robustness lever, scoped to these recipes, this graph and this panel.
  - **Inconclusive:** an interval spanning 0 and +8. Report it and change nothing. The unclustered half-width on 180 photometric episodes is about ±5.6 pp, so only an effect of about 8 pp or more is resolved. The task-clustered interval is likely wider and I could not verify it.
  - The 8 pp margin is chosen because the whole board gap to π0.5 on the 210 cells is 4.8 pp, so a pooled +5 pp gain is not attainable. Any gain has to be concentrated in the affected families.
- **arithmetic:**
  - **Build cost:** each arm is the same 9.5M int8 graph at 8 bits per weight and activation, with identical 27–32 ms latency and the same 12M head. B and D cost the same, about 1 CPU-h each. Fine-tuning needs a GPU, and I did not check its runtime on gs09.
  - **Board time:** 1,260 episodes × 10.9 s ≈ 3.8 h (E-0031, deployed episodes only). Before development and repeat overhead, this projection is well under the 12-hour cap.
  - **Precision:**
    - Discordance of about 15% is borrowed from E-0025 and C-0028 on Spatial cells.
    - On 180 photometric episodes per pair that gives ±5.6 pp unclustered.
    - It is not established across the ten task clusters.

```repair
repair:
- {id: "K1", answers: ["Ordinary on-policy visitation mismatch satisfies both localized error and a recalibration gain -> arm B (student-visited rows at the vendor's strongest recipe) is the comparator, and WIN is D − B, so visitation mismatch cannot satisfy it", "Float-gap ceiling is unjustified -> removed; replaced by a recoverable-headroom check against π0.5 on the photometric families (step 0)", "Leakage: calibration frames from the evaluated Plus families -> rows come from training-distribution student-visited frames plus generic augmentation; the noise family is a held-out shift type", "The vendor recipe is free and may recover the gain -> B is the vendor recipe (at least 1,024 rows, highest level, fine-tuning); the contest selects it on a tie", "Combined intervention cannot attribute the cause -> the cause is a secondary read (clipped-activation fraction); WIN is method-only", "Clustered precision not established -> stated as unverified; only effects of about 8 pp are resolved and the interval can be inconclusive", "Sim float/emulated premise unknown, step 1 should come first -> step 0 and step 1 gate the board contest"], changed: "From a causal attribution test to a three-arm compile-recipe contest at identical latency, with the vendor-strong student-visited recipe as the comparator and a stated outcome for every recipe", dropped: ""}
```

```searches
searches:
- {query: "arXiv 2611.30178 Quantizing in the Loop drift-aware ultra-low-bit VLA", where: "arXiv abstract page", hits: ["arXiv:2611.30178 Quantizing in the Loop: Drift-Aware Ultra-Low-Bit Vision-Language-Action Models"], open: "the abstract page does not show the calibration ablation; weights and calibration are GPU kernels, not an NPU compiler"}
- {query: "Hailo Dataflow Compiler optimization level 2 3 quantization-aware fine-tuning bias correction equalization calibration set size 1024 accuracy", where: "web (Hailo community and quantization-scheme pages)", hits: ["Hailo Quantization Scheme", "community.hailo.ai: DFC optimize using only 64 / ~300 pictures for calibration", "community.hailo.ai: Hef conversion ideal number of images"], open: "official DFC guide not retrieved; the defaults in the community sources conflict (1,024 / 2,048 / 256); no robustness-under-shift data"}
refs:
- {id: "arXiv:2611.30178", title: "Quantizing in the Loop: Drift-Aware Ultra-Low-Bit Vision-Language-Action Models", url: "https://arxiv.org/abs/2611.30178", checked: "2026-12-13"}
- {id: "hailo:quantization-scheme", title: "Hailo Quantization Scheme", url: "https://hailo.ai/de/developer-zone/training-and-support/hailo-quantization-scheme-2/", checked: "2026-12-13"}
papers:
- {id: "arXiv:2611.30178", title: "Quantizing in the Loop: Drift-Aware Ultra-Low-Bit Vision-Language-Action Models", date: "2026-11", result: "LoopQ: on-policy calibration states plus readout-aligned fine-tuning; GR00T N1.7 at 2 bits 60.4% LIBERO-Plus vs 61.8% full precision; π0.5 at 1 bit 80.0%; real Piper arm within one success per task", assumption: "calibration states from the quantized policy's own rollouts reduce shift", endpoint: "LIBERO-Plus and LIBERO success; Jetson AGX Thor kernels", open: "no NPU compiler; the calibration ablation was not visible on the abstract page; no photometric-family breakdown", contradicts: ""}
```

**Not verified:**
- The incumbent's calibration provenance, its optimization level, and the per-family Plus headroom on the photometric families. None of these is in the packet.
- Whether the encoder graph compiles at the higher level with fine-tuning, and how long fine-tuning takes.
- The official Hailo compiler guide. The row-count defaults come from forum and vendor-page snippets that disagree.
- Clustered precision across the ten task clusters.
- The 10.9 s per episode cost. It comes from the gate's reading of E-0031 and covers deployed episodes only.

Sources:
- [Quantizing in the Loop (arXiv:2611.30178)](https://arxiv.org/abs/2611.30178)
- [Hailo Quantization Scheme](https://hailo.ai/de/developer-zone/training-and-support/hailo-quantization-scheme-2/)
- [Hailo community: DFC with 64 / ~300 calibration pictures](https://community.hailo.ai/t/dfc-optimize-using-only-64-300-pictures-for-calibration/16924)
- [Hailo community: HEF conversion ideal number of images](https://community.hailo.ai/t/hef-conversion-ideal-number-of-imagespose-estimation-hef-conversion-worse-performance-with-more-calibration-images/14842)
- [Same Policy, Different Artifacts (NeurIPS 2026)](https://neurips.cc/virtual/2026/170031)
