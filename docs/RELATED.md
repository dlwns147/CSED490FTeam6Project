# Related work and where we can beat it

Checked on arXiv on 2026-11-13. The area is busy. Every paper below runs on server GPUs (H100 / RTX 4090); none measures on edge hardware.

| Paper | What it does | Overlap with us |
|---|---|---|
| [Real-time chunking, RTC](https://arxiv.org/abs/2506.07339) (Black et al., 2025) | Asynchronous chunks; the committed prefix is pinned by inpainting at inference | Our `--inpaint` hard-pinning is its simplest variant |
| [Training-time RTC](https://arxiv.org/abs/2512.05964) (Black et al., Dec 2025) | Simulates delay during training and conditions on the committed prefix; beats inference-time RTC at delay ≥ 2 | **Baseline we reimplement (g25)** |
| [REMAC](https://arxiv.org/abs/2601.20130) (Jan 2026) | Masked action chunking, prefix-preserving sampling | Same family as RTC |
| [DynamicVLA](https://arxiv.org/abs/2601.22153) (Jan 2026) | VLA for moving objects; frames it as a perception-execution mismatch | Same problem |
| [Pace-and-Path correction](https://arxiv.org/abs/2605.11459) (May 2026) | Training-free fix for VLAs being blind to motion within a chunk | Agrees with our finding that no policy aims ahead |
| [Reflex / ReflexBench](https://arxiv.org/abs/2608.14379) (Aug 2026) | Reaction-critical benchmark; simulator decoupled from control, configurable latency | Same harness idea |
| [RAVEL](https://arxiv.org/abs/2609.34170) (Sep 2026) | Asynchronous rolling inference for flow VLAs | Execution strategy |
| [VLALagBench](https://arxiv.org/abs/2611.03103) (Nov 2, 2026) | Latency × speed × sync/async benchmark | Close to our delay study |
| [What makes a VLA reactive?](https://arxiv.org/abs/2611.15491) (Nov 11, 2026) | π0.5: methods that keep the trajectory continuous beat methods that only cut latency | Overlaps our delay findings |
| [LIBERO-Dynamic](https://renshaojie233.github.io/LIBERO-Dynamic/) | Moving-object LIBERO with latency | Same benchmark idea |

### Added 2026-11-20 (web search; numbers self-reported, not yet checked against the papers)

| Paper | What it does | Relevance to us |
|---|---|---|
| [DSDyn-VLA](https://arxiv.org/html/2609.39198) (Sep 2026) | Dual-stream dynamic manipulation: motion perception, future awareness, real-time correction; reports > 97% at its highest simulated delay, where RTC and VLASH degrade | The direct competitor on moving objects; its motion stream is the "new action design" we have not tried |
| [Intercepting the Future](https://arxiv.org/html/2606.02486) (Jun 2026) | Latent predictive world model for dynamic VLA manipulation, ~158 ms per step | Prediction instead of reaction; GPU |
| [Physics-aware SE(3) forecasting](https://arxiv.org/pdf/2610.17843) (Oct 2026) | Object-centric forecasting with contact-time prediction for dynamic grasping | Matches our finding that grasp timing, not latency, is the problem |
| [Characterizing VLAs across XPUs](https://pith.science/paper/2604.24447) (Apr 2026) | Backbone compute-bound, action expert memory-bound; up to 6× on edge NPUs | Agrees with our chip finding (time follows bytes) |
| [ActionFlow](https://arxiv.org/html/2512.20276), [EcoVLA](https://arxiv.org/pdf/2608.15502), [Embodied.cpp](https://arxiv.org/pdf/2607.02501) | Edge pipelining, device-edge co-inference, portable runtime | Edge VLA systems; none on a Pi + Hailo |
| [TurboVLA](https://arxiv.org/pdf/2607.27205) (0.2B), SwiftVLA (0.45B), GigaBrain-0-Small (0.4B), NanoVLA, CoTinyVLA, [EdgeVLA](https://arxiv.org/html/2507.14049v1) | Compact VLAs (TurboVLA: 97.7% LIBERO, 31 ms on an RTX 4090) | Still 10-20× our 21.5M parameters and GPU-timed |
| MINERVA (0.54M parameters) | Capacity study: 95.1% on the four LIBERO suites, saturating near 1M parameters | Strongest support for "small is enough" on static LIBERO; it does not test moving objects or a board |
| [πRL](https://arxiv.org/html/2510.25889v2), [FPO](https://arxiv.org/pdf/2510.09976), [ReinFlow](https://arxiv.org/html/2505.22094v7), SimpleVLA-RL | Online RL for flow / VLA policies (πRL: π0 57.6 → 97.6% on LIBERO from few-shot SFT) | Our PPO was null at 10 cm/s; they start from weak few-shot policies on static tasks with far larger budgets |
| [VLALagBench](https://arxiv.org/pdf/2611.03103) (listed above) | Finds 100 ms of latency can nearly halve moving-target success, and the loss is at pickup | Our zero-latency test says the opposite for a small policy: removing latency changes nothing (Q11) |

## Baselines we run in our harness (same scenes, same seeds)

| Baseline (source) | What it is | Status |
|---|---|---|
| Synchronous vs. asynchronous execution (VLALagBench, "What makes a VLA reactive?") | stop-and-think vs. keep executing | done (g13, g19) |
| Inference-time RTC (Black et al. 2025), hard-pinning variant | pin committed actions at inference | done (g19, g20, g25) |
| **Training-time RTC** (Black et al., Dec 2025) | simulated delay + prefix conditioning in training | done, 2 seeds (g25) |
| **ACT temporal ensembling** (Zhao et al. 2023, arXiv 2304.13705) | replan every step, average overlapping chunks, weights exp(-0.01·k) | done (g31), `--ens` |
| **Bidirectional decoding, backward coherence** (Liu et al. 2024, arXiv 2408.17355) | sample 8 chunks, keep the one closest to the old plan | done (g31), `--bid` |
| SmolVLA (0.6B), at its measured Pi latency and with instant inference | the off-the-shelf small VLA | done (g8, g9) |
| **Small standard encoders: MobileNetV2, ResNet-18** (ImageNet) | the obvious alternative to distillation | done (g30) |
| Lower resolution / truncated ResNet-50 | naive compression | done (g11) |
| Velocity-based motion correction (the idea behind Pace-and-Path correction), **oracle upper bound** | arm co-moves with the object using its true velocity (`--ff`) | done (g58, powered g60): **closed**. Half co-motion with the true velocity: −2.6 at 10 cm/s (interval −8 to +3, n≈410 per arm; the earlier +8 was noise), +5.6 at 5 cm/s back-and-forth (+1 to +10); full co-motion −13. Fewer late closes, but more drops at 10 cm/s |
| REMAC, RAVEL, DynamicVLA | need their models or large VLAs | not run; cited |
| **MINERVA** (0.54M; arXiv 2609.03715), official LIBERO checkpoint, served in our harness | its published execution (replan every step, ensembling) at delay 0 and at our board delay 2 | **done (g88, 2026-11-20):** ties ours on still (+1.5 to +2.5, n.s.); ours +13 to +22 on moving objects, all intervals above 0 |

## Results against the baselines

![baselines](../figures/baselines.png)

**Execution methods, same policy and scenes** (success %, still / 5 cm/s, collision episodes excluded):

| Method | delay 2 (board) | delay 6 |
|---|---|---|
| plain (fine-tuned control) | 82 / 67 | 78 / 50 |
| ACT temporal ensembling | 92 / 64 | 88 / 56 |
| bidirectional decoding | 82 / 64 | 78 / 55 |
| training-time RTC, 2 seeds | 84 / 64 | 81 / 66 |
| **self-imitation (ours)** | **92 / 77** (3 seeds) | 82 / 60 (1 seed) |
| ours + ACT | 92 / 72 | **90 / 72** |

At the board's delay, ours leads every execution method on moving objects by 10-13 points. At delay 6, the execution methods start to help, and ours + ACT is best.

**Encoders, same policy recipe, before self-imitation** (still / 5 back-and-forth / 5 random / 10 random):

| Encoder | params | chip ms/frame | success |
|---|---:|---:|---|
| ResNet-50 (deployed) | 23.5M | 20.5 | 77 / 59 / 59 / 39 |
| MobileNetV2 (ImageNet) | 2.2M | 4.8 | 77 / 63 / 56 / 32 |
| ResNet-18 (ImageNet) | 11.2M | — | 73 / 56 / 56 / 38 |
| ResNet-50x4 (big) | 65.6M | 57.2 | 80 / 62 / 73 / 49 |
| **distilled student (ours)** | 9.5M | **9.9** | **85 / 69 / 64 / 40** |

Standard small encoders match the deployed ResNet-50 but not the big one. The distilled student sits between the two, closer to the big encoder. With self-imitation it is within about 2 points of it (3 seeds).

## Where we can't win

The best success on their benchmarks with 3B-parameter VLAs on H100 servers and real robots.

## Where we can win: the $100-board budget

1. **Their models don't run in real time on the Pi.** SmolVLA (0.6B) needs 30 s per decision. No execution trick fixes a 600-step delay: 2-4% on moving objects.
2. **Their cost model is wrong for this chip.** The Hailo-8L reloads weights every frame, so latency follows model bytes, not compute (r = 0.97 vs. 0.65). Lower resolution saves nothing.
3. **At the delays the board actually has (2-3 steps), execution strategy barely matters.** Data does: self-imitation gives +15, hard pinning +4.
4. **One controller for the whole delay range:** keep executing, pin the committed prefix, or stop and think, chosen from the measured delay.

## Head-to-head (g25): training-time RTC vs. ours, same scenes

`rn50sp` policy. Success %, still / 5 cm/s. Belt-collision episodes excluded. n≈42-50 per cell (±14).

| Variant | delay 2 | delay 4 | delay 6 | delay 8 |
|---|---|---|---|---|
| same extra fine-tuning, no RTC (control) | 82 / 67 | 82 / 60 | 78 / 50 | 58 / 48 |
| + hard pinning | 82 / 60 | 88 / 74 | 76 / 62 | 62 / 47 |
| training-time RTC (2-seed mean) | 84 / 64 | 84 / 66 | 81 / 66 | 70 / 59 |
| **self-imitation (ours)** | **92 / 81** | **90** / 62 | 82 / 60 | 80 / 63 |
| self-imitation + hard pinning | 84 / 81 | 86 / 56 | 82 / 64 | 82 / **69** |
| self-imitation + training-time RTC | 94 / 71 | 86 / 67 | 88 / 65 | 82 / 60 |

- **At the board's delay (2): ours 92/81 vs. training-time RTC 84/64.** Training-time RTC equals the control there and helps only at delays of 6-8 (+11 to +16 at 5 cm/s).
- **Stacking either execution fix on self-imitation adds nothing** at delays of 2-6.
- **Seed check (g27):** self-imitation, 3 seeds, still / 5 cm/s: delay 2: 92 / 77, delay 4: 89 / 71. Training-time RTC, 2 seeds: 84 / 64 and 84 / 66. Self-imitation wins at the board's delays in every seed.

## Grounding supervision for object identity (checked 2026-11-29, for P-GND)
- **ReconVLA** ([arXiv 2508.10333](https://arxiv.org/abs/2508.10333), AAAI-26). Finds that VLA attention is dispersed rather than on the target. It adds an auxiliary reconstruction of the gaze region as implicit grounding. Our probe finds the same symptom in a 12M head, in a stronger form: the attention sits on the background and ignores the words.
- **Gaze-Regularized VLA** ([arXiv 2603.23202](https://arxiv.org/pdf/2603.23202.pdf)). Human gaze supervises the vision-language attention during training only; no gaze is needed at inference. This is the closest in mechanism to P-GND.
- **Object-location shortcuts in LIBERO** ([arXiv 2602.24143](https://arxiv.org/pdf/2602.24143)) and **separable target / identity failures in π0.5** ([arXiv 2603.00592](https://arxiv.org/pdf/2603.00592)). Both are consistent with our measurement that π0.5 grasps the right object first in only 49% of swaps.
- **What P-GND adds:**
  - the supervision is the simulator's target position, not human gaze;
  - it is applied to a distilled student whose teacher itself fails identity, so the student can exceed the teacher on this axis;
  - it comes with an oracle-attention arm that tells whether the action head uses the grounded feature at all;
  - the target deployment is a 12M head on a Pi CPU.
- No LIBERO-PRO swap fix was found in this search.

## Counterfactual teacher queries and the DAgger-vs-BC baseline (checked 2026-11-29)
- **Causal confusion in imitation learning** ([de Haan et al., arXiv 1905.11979](https://arxiv.org/pdf/1905.11979)): the *student* latches onto nuisance features; it is resolved with targeted interventions. **Counterfactual BC** ([arXiv 2505.10760](https://arxiv.org/html/2505.10760v1)) expands imperfect demonstrations with nearby counterfactual actions.
- **Our case is different:** the *teacher* (π0.5) is the confused one. Its labels are location-anchored (teacher-label analysis), so no student-side remedy can work: P-SWAP, P-TSA and P-GND all failed. P-CFQ intervenes on the teacher's *input* instead (swap undone, hand shifted by the same offset), and uses it only where its translation equivariance holds (> 6 cm from the target). No prior work found that queries a VLA teacher on a counterfactual state to cancel a teacher bias inside DAgger.
- **DAgger vs. BC from teacher rollouts:**
  - in privileged-teacher distillation, DAgger usually wins ([arXiv 2411.01894](https://arxiv.org/pdf/2411.01894v2.pdf));
  - but sometimes only marginally (AutoMate assembly: 28.8 → 31.1%, [arXiv 2407.08028](https://arxiv.org/pdf/2407.08028)).
  
  Our P-BCVP result (BC 68 ≥ DAgger 61 under 30° rotation) fits the second pattern, and our covariate-shift measure says why: a robust teacher's own perturbed rollouts already cover the student's test states.

## Recent robustness work (checked 2026-11-29 evening)
- **LIBERO-PRO** (revised May 2026, [arXiv 2510.03827](https://arxiv.org/html/2510.03827v2)), **Robust Skills, Brittle Grounding** ([arXiv 2602.24143](https://arxiv.org/html/2602.24143)), **LIBERO-X** ([arXiv 2602.06556](https://arxiv.org/pdf/2602.06556)) and **LIBERO-Para** ([EMNLP 2026](https://aclanthology.org/2026.emnlp-main.101.pdf)) all report grounding as unsolved. None reports a position-swap fix. This is consistent with our teacher-bounded identity result.
- **StarVLA-α** ([arXiv 2604.11757](https://arxiv.org/pdf/2604.11757)) reports LIBERO-Plus robustness without robustness-specific augmentation (strong initialisation). It is a candidate *stronger teacher* for the perturbed-teacher distillation recipe.
- No paper found that distils camera / appearance robustness into a small on-device policy from perturbed teacher rollouts. That is our Q-Pi24 / Q-Pi25 / Q-Pi26 / P-BCAPP / P-BCSCALE line.

## Long-horizon gap and small-student distillation (checked 2026-11-30)
- **Stage-information interfaces** for VLA fine-tuning on LIBERO-10 ([arXiv 2607.13605](https://arxiv.org/pdf/2607.13605)). Segmentation does not uniformly help; ordinal stage-state vs. current-stage text are compared. This is relevant to our LIBERO-10 no-lift gap: a stage signal (subtask index from π0.5's own rollouts) is a principled input for the student.
- **VLA-AD** ([arXiv 2605.16241](https://arxiv.org/html/2605.16241v1)): VLM-supervised distillation into lightweight students, which beat π0.5 on two suites. It is the closest prior work to our P-BCLANG Goal result and must be cited.
- **MINERVA** ([arXiv 2609.03715](https://arxiv.org/pdf/2609.03715)): how small a LIBERO policy can be, with LIBERO-PRO memorisation caveats. It is a direct comparator for the 12M claim.
- **LiLo-VLA** ([arXiv 2602.21531](https://arxiv.org/pdf/2602.21531)): LIBERO-Long chains only 3-4 skills, and it proposes harder Long++ / Ultra-Long suites. A candidate harder board benchmark.
- **AtomVLA** ([arXiv 2603.08519](https://arxiv.org/pdf/2603.08519v1)): subtask instructions with action-chunk scoring.
- **TILDE** ([arXiv 2610.25376](https://arxiv.org/pdf/2610.25376)): teacher-in-the-loop distillation, already our takeover baseline.
