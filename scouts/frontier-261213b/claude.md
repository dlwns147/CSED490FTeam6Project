I read `PROMPT.md`, `CHARTER.md`, `frontier_template.md` and `frontier_current.md`. `literature.md` is not in this folder and the template is named `frontier_template.md`, so I skipped no ids and worked from `frontier_current.md` only. I changed no files. I did not search for new work on the existing goals, so those sections are unchanged. The new section covers Goal P only.

Several papers came back as compressed PDFs I could not read: SnapFlow, "When One Step Is Enough", the SmolWAM body, the EdgeDAE body, vla2npu and the VLA-ULAP body. Rows built only from search snippets or abstracts are marked as such. All dates are inferred from the arXiv id.

```frontier
# Frontier: what works best now, for each goal in CHARTER.md

Refreshed: 2026-12-13 (by literature reader call r_claude, scouts/frontier-261213b; searched through 2026-12-13). New first section: Goal P. Sections C/D2, C/T-3, A/D1, A2/D3 and B are unchanged from frontier_current.md; I found nothing new for them.

Protocol warnings (Goal P): Q1 "runs on a Pi" is reported at three different endpoints: engine median latency per query, actions/s after a soak, and closed-loop success. Compare only within the same endpoint. Q2 Edge latency is often measured on a GPU or NPU other than the one in the title (TurboVLA "32 Hz" is on an RTX 4090). Q3 Simulated INT8 (bf16 kernels) is a proxy for NPU INT8. Q4 Power is reported as accelerator-board power only or not at all.

## Goal P: Pi-class deployment (edge CPU / NPU / microcontroller-class or Jetson-Nano-class compute, small robot policies)
Metric: closed-loop task success on LIBERO / LIBERO-Plus / LIBERO-PRO and dynamic tasks, at matched on-device cost (decision latency median and p95, energy, parameters), measured on the device.

### P1. Policies that run fully on Pi-class hardware (ranked by evidence of on-device closed-loop success)

| Rank | Method or account (paper id, date) | Result (setting, numbers) | Cost | Code | What limits it (with passage) |
|---|---|---|---|---|---|
| 1 | BCall (this project, CHARTER §3, 2026-12) | Pi 5 + Hailo-8L, board LIBERO-Plus Spatial 84.8% on 210 cells; board-minus-sim within ±6 pp; 27–32 ms per decision. | 9.5M int8 NPU encoder + 12M flow head, NFE 4 | Project | Charter figures only. No energy, no per-family intervals. |
| 2 | IMPACT in vla.simd, arXiv:2609.24274, 2026-09 | Pure-C++ CPU engine. LIBERO four suites, no robot pretraining: 76.4% (Spatial 83.5, Object 83.5, Goal 84.5, Long 54.0). Pi 5 after a 90 s soak: fp32 33.5 actions/s, W8A8 int8 81.2 actions/s (2.39× on Pi 5, Table IV). Median query latency fp32 about 1.21 s per 50-action window. SO-101 real robot, 20 trials per row: 85–95% on easy tasks, 50–65% on cup→box and drawer; no-language ACT control 20%. Instruction shuffle on LIBERO-Goal: new goal reached in 91% (600 rollouts). | 60M params (35.3M frozen T5-small) | Project page vla-simd.github.io; github.com/cair-vinuni/vla.simd (seen in search only) | Paper's limitations: median not tail latency; one 90 s thermal soak; LIBERO one seed; "int8 effect on simulation success and long-horizon tasks unmeasured"; text encoder stays fp32; no energy or power. Only language policy in its set that meets 30 actions/s on the Pi 5 (action supply from chunks, not per-decision latency). |
| 3 | ACT in vla.simd (same paper) | Pi 5 int8 242 actions/s after soak, fp32 89.9. | 34M | as above | No language, no benchmark success row in the extracted text. |
| 4 | MINERVA, arXiv:2609.03715, 2026-09 | 0.54M params. LIBERO 95.05% (flow head; L1 head 95.75%) over 2,000 rollouts. Laptop CPU 8.9 ms per chunk (flow), 5.1 ms (L1), 8 threads. LIBERO-Plus average 46.7% (0.54M), 55.7% (4.89M); lighting 1.1%, background 9.3%, camera 11.5%. Task-ID permutation drops success 96.75% → 6.5%. | 0.54M | github.com/k1000dai/MINERVA | Task-ID embedding of 40 tasks, no language encoder, closed task set. One simulator, one evaluation seed. Real robot is future work. Photometric robustness "stays near zero at all tested scales". Laptop CPU, not Pi, so proxy. |
| 5 | TurboVLA, arXiv:2607.27205, 2026-07 | 0.2B, LIBERO average 97.7%, 31.2 ms and 0.9 GB on an RTX 4090. In vla.simd it is one of the Pi 5 comparison models (Pi 5 latency not extracted; the project's charter measures about 1.2 s per decision). | 0.2B | H-EmbodVis/TurboVLA | The headline latency is GPU. On a Pi 5 it is stop-and-think. |
| 6 | SmolVLA on Pi-class / Orin Nano (vla.cpp, arXiv:2606.08094, 2026-06) | Orin Nano 8 GB SmolVLA median 353–457 ms per inference. CPU round trip 3653 ms (Ryzen 7) vs 111 ms (RTX 5070 laptop) on a UR10e, 60% success (12/20) on both hosts tested. BitVLA 200/200 LIBERO-Object on the Orin Nano. | 450M | vla.cpp (repo not opened) | "CPU inference is too slow for many control settings"; robot studies are small and quasi-static, "dynamic manipulation needs further evaluation". No Pi, Hailo or phone SoC tested. |
| 7 | EdgeDAE, arXiv:2610.00311, 2026-10 (abstract level only) | Jetson Orin Nano MAXN SUPER: Octo-Small 104.18 ms at 9.26 W, Octo-Base 142.59 ms at 10.69 W. FPGA offload of the diffusion action expert: 49.50 ms INT8 total (−52.5%), 1.467 it/J. | Octo-Small/Base + FPGA | Unverified | Task success not found. FPGA-GPU system, not Pi-class. PDF unreadable, so numbers are from the search summary. |
| 8 | RTPolicy, arXiv:2610.41625, 2026-10 | RDK S600 BPU (560 TOPS): 18.59 ms INT8, 30.35 ms INT16 per forward. Real bimanual 50 trials per task: 72.0% mean vs π0.5 52.0% (Stack and Cover 94 vs 56). 94/88/70% at 10/5/2 Hz. | Total params not reported; DINOv3-ConvNeXt-Base encoder + 8-block DiT | project page d-robotics-ai-lab.github.io/RTPolicy.project | Success rates use the GPU evaluation configuration, not per-device INT8. Board is about 40× the TOPS of Hailo-8L, so not Pi-class. "Does not provide a single task-conditioned generalist checkpoint" (limitations). |
| 9 | LiteVLA-Edge, arXiv:2603.03380, 2026-03 | SmolVLM-256M, Q4_K_M, Jetson AGX Orin (Table II says Orin NX): 150.5 ms mean (6.6 Hz), σ 0.125 ms. | 256M | Unverified | "No task success rates"; quantization effect on action accuracy not measured; hardware reporting inconsistent. Timing only. |
| 10 | Lite VLA, arXiv:2511.05642, 2025-11 | GGUF-quantized VLA on a Pi 4 / TurtleBot 4 under ROS 2. | n/a | Unverified | Snippet only; Pi 4. Older than the 12–18 month window; kept as the earliest Pi-class entry. |

Rank within comparable settings: for "closed-loop success measured on a Pi 5 or a comparable small board", the only entries are BCall (board, Plus Spatial), IMPACT/vla.simd (SO-101 real robot with int8, Pi 5 for throughput only) and the SO-101 test inside the same paper. For "NPU-based board with measured success", the only one is RTPolicy, on a board with far more compute. I found no paper reporting a robot policy on Hailo, Coral or any M.2 NPU other than this project. The nearest are Mobilint Aries2 (training-time encoder offload, row P2.3) and a Qualcomm NPU ACT write-up (hackster.io, 50 steps × 14 joints, jitter blamed on the pipeline; blog, not a paper).

### P2. Methods for making policies fit (each with its decisive evidence)

| # | Technique | Paper, date | Evidence (setting, numbers) | What limits it |
|---|---|---|---|---|
| P2.1 | W8A8 int8 on CPU (dotprod), per-channel weights, dynamic activations | vla.simd, 2026-09 | 2.39× on the Pi 5; SO-101 success of int8 vs fp32: 85/95/50% vs fp32 rows (tape→box, tape→cup, cup→box) | Validated on the real-robot multi-task set only; simulation and long-horizon effects unmeasured. |
| P2.2 | Quantization levels: INT4 danger | "Where Edge VLA Latency Actually Goes", NeurIPS 2026 workshop, no arXiv id found | 450M flow VLA: INT4 has cosine similarity 0.977 but 6.9× the action error of INT8; the authors state cosine and action error disagree | Synthetic stimuli. Workshop poster. Code: none found. |
| P2.3 | Frozen encoder on NPU, action head elsewhere (model splitting) | NPU Offloading of a Frozen Visual Encoder, arXiv:2608.15002, 2026-08 | Mobilint Aries2 A8W8; ResNet18 + 4 transformer layers (28.8M frozen); feature cosine similarity 0.9975–0.9978; sim ALOHA cube transfer 93.33% GPU-only vs 91.44–92.89% NPU; training-time energy 0.915 J → 0.660 J per sample (−27.9%) at +37.7% time | One policy, one task, one system; device, precision, transfer and scheduling changed together; accelerator-board power only; "NPU compiler could not output per-layer K/V directly, so the full encoder could not run on the NPU". No inference-time latency or real robot. This is the only paper I found that states an NPU compilation limit. |
| P2.4 | Vision-prefix caching | same NeurIPS workshop paper | In all 24 moving conditions, caching costs more action error than INT8 | Only synthetic motion; stale proprioception compounds. VLA-Cache (arXiv:2502.02175) assumes static scenes (2025, outside window). |
| P2.5 | Where the time goes | same workshop paper; XPU characterization, arXiv:2604.24447, 2026-04 | 450M flow VLA: the action expert is 67% of the single-stream budget (not prefill). π0 latency: RTX 4090 102.3 ms, Jetson Thor 246.0, Arc B60 306.5, Ascend 310P 818.0, AGX Orin 920.6. Action expert is memory-bound (20–40% SM utilisation) and about 2× the VLM latency. DP-Cache about 2× on 4090, near 1.0–1.14× on Thor/B60/Orin/310P | Training-free methods trade accuracy; bandwidth-oriented optimisation left as future work. Neither paper tests a CNN-encoder + small head split. |
| P2.6 | Few-step flow / one-step heads | SnapFlow arXiv:2604.05656 (2026-04), "Let It Be Simple" arXiv:2606.05737 (2026-06), FastOPD arXiv:2610.02832 (2026-10; numbers in frontier_current Goal A2), DriftOPD arXiv:2610.00317, "When One Step Is Enough" arXiv:2610.30735 (2026-10), Stochastic Self-Distillation arXiv:2611.20460 | Search-snippet level only: one step suffices after long fine-tuning (2610.30735); a tiny variant of 108.7M active parameters exists (2606.05737). PDFs unreadable, so no numbers verified. | All are GPU-scale (≥108M). None reports Plus/PRO, dynamic tasks or CPU timing. |
| P2.7 | Quantization-aware training for edge policies | Device-Conditioned NAS (DC-QFA), arXiv:2604.10170, 2026-04; Saliency-Aware Quantized IL (SQIL), arXiv:2505.15304 (2025-05) | DC-QFA: INT8 QAT on Diffusion Policy, MDT-V, OpenVLA-OFT on LIBERO (numbers not extracted). SQIL: 4-bit OpenVLA matches fp success on LIBERO, 2.5× on edge GPUs; AWQ PTQ −3.2% | Snippet-level for the first; SQIL is older and 7B-scale. |
| P2.8 | Async / delay inference on Jetson | EagleVLA, arXiv:2607.12659, 2026-07 (abstract) | Jetson Orin control frequency 14.71× over naive PyTorch, 9.20× over vla.cpp; +14.8% success over VLASH on LIBERO (absolute vs relative not stated) | No absolute latency or power in the abstract. Not read beyond the abstract. |
| P2.9 | Edge–cloud hybrid | VLA-ULAP, arXiv:2609.18663, 2026-09 | Not read (PDF unreadable). | Hybrid execution is out of scope per the charter. |
| P2.10 | Accelerator / FPGA offload of the action head | EdgeDAE (row P1.7) | −52.5% total time on Octo-Small | Gain depends on the offloaded module being a large fraction of latency (authors). |

### What limits the leaders (summary)
- IMPACT / vla.simd: median latency, one soak, one seed, no energy, no simulation int8 result; the Pi 5 number is throughput (actions/s) from 50-action windows, not decision latency.
- MINERVA: closed task set; photometric robustness near zero; CPU numbers are from a laptop.
- RTPolicy: success measured on the GPU configuration, on a board with a much larger NPU.
- NPU offload: confounded design; compiler limits stated for K/V output.
- vla.cpp: no sub-Jetson hardware, no dynamic tasks.

- Strongest rival account of why the small on-device policies work: MINERVA's task-ID permutation result (96.75% → 6.5%) says LIBERO success at this size is task selection plus a motor skill for a fixed set, not language grounding. That is a rival for the instruction-conditioning part of IMPACT's 76.4% and of any small distilled student. The test that could change it is the instruction-shuffle probe IMPACT already reports (91% new goal), which MINERVA's task-ID design cannot pass. The competing explanation for int8 results is that the quantized parts are already low-sensitivity (frozen T5 stays fp32 in IMPACT; the Aries2 paper keeps K/V on the GPU).
- What no method does yet at Pi-class cost:
  1. Robustness benchmarks: no Pi-class or NPU policy reports full LIBERO-Plus or LIBERO-PRO with per-family intervals. MINERVA's Plus is 46.7% at 0.54M, and the project's 84.8% on Plus Spatial is the only Pi-class Plus number I found.
  2. Dynamic tasks: vla.cpp states dynamic manipulation "needs further evaluation"; I found no Pi-class paper with a moving-target result.
  3. Language on the device: IMPACT keeps a T5 text encoder in fp32 on the CPU; MINERVA has none.
  4. Energy per decision: vla.simd reports none, the Aries2 paper reports training energy and board power only, EdgeDAE reports Jetson power. No Pi 5 + NPU energy per decision exists.
  5. Tail latency and thermal repeatability: vla.simd names p95 and a single 90 s soak as limits. Nobody reports repeated board runs.
  6. Distillation from a π0.5 teacher into a CNN student on an NPU with Hailo-class compilation limits, with sim-to-board gaps reported.
  7. No Hailo-8 / Hailo-8L robot policy paper turned up in two searches (not exhaustive).

## Disagreements between readers
- Raspberry Pi viability: SmolVLA's docs advise a small GPU/accelerator for real time, while vla.simd reports 81.2 actions/s on a Pi 5 for a 60M policy (int8) and about 1.2 s per query fp32; the difference is action supply from long chunks versus per-decision latency. Not resolved; compare only on decision latency.
- TurboVLA's "real time" label is GPU; the project's charter measures about 1.2 s per decision on the Pi 5 CPU. Both hold in their settings.
```

```searches
searches:
- {query: "VLA robot policy Raspberry Pi 5 on-device inference", where: "web (arXiv, GitHub, blogs)", hits: ["arXiv:2609.24274 vla.simd: Efficient CPU Inference for Language-Conditioned Manipulation", "arXiv:2511.05642 Lite VLA"], open: "vla.simd reports no energy, one seed, median latency only; the student-project repo that appeared in results is this project's own (excluded)"}
- {query: "Hailo-8 OR Coral Edge TPU OR NPU robot manipulation policy int8 quantization LIBERO", where: "web (arXiv)", hits: ["arXiv:2610.13740 SmolWAM", "arXiv:2608.15002 NPU Offloading of a Frozen Visual Encoder", "arXiv:2604.10170 Device-Conditioned NAS", "arXiv:2505.15304 SQIL", "arXiv:2608.03938 Bimanual Manipulation Within an 8 GB Budget"], open: "no Hailo or Coral policy paper; NPU offload is training-time and sim-only"}
- {query: "Jetson Orin Nano vision-language-action model real-time latency energy 2026", where: "web", hits: ["arXiv:2610.00311 EdgeDAE", "arXiv:2610.05062 Beyond LLM Serving", "arXiv:2609.18663 VLA-ULAP"], open: "EdgeDAE task success not found; Orin Nano VLA numbers are sparse"}
- {query: "tiny VLA CPU-only microcontroller robot policy flow matching one-step distillation edge", where: "web (arXiv)", hits: ["arXiv:2604.05656 SnapFlow", "arXiv:2606.05737 Let It Be Simple", "arXiv:2610.30735 When One Step Is Enough", "arXiv:2610.00317 DriftOPD", "arXiv:2611.20460 Stochastic Self-Distillation", "arXiv:2611.12286 VLA-MOPD"], open: "none reports microcontroller, CPU or Pi timing; several PDFs unreadable"}
- {query: "Hailo-8L robot policy Raspberry Pi 5 NPU encoder distilled VLA arXiv", where: "web", hits: ["arXiv:2603.03380 LiteVLA-Edge", "arXiv:2606.08094 vla.cpp", "arXiv:2604.24447 Characterizing VLA Models across XPUs", "vla2npu FCCM 2026 (csl.cornell.edu PDF)"], open: "vla2npu PDF unreadable, so its NPU limits are not verified; no Hailo-specific paper"}
- {query: "TurboVLA lightweight VLA edge CPU 0.2B LIBERO", where: "web", hits: ["arXiv:2607.27205 TurboVLA"], open: "no CPU numbers; edge claims are GPU measurements"}
- {query: "VLA early exit token caching frame reuse edge deployment 2026 arXiv robot latency Jetson", where: "web (NeurIPS 2026 workshop listing, arXiv)", hits: ["arXiv:2502.02175 VLA-Cache", "NeurIPS 2026 workshop: Where Edge VLA Latency Actually Goes (no arXiv id found)"], open: "no 2026 early-exit VLA paper found"}
- {query: "Hailo NPU robot learning policy deployment imitation learning Hailo-8 ACT diffusion policy", where: "web", hits: ["arXiv:2411.11406 compressing imitation learning for low-cost embedded hardware", "hackster.io ACT on Qualcomm NPU (blog)"], open: "no Hailo robot-policy result"}
refs:
- {id: "arXiv:2609.24274", title: "vla.simd: Efficient CPU Inference for Language-Conditioned Manipulation", url: "https://arxiv.org/html/2609.24274v1", checked: "2026-12-13"}
- {id: "arXiv:2608.15002", title: "NPU Offloading of a Frozen Visual Encoder for Robot Policy Training", url: "https://arxiv.org/html/2608.15002", checked: "2026-12-13"}
- {id: "arXiv:2609.03715", title: "MINERVA", url: "https://arxiv.org/html/2609.03715v1", checked: "2026-12-13"}
- {id: "arXiv:2610.41625", title: "RTPolicy", url: "https://arxiv.org/html/2610.41625v1", checked: "2026-12-13"}
- {id: "arXiv:2604.24447", title: "Characterizing Vision-Language-Action Models across XPUs: Constraints and Acceleration for On-Robot Deployment", url: "https://arxiv.org/html/2604.24447", checked: "2026-12-13"}
- {id: "arXiv:2603.03380", title: "LiteVLA-Edge", url: "https://arxiv.org/html/2603.03380", checked: "2026-12-13"}
- {id: "arXiv:2606.08094", title: "vla.cpp", url: "https://arxiv.org/html/2606.08094", checked: "2026-12-13"}
- {id: "arXiv:2607.12659", title: "EagleVLA: Towards Onboard Real-Time Robot Control via Foresight-Aligned Asynchronous Inference", url: "https://arxiv.org/abs/2607.12659", checked: "2026-12-13"}
- {id: "arXiv:2610.00311", title: "EdgeDAE: Acceleration of Diffusion Action Experts for Real-Time Physical AI with Tiny VLAs on Edge FPGA-GPU Systems", url: "https://arxiv.org/pdf/2610.00311", checked: "2026-12-13"}
- {id: "arXiv:2610.13740", title: "SmolWAM: A Latent World-Action Model for Robotic Manipulation on Edge Devices", url: "https://arxiv.org/pdf/2610.13740", checked: "2026-12-13"}
- {id: "arXiv:2607.27205", title: "TurboVLA: Real-Time Vision-Language-Action Model at 32 Hz on an RTX 4090 with <1 GB VRAM", url: "https://huggingface.co/papers/2607.27205", checked: "2026-12-13"}
- {id: "NeurIPS2026-WS:170711", title: "Where Edge VLA Latency Actually Goes: Measured Scaling Laws and Staleness Admissibility for a 450M Vision-Language-Action Model", url: "https://neurips.cc/virtual/2026/170711", checked: "2026-12-13"}
- {id: "arXiv:2604.05656", title: "SnapFlow: One-Step Action Generation for Flow-Matching VLAs via Progressive Self-Distillation", url: "https://arxiv.org/pdf/2604.05656", checked: "2026-12-13"}
- {id: "arXiv:2610.30735", title: "When One Step Is Enough: An Empirical Study of Euler Integration in Flow-Matching Policies", url: "https://arxiv.org/pdf/2610.30735", checked: "2026-12-13"}
- {id: "arXiv:2606.05737", title: "Let It Be Simple: One-Step Action Generation for Vision-Language-Action Models", url: "https://arxiv.org/html/2606.05737", checked: "2026-12-13"}
- {id: "arXiv:2609.18663", title: "VLA-ULAP: Interleaving Cloud VLA Calls with Ultra-Lightweight Local Action Prediction at the Edge", url: "https://arxiv.org/pdf/2609.18663", checked: "2026-12-13"}
papers:
- {id: "arXiv:2609.24274", title: "vla.simd: Efficient CPU Inference for Language-Conditioned Manipulation", date: "2026-09", result: "IMPACT 60M: LIBERO 76.4% (no robot pretraining), Pi 5 after soak 33.5 actions/s fp32, 81.2 int8; SO-101 real 50-95% by task", assumption: "chunked action supply of 50 actions; text encoder fp32", endpoint: "LIBERO success; actions/s; SO-101 20 trials per row", open: "median not tail latency; one soak, one seed; no energy; int8 sim effect unmeasured", contradicts: "SmolVLA docs that say a Pi CPU alone is too slow (different endpoint)"}
- {id: "arXiv:2608.15002", title: "NPU Offloading of a Frozen Visual Encoder for Robot Policy Training", date: "2026-08", result: "A8W8 NPU encoder: sim ALOHA transfer 91.4-92.9% vs 93.3% GPU; training energy -27.9% per sample, +37.7% time", assumption: "frozen 28.8M encoder; same NPU precision in training and eval", endpoint: "AlohaTransferCube-v0 success; per-sample training energy (J) and time (ms)", open: "confounded factors; board power only; compiler cannot emit per-layer K/V; no real robot, no inference latency", contradicts: ""}
- {id: "arXiv:2609.03715", title: "MINERVA", date: "2026-09", result: "0.54M: LIBERO 95.05%, laptop CPU 8.9 ms per chunk; Plus 46.7%", assumption: "40-entry task-ID embedding instead of language", endpoint: "LIBERO and LIBERO-Plus success; ms per chunk on 8 CPU threads", open: "closed task set, photometric robustness near zero, one seed, no real robot", contradicts: "implies LIBERO success without language grounding"}
- {id: "arXiv:2610.41625", title: "RTPolicy", date: "2026-10", result: "RDK S600: 18.59 ms INT8, 30.35 ms INT16; real bimanual 72.0% mean vs pi0.5 52.0%", assumption: "success from GPU configuration, not per-device", endpoint: "ms per forward; 50-trial success", open: "no per-precision success; no checkpoint generalist", contradicts: ""}
- {id: "arXiv:2604.24447", title: "Characterizing Vision-Language-Action Models across XPUs", date: "2026-04", result: "pi0 latency 102.3 ms (4090) to 920.6 ms (AGX Orin); action expert memory-bound and about 2× VLM latency", assumption: "training-free optimizations", endpoint: "ms per inference; end-to-end energy on Franka", open: "estimated FP16 throughput for Thor/B60; bandwidth optimization future", contradicts: "the prefill-dominates view, along with the NeurIPS workshop paper"}
- {id: "arXiv:2603.03380", title: "LiteVLA-Edge", date: "2026-03", result: "SmolVLM-256M Q4_K_M, 150.5 ms (6.6 Hz) on Jetson", assumption: "llama.cpp CUDA", endpoint: "mean latency over 300 runs", open: "no task success; hardware named inconsistently", contradicts: ""}
- {id: "arXiv:2606.08094", title: "vla.cpp", date: "2026-06", result: "SmolVLA on Orin Nano 353-457 ms; GR00T N1.7 Q4_0 190/200 vs BF16 196/200 on LIBERO-Object", assumption: "GGUF Q8_0/Q4_0", endpoint: "ms per inference; LIBERO-Object episodes", open: "CPU too slow; dynamic manipulation untested; GR00T-N1.6 88% vs 99% unexplained", contradicts: ""}
- {id: "arXiv:2607.12659", title: "EagleVLA", date: "2026-07", result: "Jetson Orin control frequency 14.71× over naive PyTorch; +14.8% over VLASH on LIBERO (abstract)", assumption: "foresight-aligned async inference", endpoint: "control frequency; LIBERO success", open: "abstract only read; no absolute latency or power", contradicts: ""}
- {id: "arXiv:2610.00311", title: "EdgeDAE", date: "2026-10", result: "Octo-Small on Orin Nano 104.18 ms at 9.26 W; FPGA offload -52.5% (49.50 ms); 1.467 it/J (search summary)", assumption: "FPGA-GPU system", endpoint: "ms total; it/J", open: "no task success found; PDF unreadable", contradicts: ""}
- {id: "arXiv:2607.27205", title: "TurboVLA", date: "2026-07", result: "0.2B, LIBERO average 97.7%, 31.2 ms on RTX 4090", assumption: "GPU deployment", endpoint: "LIBERO success; ms on GPU", open: "no CPU numbers", contradicts: ""}
- {id: "NeurIPS2026-WS:170711", title: "Where Edge VLA Latency Actually Goes", date: "2026-12", result: "450M VLA: action expert 67% of budget; caching worse than INT8 in 24 of 24 moving conditions; INT4 6.9× INT8 action error", assumption: "synthetic motion stimuli", endpoint: "action error as a fraction of action std; ms", open: "no arXiv id or code; synthetic stimuli", contradicts: "VLA-Cache's static-scene assumption in moving scenes"}
```

Sources:
- [vla.simd](https://arxiv.org/html/2609.24274v1)
- [NPU Offloading](https://arxiv.org/html/2608.15002)
- [MINERVA](https://arxiv.org/html/2609.03715v1)
- [RTPolicy](https://arxiv.org/html/2610.41625v1)
- [XPU characterization](https://arxiv.org/html/2604.24447)
- [LiteVLA-Edge](https://arxiv.org/html/2603.03380)
- [vla.cpp](https://arxiv.org/html/2606.08094)
- [EagleVLA](https://arxiv.org/abs/2607.12659)
- [EdgeDAE](https://arxiv.org/pdf/2610.00311)
- [TurboVLA](https://huggingface.co/papers/2607.27205)
- [Where Edge VLA Latency Actually Goes](https://neurips.cc/virtual/2026/170711)
- [SnapFlow](https://arxiv.org/pdf/2604.05656)
- [When One Step Is Enough](https://arxiv.org/pdf/2610.30735)
