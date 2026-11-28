# LLM project candidates: Raspberry Pi 5 + Hailo-8L

Last updated: 2026-11-08. Focus: LLM efficiency, open to other LLM research. Each project extends a specific published paper.

**How far this has been checked:** every paper's title, authors and abstract were confirmed through the arXiv API, unless noted otherwise. Only abstracts were read, not full papers. Many are preprints; venues are listed only where arXiv states one. "Gap" means a limit stated in the abstract or a difference from this board, not proof that nobody has done the extension. Hardware costs were measured on the Pi on 2026-11-06 (see [cost_study/REPORT.md](../cost_study/REPORT.md)); the projects themselves haven't been tested.

## Ranked after testing (2026-11-07)

Measured results are in [cost_study/REPORT.md](../cost_study/REPORT.md).

**A. Real-time language-guided policy split across NPU and CPU.** *Recommended, main results in.*
- **Base papers:** [SmolVLA](https://arxiv.org/abs/2506.01844), [VLALagBench](https://arxiv.org/abs/2611.03103), [Real-Time Chunking](https://arxiv.org/abs/2506.07339); closest prior art DynamicVLA (2601.22153) and 2605.08168.
- **Measured (2026-11-08):** spatial encoder compiled for the Hailo-8L (20.5 ms/frame); full policy 60-74 ms on the Pi vs. SmolVLA 30.3 s. Moving object at 5 cm/s, strict lift: **49% (real chip) vs. 4% (SmolVLA at Pi latency)**, and 40% for SmolVLA with zero latency. Still objects 80-84% on the real chip.
- **Remaining work:** live overlapped loop on the Pi (encode while acting); a non-periodic target; a quantized SmolVLA baseline; power. Novelty is in the edge measurement, not the idea.
- **Risk:** one or two seeds; simulator only.

**B. NPU vision encoder for a VLM (P1).**
- **Measured:** the encoder takes 80-93% of the time to first word on the CPU.
- **Blocker:** needs the Dataflow Compiler. Without it, this can't be tested.

**C. Attention-layer cost at long context (P5).**
- **Measured:** added time per token follows attention-layer count (2.4-2.9× for a 2.67× layer ratio), and LFM2 reaches 1.74× Llama's speed at 4,096 tokens.
- **Limit:** Zebra-Llama and AutoNeural already cover similar ground, and this doesn't use the NPU.

**Not recommended as projects on current evidence:** speculation with cache-sized drafters (best 1.17×), crops on global embeddings (33%), LLMs on the NPU.

## Status

| ID | Project | Base paper | Status |
|---|---|---|---|
| A | Real-time policy split across NPU and CPU | SmolVLA, VLALagBench | **Recommended, compiled + moving-target tested** |
| P1 | NPU vision encoder + CPU LLM | FastVLM, SmolVLM | **Candidate**, needs compiler |
| P2 | Wall-clock speedup from per-token layer skipping | FlexiDepth | Idea, recommended next |
| P3 | Certified output-layer savings on CPU | CSV-Decode | Idea, recommended next |
| P4 | Timing leaks from on-device speed-ups | Carlini & Nasr; Gu et al. | Idea, recommended next |
| P5-P10 | See below | | Ideas |

## Board facts (checked over SSH)

- Pi 5, 8 GB RAM (about 7.4 GB available), 4x Cortex-A76 at 2.4 GHz, fan cooled
- NEON and dot-product instructions; no i8mm or SVE
- Hailo-8L on PCIe Gen3 x1, HailoRT 4.20
- 29 GB SD card with 1.8 GB free now, no NVMe
- No camera or microphone, so demos use recorded data
- Sudo works; `perf` is not installed
- `hailortcli --measure-power` is not supported; `vcgencmd pmic_read_adc` reports rails including `VDD_CORE`
- MobileNetV2 on the NPU: 1,739 FPS (20-second `hailortcli run`)
- MobileNetV2 on the CPU, 4 threads (`lab6`): ONNX int8 150 FPS, ONNX FP32 69 FPS
- The `lab6` HEF outputs only 1001 class scores, so using activations requires a recompile

## Constraints

- **The Hailo-8L does not run LLMs.** Hailo lists its LLMs for the Hailo-10H. Reloading 0.8 GB of weights over PCIe would alone take about 0.8 s per token (estimate).
- **Run LLMs on the CPU:** measured 28 tok/s for Qwen3 0.6B, 14-15 tok/s for Llama 3.2 1B, 16-17 for LFM2 1.2B, 6 for Llama 3.2 3B and 2.4 for Llama 3.1 8B (Q4).
- **Generation is limited by memory bandwidth:** speed is about 11.6 GB/s divided by file size. Prompt processing is limited by compute, reaching 88 tok/s on the 1B.
- **Use 2 threads for generation with little context,** and 4 for prompts or long context.
- **Running the NPU flat out slows CPU generation by 6-28%.** Prompt processing loses 1-16%.
- **Train on the server,** except when on-device training is the research question.
- **Without the compiler:** Model Zoo CLIP ResNet-50 and 50x4 give usable language-aligned embeddings at 28 and 12 FPS, but only one global vector per image.
- **Hailo compiler:** custom NPU models need the Dataflow Compiler, which is not installed yet. From memory, it requires x86 Linux and a Hailo developer account.

## Projects

### P1. NPU vision encoder + CPU LLM (candidate)
- **Base papers:** [FastVLM](https://arxiv.org/abs/2412.13303) (CVPR 2025); [SmolVLM](https://arxiv.org/abs/2504.05299).
- **What they showed:** FastVLM reduces visual tokens by scaling the input alone, using a hybrid encoder and a 0.5B LLM, with 85x faster time to first token than LLaVA-OneVision at 1152x1152. SmolVLM-256M runs in under 1 GB of GPU memory.
- **Gap:** neither abstract covers running the encoder on a separate low-power NPU. A quick search found no such split on an 8L-class chip.
- **Measured:** the NPU runs ViT-Tiny at 50 FPS and ViT-Small at 27 FPS, 2-3 times the CPU. Feeding image tokens to Llama 3.2 1B costs about 0.6 s for 49 tokens and 2.3 s for 196, so the LLM's prompt step may matter less than the earlier 14 s estimate implied. YOLOv8s at full speed slows generation by 15-28%.
- **Extension:** compile the encoder for the Hailo-8L, with the LLM on the CPU. Measure how few visual tokens still work, using features from the real chip.
- **First check:** try compiling FastVLM's FastViTHD encoder. If it won't compile, train a small adapter from MobileNetV2 features to SmolVLM's image tokens on the server.
- **Baselines:** the same model entirely on the CPU; detector output as plain text.

### P2. Wall-clock speedup from per-token layer skipping
- **Base paper:** [FlexiDepth](https://arxiv.org/abs/2503.23798) (COLM 2025). Code and a layer-allocation dataset are open-sourced.
- **What it showed:** on Llama-3-8B, it skips 8 of 32 layers while keeping full benchmark performance. Repetitive tokens and fixed phrases need fewer layers.
- **Gap:** the abstract says it "does not yet achieve wall-clock speedup", citing varied skipping patterns and I/O overhead.
- **Extension:** test whether a single-stream CPU avoids that problem. With one sequence at a time, tokens in a batch can't have mismatched skipping patterns. This is a hypothesis; read the paper's explanation of the overhead first.
- **Measured:** generation time follows the bytes read, so skipping a layer's weights should save close to its share of time. This is a prediction.
- **First check:** retrain the router on a 1B model on the server, then time router cost against time saved per token on the Pi. A smaller model may offer fewer layers worth skipping.

### P3. Certified output-layer savings on CPU
- **Base paper:** [CSV-Decode](https://arxiv.org/abs/2511.21702).
- **What it showed:** it clusters vocabulary embeddings and uses geometric bounds to score only part of the vocabulary, with exact top-k certification. Its implementation targets GPUs.
- **Gap:** the abstract describes multi-GPU and CUDA work, not low-power CPUs. It also doesn't mention quantized weights, where the bounds may need adjusting.
- **Extension:** implement it with NEON in llama.cpp on the Pi, and test how quantization affects the guarantees.
- **First check:** profile the output layer's share of runtime. It's 21% of Llama 3.2 1B's parameters (128,256 × 2,048, from the model file). Since generation is memory-limited, the time share may be close to that, which caps the gain near 21%.

### P4. Timing leaks from on-device speed-ups
- **Base papers:** [Remote Timing Attacks on Efficient Language Model Inference](https://arxiv.org/abs/2410.17175); [Auditing Prompt Caching](https://arxiv.org/abs/2502.07776) (ICML 2025); [Whisper Leak](https://arxiv.org/abs/2511.03675).
- **What they showed:** speculative sampling and parallel decoding leak conversation topic with 90%+ precision on open-source systems. Seven API providers share prompt caches across users. Packet size and timing reveal prompt topics.
- **Gap:** these abstracts focus on network observers and remote APIs. A shared device has a different observer and different timing noise.
- **Extension:** attack speculative decoding and prompt caching on the Pi as another local process, then measure how much speed each defense costs.
- **First check:** record token timing with speculative decoding on and off across a few topics, and test whether a simple classifier beats chance.

### P5. Do hybrid LLM claims hold on a Pi?
- **Base papers:** [LFM2 Technical Report](https://arxiv.org/abs/2511.23404); [Zebra-Llama](https://arxiv.org/abs/2505.17272).
- **What they showed:** LFM2 reports up to 2x faster prefill and decode on CPUs, and ships llama.cpp packages. Zebra-Llama reduces the KV cache to 3.9% of the original at 1B.
- **Gap:** my byte-based estimate suggested KV savings might do little, but that was wrong. At 4,096 tokens, Llama 3.2 1B generation falls 65% and LFM2 44%. The added time follows the attention-layer count (16 vs. 6), and more threads help, so this cost is compute rather than memory.
- **Measured:** at 4 threads, LFM2 is 1.09× Llama's speed with no context and 1.74× at 4,096 tokens, and it has similar prompt speed. Its reported 2x prefill didn't appear in this comparison.
- **Extension:** test Zebra-Llama and other attention-layer mixes across context lengths, and separate the effects of file size and attention count.
- **First check:** LFM2 vs. Llama 3.2 is done. Zebra-Llama's checkpoints were promised "upon acceptance", so confirm they're available.

### P6. Convolutional drafter on the NPU
- **Base papers:** [Dovetail](https://arxiv.org/abs/2412.18934); [Speculative decoding for small language models](https://preview.aclanthology.org/ingest-eacl/2026.eacl-long.255.pdf) (EACL 2026; seen via search, not the arXiv check).
- **What they showed:** Dovetail drafts on a GPU and verifies on a CPU, with 1.79x-10.1x speedups on 13B models. The EACL study found that drafting cost is often the bottleneck on small models.
- **Gap:** Dovetail assumes a consumer GPU. Related NPU work ([mobile RAG](https://arxiv.org/abs/2510.15312), [OpenPangu](https://arxiv.org/abs/2603.03383)) appears to target NPUs that can run LLMs, unlike the 8L.
- **Extension:** run a tiny fixed-window convolutional drafter on the Hailo-8L, with the target LLM on the CPU.
- **Measured:** four tokens per step cost about 15% more than one on the 1B, so verification has up to about 3.5x headroom before drafting costs, shrinking at long context. Cache-sized drafters reach only 1.17x. MobileNet-size models take under 1 ms on the NPU, while ViT-Tiny's 5.7M parameters already need 12 contexts and 20 ms.
- **First check:** simulate draft acceptance on the server before compiling anything. This is the riskiest project, because a model this small may rarely draft correct tokens.

### P7. Cheap token pruning for slow prompts
- **Base papers:** [LazyLLM](https://arxiv.org/abs/2407.14057); [LearnPrunerV2](https://arxiv.org/abs/2610.36986) (ACM MM 2026).
- **What they showed:** LazyLLM speeds up prefill by 2.34x on Llama 2 7B without fine-tuning. LearnPrunerV2 keeps 99.8% of performance after pruning 77.8% of visual tokens on LLaVA-v1.5, with fixed per-layer budgets it calls hardware-friendly.
- **Gap:** neither abstract reports results on a small CPU, where prefill wait is most noticeable. Neither uses a separate detector to choose regions.
- **Extension:** apply pruning on the Pi and use NPU detections to select visual tokens without extra CPU work. It pairs well with P1.
- **First check:** on the server, keep only tokens inside detector boxes and compare answer accuracy.

### P8. Can a small quantized model detect its own hallucinations?
- **Base paper:** [Semantic Entropy Probes](https://arxiv.org/abs/2406.15927).
- **What it showed:** a probe on hidden states from a single generation approximates semantic entropy, with almost no added cost, avoiding a 5-10x sampling overhead.
- **Gap:** the abstract doesn't cover heavily quantized or 1B-class models.
- **Extension:** test whether probes survive Q4 quantization, then use one to decide when a 0.6B model should escalate to 3B.
- **First check:** train a probe on Llama 3.2 1B, then test it on Q8 and Q4 versions.

### P9. Local privacy filter on a Pi
- **Base paper:** [PAPILLON](https://arxiv.org/abs/2410.17127) (NAACL 2025).
- **What it showed:** chaining a local model with a cloud model kept high response quality for 85.5% of queries, with 7.5% privacy leakage. Data and code are available.
- **Gap:** the abstract leaves generation quality as future work and doesn't say how small the local model can go. Check which local model they used.
- **Extension:** rerun its benchmark with 0.6-3B models on the Pi, and chart leakage and quality against local model size and latency.
- **First check:** run the PUPA benchmark with Llama 3.2 1B as the local model.

### P10. Energy-optimal CPU frequency
- **Base papers:** [DVFSLM](https://arxiv.org/abs/2609.13153); [AFlex](https://arxiv.org/abs/2608.01891).
- **What they showed:** DVFSLM cuts energy per token by up to 12.4% on mobile devices by coordinating GPU and memory frequency. AFlex finds that attention and feed-forward layers have different energy-optimal GPU frequencies, saving up to 49%.
- **Gap:** DVFSLM's governor coordinates GPU and memory, and AFlex targets A800 servers. Neither abstract covers CPU-only inference.
- **Extension:** test whether AFlex's attention/feed-forward split also appears on a Pi CPU. From memory, all four cores share one clock, so you might have to switch frequency over time, and the switching cost could erase the gain.
- **Measured:** the gain is larger than DVFSLM's 12.4%. On Llama 3.2 1B, generation at 2 threads and 1.5 GHz uses 38% less energy than the default for 19% less speed; prompt processing at 1.5 GHz uses 28% less for 36% less speed. These use PMIC rails, not wall power.
- **First check:** switching frequency between prompt and generation phases, and measuring the switching cost. Attention and feed-forward splitting would need much faster switching.

## Ideas not yet tied to a paper

These need a base paper before they qualify:
- Natural-language video monitor (LLM writes detection rules, NPU watches)
- Long-term visual memory with compressed embeddings; [LiveVLM](https://arxiv.org/abs/2505.15269) may be a starting point
- Video KV reuse from an NPU change signal; start from [CodecSight](https://arxiv.org/abs/2604.06036) and [EVS](https://arxiv.org/abs/2510.14624)
- Pipeline-parallel prompt processing across cores; start from [PipeInfer](https://arxiv.org/abs/2407.11798)
- Memory-system tuning (huge pages, page size, placement); `lscpu` reports 8 NUMA nodes
- Domain-specific pruning; start from [Sheared LLaMA](https://arxiv.org/abs/2310.06694)
- Prompt injection through the camera; start from [Image Hijacks](https://arxiv.org/abs/2309.00236)
- Does quantization change behavior? Start from [Exploiting LLM Quantization](https://arxiv.org/abs/2405.18137)

## Ruled out

- Full LLM on the Hailo-8L: too large, and the chip isn't designed for it. Estimated 10-25 times slower than the CPU per token.
- Benchmark-only comparison of LLMs on a Pi: already published.
- Speculative decoding on CPU cores alone: crowded, and drafting cost is the known problem. P6 is the version to pursue.
- Long-context storage offload: there's only an SD card.

## Open questions

1. Must the project use the NPU? Ask the instructor; if so, prefer P1 or P7.
2. Can the team get the Dataflow Compiler? P1 and P6 depend on it, P7 may as well, and it would give project A spatial features (76% vs. 48% in tests so far).
3. Can the team get a USB-C power meter? PMIC rails miss converter losses and the NPU, so NPU chip power is still unmeasured.
4. Before committing to any project, read the full base paper. Only abstracts have been checked.
