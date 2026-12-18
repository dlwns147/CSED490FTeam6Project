# Frontier section: policies on Pi-class devices, and visual robustness for small policies

Searched and written: 2026-12-18 (G-9; one reader). Input to process/frontier.md; its rows are referred to, not repeated.

Reading rules
- Numbers come from the paper text, table or repository page named in the row, except where a cell says **[search summary]**.
- **Measured** = timed or scored on the named device. **Host** = success scored on another machine. **Derived** = my arithmetic.
- "Pi-class" here: Pi 4 / 5 with or without an add-on NPU, and boards with an NPU of about 6-13 TOPS (RDK X5, RK3588). Orin Nano Super (67 TOPS) is the next class up.
- Times are not interchangeable: some are one query, some are per executed action, some are per grasp cycle. The cell says which.

## Goal P1: learned manipulation policies run on edge CPUs, small NPUs and small GPUs

### P1a. Pi-class CPUs and NPUs

| Rank | Method or account (paper id, date) | Result on the goal's metric, or evidence (setting, numbers) | Cost | Code | What limits it (failure, assumption, open point, with the passage) |
|---|---|---|---|---|---|
| 1 NPU, real robot: closest prior work on a board of our class | ACT on RDK X5, *Bridging the Resource Gap*, arXiv:2411.11406, 2024-11 | **Measured on the board.** Real arm, 25 tests per condition. Last-subtask success on the board vs the PC: cup stacking 76 vs 84%, dual-arm stacking 64 vs 72%, eraser rotation 52 vs 56% (Table IV). Synchronous board baseline: 56 / 48 / 44%. | RDK X5: 8x Cortex-A55, 10 TOPS BPU (Table I). ACT (CNN + transformer) in **int16**. Prediction **103 ms**, 614 ms before input reshaping; PC 13 ms (Table II). Async execution gives 41 ms per step (Table III). ACT parameter count not stated. | not seen | Compiled for the BPU; footnote 1 says unsupported operators fall back to the CPU, with no per-layer placement. Single-task, no language, no visual perturbation, objects within 5 x 5 cm. [Paper](https://arxiv.org/pdf/2411.11406) |
| 1 Pi 5 CPU, language-conditioned | IMPACT in vla.simd, arXiv:2609.24274, 2026-09 | Speed **measured on Pi 5**: 1.21 s per query (fp32, nominal); after a 90 s soak 33.5 actions/s fp32 and **81.2 int8** (Table III), about 0.62 s per 50-action query (derived). Success is **host**: LIBERO 76.4% mean, 20 starts per task, one seed, on a GPU (Table V). SO-101 int8: 17/20, 19/20, 10/20 (Table VI). | 60M per query + 35.3M cached T5-small; W8A8, dynamic activation scales; everything on the CPU | [Project](https://vla-simd.github.io/) | SO-101 trials **pool** M4, Pi 5, i5 and GPU servers, so there is no Pi-only success rate (§VI-E, §VIII). "int8 ... effect on simulation success ... unmeasured" (§VIII). Open-loop for 50 actions. No perturbation test. [Paper](https://arxiv.org/pdf/2609.24274) |
| 1 Pi 5 CPU, baselines on one engine | Six policies in vla.simd, same paper | **Measured on Pi 5**, fp32 query time: ACT (34M) 0.92 s, Octo-Small 0.51 s, TurboVLA (0.2B) **1.28 s**, SmolVLA (450M) 8.19 s, Diffusion Policy 10 steps 5.08 s, 100 steps 40.1 s (Table III). int8 speedup on Pi 5: ACT 2.68x, IMPACT 2.39x, Octo-Small 1.73x (Table IV). | Passively cooled Pi 5, 4 threads | as above | Speed only. TurboVLA int8 was not measured ("-" in Table III), so 1.28 s is an fp32 figure. [Paper](https://arxiv.org/pdf/2609.24274) |
| 2 Pi 5 CPU, real robot under new backgrounds | SEVO, arXiv:2605.11114, 2026-05 | ACT and SmolVLA run on a Pi 5 cart: ACT ~2 min and SmolVLA ~15 min **per grasp cycle** (§III-A). Success there is only described as "comparable" to the Orin NX robot (§VI-G). The rates (ACT 95% trained room, 85% similar new rooms, 10% white floor; N=100 per condition, Tables II-III) are for the **Orin NX** robot. | ACT 51.6M, SmolVLA 450M; precision not stated | not seen | No Pi success rate or trial count. Internally inconsistent: §VII says ACT "runs in real time on both platforms". Uses a YOLO overlay and a red lamp. [Paper](https://arxiv.org/pdf/2605.11114) |
| 2 RK3588S NPU, simulation on a PC | ACT Franka RK3588S, model card, 2026 (date not shown) | **Measured on the board**: 26.06 ms mean over 9 calls, 27.55 ms over 60 requests. 3/3 fixed-position MuJoCo lifts. | Whole ACT graph including its two 128 x 128 cameras, **FP16**, 64.6 MiB; simulator on a PC, policy served over HTTP | [Weights](https://huggingface.co/allros/act-franka-rk3588s), [code](https://github.com/llros007/rknn_lerobot) | Card: only the default fixed position; random positions and a physical robot not verified. Hobby release, no paper. |
| 2 RK3588 NPU, speed only | RK3588-SO-ARM101, repository, 2026 | States ACT 121 ms (float16) and SmolVLA in three parts 5,049 ms per pass, "measured" | RK3588 NPU | [Repo](https://github.com/zizhennini/RK3588-SO-ARM101) | The same README lists ACT on the real NPU and trained weights as **not yet verified**. Do not cite as a result. |
| 2 vendor toolkit | D-Robotics rdk_LeRobot_tools, repository | ACT export to the BPU as two parts, for RDK S100 and X5 (X5 "optional"). A forum guide gives 50 ms per inference without naming the board. | BPU | [Repo](https://github.com/D-Robotics/rdk_LeRobot_tools), [guide](https://forum.d-robotics.cc/t/topic/28858) | Videos only, no success counts. Shows that a vision encoder on a small-board NPU is a vendor-supported recipe. |
| 3 Pi 4 CPU, 4-bit VLA | LiteVLA, arXiv:2511.05642, 2025-11 | **Measured on Pi 4**: about 11 s per query (0.09 Hz) (abstract list, §4) | SmolVLM-256M base, NF4 with an FP32 projection head | not seen | Drives a TurtleBot, not an arm; no manipulation success. The text also gives ~2 min for the hybrid-quantised and ~18 min for the FP32 LiteVLA, and calls the 11 s row an FP32 baseline, so the figure is unclear (§4.4, §5.1). [Paper](https://arxiv.org/pdf/2511.05642) |
| 3 Pi 4 CPU, closed loop, not an arm | Coordinated box pushing, arXiv:2610.05677, 2026-10 | Real robots each run the policy **on a Pi 4**, 5 Hz control, up to 40 robots (abstract) | 2.4M, of which 2.2M MobileNetV2; 5 frames at 96 x 72 | not seen | Non-prehensile pushing by wheeled robots. Says transformer and diffusion policies were too slow for "Raspberry Pi-class hardware" (§4). I did not extract a success rate. [Paper](https://arxiv.org/pdf/2610.05677) |

### P1b. One class up: Orin Nano, laptop CPUs, other NPUs

| Rank | Method or account (paper id, date) | Result on the goal's metric, or evidence (setting, numbers) | Cost | Code | What limits it (failure, assumption, open point, with the passage) |
|---|---|---|---|---|---|
| 1 small GPU, LIBERO with the policy on the device | vla.cpp, arXiv:2606.08094, 2026-06 | **Measured on Orin Nano 8 GB**, LIBERO-Object, successes of 200 and time **per executed action**: BitVLA 200, 355.7 ms; Evo-1 195, 458.8 ms; SmolVLA 176, 141.8 ms (Table III). In a separate sweep SmolVLA takes 353-457 ms per query (§ on Fig. 5). | C++ engine; BitVLA peak process memory 2.2 GB | open per paper | Easiest suite only, no perturbation. GR00T-N1.5 and pi0 needed a remote simulator; N1.6 / N1.7 ran out of memory. [Paper](https://arxiv.org/pdf/2606.08094) |
| 1 small GPU, real robot, int8 vision encoder | Bimanual ACT on Orin Nano Super, arXiv:2608.03938, 2026-08 | **Measured**: FP32 114.0 ms 19/20, FP16 17.9 ms 18/20, **INT8 12.65 ms 19/20** (Tables III-IV) | ACT, TensorRT. INT8 covers only the ResNet-18; **0 of 145** transformer layers accepted INT8 and stay FP16 (Table V) | not seen | The same int8-encoder / higher-precision-head split as ours, on a GPU. One forgiving task (beanbag); the authors call the trial count too small to separate precisions. [Paper](https://arxiv.org/pdf/2608.03938) |
| 2 small GPU, small VLA | NanoVLA, arXiv:2510.25122, 2025-10 | Orin Nano Super, LIBERO-Goal: 52x OpenVLA's frame rate and +13.8 points; at 50-action chunks 87.2% (§4.3). | 161M / 296M average / 520M total | not seen | Device rates are in a plot (Fig. 4a) with no table; precision not stated there. [Paper](https://arxiv.org/html/2510.25122v1) |
| 2 small GPU, real arm | Ash on a real arm, blog, 2026-12 | About 230 ms per decision, ~21 W, ~5 J; two real-arm runs shown | 1.51B, TensorRT, Orin Nano Super | [Blog](https://huggingface.co/blog/MultiverseComputingCAI/ash-on-a-real-robot-arm) | No success rate: still being measured. The PRO result is already in process/frontier.md. |
| 2 laptop-class NPU | SmolVLA on AMD XDNA 2, arXiv:2612.04387, 2026-12 | **Measured**: 1.461 s on the NPU vs 0.516 s in PyTorch on the same CPU (abstract) | All core forward arithmetic on the NPU | not seen | The NPU is slower than the CPU. No success found in my text search. [Paper](https://arxiv.org/abs/2612.04387) |
| 3 frozen encoder on an NPU, training only | NPU offloading, arXiv:2608.15002, 2026-08 | Encoder in A8W8 on a Mobilint Aries2, action expert in FP32 on a GPU. Simulated success 91.44-92.89% vs 93.33% GPU-only; 15 policies, 4,500 rollouts (abstract) | 28.8M frozen encoder, 22.7M expert (Table I) | not seen | Studies training energy, not deployment. Useful as a controlled cost of an int8 encoder: 0.44-1.89 points. [Paper](https://arxiv.org/html/2608.15002v1) |

Facts to add to rows already in process/frontier.md
- MINERVA (arXiv:2609.03715): 0.54M takes 8.9 ms (5.1 ms with an L1 head) and 9.66M takes 17.8 ms per chunk on **eight laptop CPU threads** (Table III), not on an edge board. On LIBERO-Plus the 4.89M model gets background **7.0%**, light 6.5%, camera 34.6%, noise 73.8% (Table IV), against 97.15% on clean LIBERO.
- RTPolicy (arXiv:2610.41625): also runs on the RDK S100 (80 TOPS) at 86.56 ms INT8 (Table VII). Its success figures were measured with the GPU configuration (§VI).
- MicroVLA seqGRU (12.37M, clean LIBERO 90.45% over 2,000 episodes): its [card](https://huggingface.co/Ngseo/microvla-seqgru-libero) gives no device, latency or precision.

No result found: policies on Coral / Edge TPU, on phones, or on the original Jetson Nano (grasp detectors only **[search summary]**). One Raspberry Pi 4 arm project, [grippybot](https://github.com/AryanMadhavVerma/grippybot) (7/30), runs its model on a Mac.

- Strongest rival account of "small enough to run on the board". On clean LIBERO a 0.54M policy without language reaches 95%, so clean success at our size shows little. Its collapse on background and light shows that capacity is not what buys visual robustness. [MINERVA Tables I, IV](https://arxiv.org/html/2609.03715v1)

## Goal P2: best result at comparable device cost, and the "first" claim

| Candidate | Device | Decision time on the device | Success with the policy on the device | Harder benchmark |
|---|---|---|---|---|
| Ours (CHARTER, via process/frontier.md) | Pi 5 + Hailo-8L (13 TOPS) | 27-32 ms | 84.8% on 210 LIBERO-Plus Spatial cells | yes |
| ACT, arXiv:2411.11406 | RDK X5 (10 TOPS) | 103 ms | 76 / 64 / 52% on three real tasks, 25 tests each | no |
| IMPACT int8, arXiv:2609.24274 | Pi 5 CPU | ~0.62 s (derived) | not separable from other servers | no |
| ACT, model card | RK3588S | 26-28 ms | 3/3 at one fixed position | no |
| SmolVLA / Evo-1 / BitVLA, arXiv:2606.08094 | Orin Nano 8 GB | 142 / 459 / 356 ms per executed action | 88 / 97.5 / 100% LIBERO-Object, 200 each | no |

- **No single leader.** Success is on different tasks in every row, so the table ranks evidence, not policies. RDK X5 ACT is the best on-board real-robot result at our cost. IMPACT is the best language-conditioned Pi 5 result. Among the sources I opened, only ours combines a Pi-class board, an under-50 ms decision and a perturbation benchmark.
- **Prices, [search summary] only, not checked at the vendor:** AI HAT+ from $70; RDK X5 module $174.99 without carrier; Orin Nano Super $399, up from $249.

**Does "first policy with its vision encoder on a Pi-class NPU" hold? No.**
- arXiv:2411.11406 put ACT, CNN included, on a 10 TOPS board NPU with real-robot success in November 2024. An RK3588S release and a vendor toolkit do the same.
- "First learned manipulation policy on a Raspberry Pi 5" also fails: SEVO (2026-05) and vla.simd (2026-09).
- The int8-encoder / higher-precision-head split is not new either: arXiv:2608.03938 reaches it on an Orin Nano, and arXiv:2608.15002 uses it for training.
- **Supportable wording, with "to our knowledge, as of 2026-12-18":** "the first policy reported on a Raspberry Pi with a Hailo NPU", and "the first LIBERO-Plus success measured with the whole policy running on a Pi-class board". The only Hailo policy my searches returned was this project's own public repository.
- **How strong the support is:** absence in web searches of arXiv, GitHub, Hugging Face and forums (log below). I did not search the Hailo community forum directly, patents, theses, or Chinese and Korean venues systematically. "First" should not carry the paper; the measured comparison should.

## Goal P3: training methods that make a small policy robust to background, noise and viewpoint

Gains are against the matched baseline named in the cell. "Fit" is my judgement for a frozen int8 encoder and a 12M flow head; none was tested at that size.

| Rank | Method or account (paper id, date) | Result on the goal's metric, or evidence (setting, numbers) | Cost | Code | What limits it (failure, assumption, open point, with the passage) |
|---|---|---|---|---|---|
| 1 loss on the flow head; best-controlled gain | Cross-View Action Consistency, arXiv:2608.06965, 2026-08 | Render the same simulator state in a clean and a moved view, and penalise the difference between the two predicted flow velocities at the same noise and flow time. LIBERO-Plus camera track **87.2 ± 0.4 vs 79.8 ± 0.8%** with the same paired data and no such loss (**+7.4**); 3 seeds, 4,797 rollouts each. Clean 94.2 vs 93.6%. Pairs from different states: 25.8% (Tables 1-2, 5). | Training only: one weight (0.10), two flow samples per pair. Nothing added at inference. | not seen | **Fit: high**, the loss acts on the head's output. Untested: pi0.5 was fine-tuned, not a head on a frozen encoder; wrist view masked; **camera only**, not background or noise. Worse than the control at a held-out elevation, and restricted pairs cost clean success (§4.4). A weight of 0.5 drops to 68.1% (Table 4). [Paper](https://arxiv.org/pdf/2608.06965) |
| 1 augment images **through** the encoder, and drop cameras | La-JEPA ablations, arXiv:2611.08156, 2026-11 | Removing image augmentation: LIBERO-Plus 79.5 -> 66.5% (**-13.0** [-14.0, -12.1]), clean -2.4. Removing camera dropout: **-4.0**. Removing encoder LoRA: -4.7 (Table 6; 10,030 variants, one seed). Encoder not adapted: stored clean features 43.8% camera / 67.1% noise; augmented images 74.6 / 81.4% (Table 9). | Training only. Colour, blur, motion blur, fog, small camera rotations (Table 11). 0.10B trainable, 0.74B deployed. | not seen | **Fit: high.** The Table 9 comparison leaves the encoder unadapted, which is our case, but its arms also differ in training length (120k vs 90k), so the authors call it recipe-level (App. A). Background is not broken out. [Paper](https://arxiv.org/pdf/2611.08156) |
| 2 same ingredients, split by family | REKI ablations, arXiv:2610.22178, 2026-10 | Without colour jitter and crop: camera 93.2 -> 69.6, noise 98.6 -> 96.6, **background 98.4 -> 97.8**, overall 90.4 -> 85.7. Without camera dropout: camera 71.7, noise 94.7, overall 86.8. Without state dropout: robot pose 75.6 -> 67.5 (Table 8). | Training only, 2.4B model | [Repo](https://github.com/kyutai-labs/reki) | The gain is almost all viewpoint; background was already near its ceiling in a large pretrained model. Notes that Plus camera and noise changes hit **only the external camera**, so dropout teaches the policy to use the clean wrist view (App. D.2). [Paper](https://arxiv.org/pdf/2610.22178) |
| 2 small adapter between a frozen encoder and the head | TLC-DiT, arXiv:2609.34297, 2026-09 | Frozen DINOv2 patch map + language FiLM + small coordinate-aware CNN, against the same policy without it: Plus 54.07 -> 57.24% (**+3.2**); **background +5.7, noise +4.6, camera +6.1**, robot pose +2.7 (Table III). Clean 86.5 -> 93.5%, 100 tests per suite. | 0.25B -> 0.29B | not seen | **Fit: good structurally** (CNN on a frozen patch map, trained with the head). Low absolute level; median of three seeds reported, no interval. Removing parts sometimes raises single families, e.g. light 72.07 vs 68.65. [Paper](https://arxiv.org/html/2609.34297v1) |
| 2 learned pooling on a frozen encoder | Attentive Feature Aggregation, arXiv:2511.10762, 2025-11 | Real pick-and-place with distractors **17.5 -> 75.0%**; clean 87.5 vs 85.0% (Table II, 20 rollouts per cell). Simulation: best out-of-domain score for most of 14 frozen encoders; mean clean 63.1 vs 66.4% (§V-B). | One cross-attention layer; no augmentation | [project page per paper] | **Fit: good**, if the head now receives pooled features. Not LIBERO; behaviour cloning on single tasks. No gain for CLIP and ImageNet ViT encoders. [Paper](https://arxiv.org/html/2511.10762v2) |
| 2 supervise by the action's effect; strongest all-family gain | ViCoL, arXiv:2612.05956, 2026-12 | Against imitation on the same perturbed training views: pi0 45.2 -> 54.4%, GR00T N1.6 82.8 -> 90.6%. For GR00T: camera +14.0, **noise +10.2, background +5.6**, every 95% interval above zero (Table S1, Fig. S1). On the real robot the baseline "likewise fails at the grasp or the release" under a moved or shaking camera (§4.5). | World model and critic at training only | not seen | **Fit: poor as published**: it trains the vision encoder and **freezes** the action module (§C.2), the reverse of our constraint. Closest published match to our failure pattern. [Paper](https://arxiv.org/pdf/2612.05956) |
| 2 teacher actions at states the student visits, under perturbation | Physical-Action Distillation, arXiv:2612.14407, 2026-12 | 504 held-out Plus instances: student 12.7 -> **56.4%**; velocity matching 10.5%; teacher 72.4%. Background 29.3 -> 69.0, noise 0.0 -> 63.9, camera 0.0 -> 57.7% (Table 12, mean of two seeds) | Teacher fine-tuned **on LIBERO-Plus**; pi0.5-size student | not seen | Large because the start is very weak and its action coordinates did not match the teacher's. Close to our DAgger; E-0032 found no gain in placement from more labels at its dose. [Paper](https://arxiv.org/pdf/2612.14407) |
| 3 perturbed demonstrations | LIBERO-Plus post-training, arXiv:2510.13626, 2025-10 | OpenVLA-OFT 67.9 -> 79.5% (**+11.6**): camera +37.2, noise +10.7, **background only +2.9** (Table 2) | 20,000+ trajectories **[search summary]** | [Repo](https://github.com/sylvestf/LIBERO-plus) | Trained on the benchmark's own perturbation types (warning P2 in process/frontier.md). [Paper](https://arxiv.org/html/2510.13626v3) |
| 3 re-rendered demonstrations, labels copied | ReShoot, arXiv:2609.19661, 2026-09 | 82.3 -> 85.5% (**+3.2**, p < 0.001) on 2,395 Plus episodes; **background +7.1** (n=786), camera +22.5 (n=102), noise +12.1 (n=99), light -2.2, language -11.1 (Table II, Fig. 3) | Video generation offline; half of each batch generated | not seen | One of the few gains on background itself. Generated data alone falls to 64.3%. OpenVLA-OFT scale. [Paper](https://arxiv.org/pdf/2609.19661) |
| 3 action-side module | ActionUNet, arXiv:2609.34982, 2026-09 | pi0.5 on Plus 65.8 -> 71.9% (**+6.1**): noise +9.1, camera +8.7, robot pose +8.5, background +2.4 (Table 3) | Temporal U-Net and smooth decoder added to the action head | [Repo](https://github.com/Di-Zhu123/ActionUNet) | Suggests part of visual fragility can be repaired in the head. Adds inference cost, not measured on a CPU in what I read. [Paper](https://arxiv.org/pdf/2609.34982) |

Evidence that bounds these methods
- **Freezing has a price.** A compact 48.9M policy drops from 97.0 to 77.2% on clean LIBERO when its DINOv2 encoder is frozen (arXiv:2610.08183, §4.4). That is a generic pretrained encoder; ours was distilled for this project, so the size of the drop need not transfer. [Paper](https://arxiv.org/pdf/2610.08183)
- **Per-camera appearance edits are fairly safe; geometry must stay consistent.** For a small two-camera diffusion policy, independent appearance changes cost at most 2.55 points (upper 90% bound), but contradictory geometry cost 3.30 [0.64, 6.28] (arXiv:2611.17751, abstract). Viewpoint augmentation should re-render the same state, not warp each view alone. [Paper](https://arxiv.org/pdf/2611.17751)
- **Quantisation can hide a robustness loss, but 8-bit weights did not here.** pi0.5 with 8-bit weights: 87.7 vs 86.6% on Plus (arXiv:2611.05093, Table 3). 4-bit weights / 8-bit activations on GR00T-N1.5: 75.7 -> 66.4%, noise 74.6 -> 56.7%, recovered to 75.7% by distilling from the full-precision model at the states where actions differ most (arXiv:2610.05745, Table 2). Neither isolates an int8 CNN encoder. Our LIBERO-10 analysis rejects int8 as the main cause there, but docs/PI_RESULTS.md (P-BOARDGAP) reports an int8-feature loss for mixed layout heads. [LoopQ](https://arxiv.org/pdf/2611.05093), [recovery](https://arxiv.org/pdf/2610.05745)
- **On a real low-cost arm,** dropping background variety from the data cost ACT 9 points (84 -> 75) to 21 (87 -> 66), more than the lamp or the overlay (SEVO, Table II, 100 trials per cell).

LIBERO-PRO: I found no matched training ablation for its environment (background) perturbation. RageVLA, already in process/frontier.md, changes data and perception together, and its tables do not separate them.

What this project already has (README.md, docs/PI_RESULTS.md), so it is not proposed again
- Head training on perturbed teacher data. On the board, held-out Spatial noise + background tasks: 85.0 vs 45.0% for an equal-data control (Q-Pi22). That is larger than the published matched gains above, from a weaker start.
- The open question is therefore what to add **on top of** perturbed data. Rows 1 (paired loss) and ViCoL are the ones whose control already trains on the same perturbed views.

Interpretation for our open weakness (hand centimetres off at grasp and release)
1. **First choice: paired views plus a velocity-agreement loss on the head**, adding background and noise pairs to the camera pairs. Control: the same pairs without the loss. It needs no new encoder or board compile. Extending it beyond camera changes is our hypothesis; no paper here tested it.
2. **Second: pass augmented images through the frozen encoder during head training, with external-camera dropout.** Our perturbed-data training already covers part of this. What may be missing is external-camera dropout and blur / small-rotation augmentation; check the current recipe first.
3. **Third: a small spatial adapter or attention pooling in front of the head.** It adds CPU time, so measure that first.
- **What would overturn this order:** if the frozen features no longer contain the object position under perturbation, no head-side loss can recover it. The cheap test is a linear probe for object position on clean and perturbed features. The view-swap test in process/analysis/261218-D1-L10-cause.md section 5 should come first: if the offset comes from drift and not from the current image, methods 1-3 address the wrong cause.

## What nobody reports

Within the sources opened and the searches below:
1. Success on LIBERO-Plus, LIBERO-PRO or any perturbation benchmark with the policy running on a Pi, RDK X5, RK3588 or Orin Nano. SEVO varies real rooms, but gives no rate for its Pi.
2. A Pi-only task success rate with a trial count for a manipulation policy. vla.simd pools its servers; SEVO says "comparable".
3. Any manipulation policy on a Hailo device, other than this project's own repository.
4. The same policy's success on the board and in simulation, paired cell by cell, at Pi-class cost. arXiv:2411.11406 compares board and PC on real tasks, without pairing.
5. Energy per decision together with success on a Pi-class board. Ours has both (README.md: 0.42-0.56 J per decision).
6. A visual-robustness method tested on a policy of about 20M parameters, or on a frozen int8 encoder. The smallest LIBERO-Plus training ablation I found has 0.10B trainable parameters.
7. Placement or grasp offset in centimetres by perturbation family. ViCoL describes failures at grasp and release; I saw no offset table.
8. Whether int8 activation ranges calibrated on clean images clip under noise or new backgrounds in a robot policy.

## Could not verify

- Publication dates of the RK3588 repositories and the ACT model card; "2026" is from the hosting pages.
- Which ACT operators run on the RDK X5's NPU rather than its CPU.
- NanoVLA's absolute device rate: plot only.
- SEVO's Pi 5 timing, because the paper contradicts itself.
- Device prices and the LIBERO-Plus training-set size: search summaries only.
- An "OpenHorizon" study of asynchronous chunking on edge CPUs, listed in knowledge/literature/map.jsonl: one title search did not find it, so it is not used here.
- Papers were read by text extraction, at the tables and passages cited, not cover to cover. Plots were not digitised.

## Search log

All on 2026-12-18, general web search (arXiv, GitHub, Hugging Face, forums). Queries are shortened; no project information was sent.

| # | Query | Outcome |
|---|---|---|
| 1 | manipulation policy, Raspberry Pi 5, on-device, imitation learning, CPU latency | RTPolicy, 2411.11406; no Pi 5 policy |
| 2 | Hailo-8 / 8L / 10H, robot policy, ACT, diffusion, VLA, NPU | no Hailo policy |
| 3 | VLA, Jetson Orin Nano, latency, LIBERO | vla.cpp, NanoVLA, LiteVLA-Edge |
| 4 | VLA, CPU only, laptop, LIBERO | vla-hip, TurboVLA (GPU) |
| 5 | Raspberry Pi 5, SmolVLA, ACT, SO-101 inference time | SEVO |
| 6 | Hailo-8L, AI HAT, robot arm, ACT, HEF, LeRobot | none |
| 7 | manipulation policy on RK3588 / Coral / RDK / Hexagon, int8 | RTPolicy, 2608.15002, 2608.03938 |
| 8 | smartphone NPU, visuomotor policy, real robot | PhoneBot (walking); no manipulation |
| 9 | sub-10M policy, CPU, LIBERO, microcontroller, Raspberry Pi | MINERVA, PredVLA, vla.simd |
| 10 | LeRobot ACT, RDK X5 / S100, BPU | vendor toolkit and guides |
| 11 | LeRobot ACT / SmolVLA, RK3588, RKNN | two ACT repositories, smolvla-edge |
| 12 | Hailo community, github, ACT / diffusion / SmolVLA, HEF | only this project's own public repository |
| 13 | Coral Edge TPU, grasping policy, behaviour cloning | none |
| 14 | ACT, Raspberry Pi 5, LeKiwi, onboard | offloaded set-ups, no timings |
| 15 | SmolVLA on AMD XDNA; Intel NPU VLA | 2612.04387; nothing on Intel |
| 16 | Raspberry Pi 5, onboard visuomotor policy, arXiv 2026 | 2610.05677 |
| 17 | RDK X5 / RK3588 / Rockchip, manipulation, int8, arXiv | none new |
| 18 | Jetson Nano, learned grasping, imitation | grasp detectors, grippybot, Ash blog |
| 19 | LIBERO on Raspberry Pi, hardware in the loop, int8 NPU, LIBERO-Plus | none on a board of this class |
| 20 | Hailo-10H / Hailo-8, VLA, imitation learning, robot arm | vision and language demos only |
| 21 | Android / iPhone, VLA, robot arm, Core ML, Hexagon | none |
| 22 | prices: RDK X5, Orin Nano Super, AI HAT+ | summaries only |
| 23 | LIBERO-Plus, augmentation, small policy, background, camera, noise | La-JEPA, REKI |
| 24 | feature augmentation / consistency, frozen encoder, Plus, PRO | 2511.10762, 2611.17751, 2610.08183 |
| 25 | clean teacher, perturbed student, feature alignment, Plus | PAD, TILDE, DIVA |
| 26 | camera viewpoint robustness, novel views, Plus | 2608.06965, ViCoL, InfiNoVA |
| 27 | noise, blur, background ablation, frozen DINO, adapter | TLC-DiT |
| 28 | int8 vision encoder, distribution shift, Plus | LoopQ, 2610.05745 |
| 29 | corrupted student, clean teacher, flow-velocity consistency, Plus | ActionUNet; no background / noise version of the velocity loss |
| 30 | LIBERO-PRO, background perturbation, small model, ablation | ReShoot, RageVLA |
| 31 | title search: asynchronous chunking on edge CPUs (OpenHorizon) | not found |

Opened but not ranked: DIVA (arXiv:2610.09144, Plus 69.6 -> 72.6 on OpenVLA-OFT), InfiNoVA (arXiv:2609.27734, not evaluated on Plus), TILDE (arXiv:2610.25376), DriftOPD (arXiv:2610.00317), PredVLA (arXiv:2608.26673), DC-QFA (arXiv:2604.10170), VLA-HWBench (arXiv:2610.34717, AGX Thor and Ryzen AI Max+ only), LiteVLA-Edge (arXiv:2603.03380, AGX Orin).
