# Cost of running LLMs on the Pi 5 CPU and Hailo-8L NPU

Measured 2026-11-06 on one Pi 5 8 GB with a Hailo-8L, llama.cpp commit 4b77dee (default CPU build, KleidiAI off) and HailoRT 4.20.

## Conclusions

1. **Run LLMs on the CPU.** The Hailo-8L can't run them with the tools we have, so no LLM was timed on it. Extrapolating from ViTs, a 1.2B model would take about 1.5 s per token, against 65 ms on the CPU.
2. **Run vision on the NPU.** It's 2 to 26 times faster than the CPU on the same architectures, and uses less energy even at an assumed 5 W chip power.
3. **Generation speed is limited by memory bandwidth:** about 11.6 GB/s divided by the model's file size.
4. **Two threads beat the default for generation with little context.** On Llama 3.2 1B, they're 8% faster and use 16% less energy than 4 threads. From 2,048 tokens of context, 4 threads are faster.
5. **Lowering the clock saves the most energy.** At 2 threads and 1.5 GHz, Llama 3.2 1B uses 38% less energy per token than the default and runs 19% slower.

## Cost by model

CPU only, 4 threads, 2.4 GHz, 2,048-token context.

| Model | File (GB) | Generation (tok/s) | Speed × size (GB/s) | Prompt (tok/s, 13-token prompt) | Memory (GB) | Load, cold / warm (s) | Energy (J/token) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3 0.6B Q4 | 0.40 | 28.2 | 11.2 | 146 | 1.0 | 6.1 / 1.2 | 0.28 |
| LFM2 1.2B Q4 | 0.73 | 15.8 | 11.5 | 71 | 1.4 | 10.8 / 2.2 | 0.44 |
| Llama 3.2 1B Q4 | 0.81 | 14.4 | 11.6 | 73 | 1.6 | 11.5 / 2.6 | 0.56 |
| Llama 3.2 1B Q8 | 1.32 | 8.8 | 11.6 | 45 | 2.6 | 18.0 / 2.5 | 0.79 |
| Llama 3.2 3B Q4 | 2.02 | 5.9 | 11.9 | 26 | 4.0 | 29.9 / 6.1 | 1.33 |
| Llama 3.1 8B Q4 | 4.92 | 2.4 | 11.8 | 9 | 7.5 | 76 / 94 | 3.04 |

The 8B uses nearly all of the board's 7.9 GB, and its warm load was slower than its cold load. Memory pressure is the likely cause, but we didn't confirm it. Per-model energy comes from short runs, and repeat runs differ by up to about 10%. Output quality wasn't tested.

## Why generation is memory-limited

![Generation speed against file size](figures/1_generation_vs_size.png)

Three independent results point to memory bandwidth:

- **Across models:** speed × file size stays within 11.2-11.9 GB/s across three architectures and two quantization formats.
- **Across clock speeds:** on Llama 3.2 1B at 4 threads, measured read bandwidth divided by file size predicts generation speed within 3-5%. That includes the plateau, where neither improves from 1.8 to 2.1 GHz.

  | Clock (GHz) | Read bandwidth (GB/s) | Predicted (tok/s) | Measured (tok/s) |
  |---:|---:|---:|---:|
  | 1.5 | 10.08 | 12.5 | 11.85 |
  | 1.8 | 11.30 | 14.0 | 13.48 |
  | 2.1 | 11.22 | 13.9 | 13.45 |
  | 2.4 | 11.95 | 14.8 | 14.25 |

- **Against prompt processing:** a batch reads the weights about once per four tokens (see [Batching](#batching-and-the-weight-read-staircase)), and prompt speed scales almost linearly with threads and clock. It reaches 88 tok/s, about 6 times generation speed, in the same model.

One thread is the exception. It scales directly with clock (4.35-4.45 tok/s per GHz), so it's limited by compute rather than memory. We didn't have hardware counters (`perf` isn't installed), so this evidence is strong but indirect.

**What this suggests, not yet tested:** generation should speed up roughly in proportion to the weight bytes a token avoids reading. That favors layer skipping and partial output-layer scoring.

## Threads and clock speed

![Energy against speed by thread count and clock](figures/2_threads_frequency_energy.png)

Llama 3.2 1B Q4, 384-token prompt or 96 generated tokens, two repeats, in shuffled order with cooldown between runs.

| Setting | Generation (tok/s) | J/token | Speed vs. default | Energy vs. default |
|---|---:|---:|---:|---:|
| 4 threads, 2.4 GHz (default) | 14.25 | 0.533 | | |
| 2 threads, 2.4 GHz | 15.42 | 0.449 | +8% | -16% |
| 2 threads, 1.8 GHz | 13.46 | 0.395 | -6% | -26% |
| 2 threads, 1.5 GHz | 11.47 | 0.333 | -19% | -38% |

- **The 2-thread peak holds across models at 2.4 GHz:** Qwen3 is 4% faster than at 4 threads, LFM2 and Llama 3B 7%, with 12-13% less energy on all three. At 1.5 and 1.8 GHz, 3 threads are slightly faster than 2.
- **Avoid 2.1 GHz for generation.** It adds little or no speed over 1.8 GHz at 3 or 4 threads and costs 12-16% more energy.
- **Prompt processing wants all 4 threads:** 88 tok/s at 0.105 J/token at 2.4 GHz, or 57 tok/s at 0.076 J/token at 1.5 GHz.
- **Possible setting:** llama.cpp has separate options for these phases (`-t 2 -tb 4`). We confirmed the option exists but didn't test it.

## Long context

![Generation speed against context length](figures/3_context_depth.png)

| Tokens in context | Llama 3.2 1B, 2 / 4 threads (tok/s) | LFM2 1.2B, 2 / 4 threads (tok/s) |
|---:|---:|---:|
| 0 | 15.4 / 14.5 | 17.1 / 15.8 |
| 2,048 | 7.0 / 8.8 | 11.5 / 12.7 |
| 4,096 | 3.6 / 5.1 | 7.2 / 8.9 |

- **The added time per token follows the number of attention layers.** The two models have the same width and head counts. Llama has 16 attention layers and LFM2 has 6, a ratio of 2.67. The measured ratio of added time is 2.4-2.9.
- **This cost is compute, not memory.** More threads help at long context, and process memory grows only 20% for Llama (1.6 to 1.9 GB).
- **Hybrid models pay off at long context.** LFM2 is 1.09 times Llama's speed at 4 threads with no context, and 1.74 times at 4,096 tokens.
- **Not measured:** the context length where 4 threads overtake 2, which lies somewhere between 0 and 2,048.

## CPU and NPU on the same vision models

![Vision speed and energy on CPU and NPU](figures/4_vision_cpu_vs_npu.png)

| Model | Params (M) | MACs (G) | CPU FPS | NPU FPS | NPU speedup | CPU J/frame | NPU J/frame at 1.5 W / 5 W |
|---|---:|---:|---:|---:|---:|---:|---:|
| MobileNetV2 | 3.5 | 0.30 | 67.7 | 1739 | 25.7× | 0.125 | 0.002 / 0.004 |
| ViT-Tiny | 5.7 | 1.16 | 25.4 | 49.8 | 2.0× | 0.351 | 0.076 / 0.147 |
| ResNet-50 | 25.6 | 4.09 | 9.6 | 47.6 | 4.9× | 0.941 | 0.080 / 0.154 |
| ViT-Small | 22.1 | 4.42 | 8.8 | 27.2 | 3.1× | 1.144 | 0.142 / 0.271 |
| ViT-Base | 86.6 | 17.2 | 2.6 | 8.6 | 3.3× | 3.873 | 0.440 / 0.847 |

- **The CPU results favor the NPU somewhat.** The CPU ran 32-bit float models with random weights through ONNX Runtime. An earlier class lab measured int8 MobileNetV2 at 150 FPS on this CPU, about 2.2 times the float speed. Accuracy wasn't compared.
- **NPU chip power is assumed.** The Pi's power rails don't capture the NPU. We used 1.5 W (distributor typical) and 5 W (a cap quoted by Hailo's CTO), neither checked against the datasheet. Only the host's share (about 2.3 W) is measured.
- **The host stays nearly idle:** CPU use is 1-2% for ViTs and ResNet, and 5-7% for MobileNet and YOLOv8s at full speed.

## Why the NPU doesn't suit LLM generation

No LLM ran on the NPU. Compiling one needs Hailo's Dataflow Compiler, which we don't have, and Hailo lists its LLMs for the Hailo-10H. These are estimates:

- **Weights per token:** a generated token touches each weight about once. ViT-Base uses each weight about 200 times per frame (17.2 G MACs from 86.6 M parameters).
- **Link speed:** the Pi's memory delivers about 12 GB/s, while PCIe Gen3 x1 has a theoretical limit of about 1 GB/s. Moving a 1.2B model over it takes at least 0.63 s at 4 bits or 1.26 s at 8 bits, if the weights are reloaded for every token.
- **Extrapolation:** NPU ViT latency grows by about 1.0-1.2 ms per million parameters, which gives about 1.5 s per token at 1.2B. That extends the fit about 14 times past the largest model we tested.
- **Result:** about 10-25 times slower than the CPU's 65 ms per token.

Prompt processing reuses weights more like vision does. Even so, ViT-Base's 148 G MACs/s would suggest only about 120-150 tok/s for a 1B model, against 88 on the CPU. That's a modest gain for something we can't compile.

## Running both at once

The NPU kept its frame rate in every case, within 2.3%. The LLM slowed down. Each NPU model ran flat out through `hailortcli`, so a capped camera pipeline may cost less. We couldn't test this because `hailortcli run` has no frame-rate option, and real pipelines add preprocessing work we didn't include.

| NPU workload | NPU FPS | Generation, 2 threads | Generation, 4 threads | Prompt, 2 threads | Prompt, 4 threads |
|---|---:|---:|---:|---:|---:|
| None | | 15.3 tok/s | 14.4 tok/s | 47.7 tok/s | 88.2 tok/s |
| ViT-Base | 8.6 | -6% | -8% | -1% | -1% |
| YOLOv8s | 54 | -15% | -28% | -3% | -15% |
| MobileNetV2 | ~1,700 | -14% | -20% | -2% | -16% |

The largest losses occur with the two models that use the most host CPU, but we didn't isolate the cause. Sharing the NPU between models has its own cost: run together, MobileNet and ResNet each drop to about 43 FPS, so MobileNet loses 97% of its speed.

## Batching and the weight-read staircase

![Step time against tokens per step](figures/5_weight_read_staircase.png)

Time per step on Llama 3.2 1B Q4, 4 threads, 8-token prompts and 32 generation steps. Two runs agreed within 3 ms; the table shows the first.

| Tokens per step | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 12 | 16 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Packing on (ms) | 71 | 120 | 168 | **82** | 128 | 176 | 222 | 148 | 211 | 281 |
| Packing off (ms) | 68 | 82 | 112 | 143 | 175 | 207 | 241 | 272 | 402 | 533 |

- **Model:** step time follows ⌊B/4⌋ + (B mod 4), the number of weight reads if the kernel processes four tokens per pass and each leftover token on its own. I read only part of the kernel, so this comes from timing rather than from the code. Q8, Qwen3, LFM2 and Llama 3B show the same stairs at 4 threads.
- **Four tokens cost about 15% more than one.** That's 3.5 times the throughput at best. The premium ranges from 8% on Q8 to 28% on Qwen3.
- **Two or three tokens are slower with packing on** than with it off (120 vs. 82 ms, 168 vs. 112 ms).
- **It fades with context:** the cost of 4 tokens against 1 grows from 1.15× at 256 tokens to 1.34× at 1,024 and 2.49× at 2,048 on Llama 1B. LFM2 goes from 1.13× to 1.22× to 1.75×.

**Speculative decoding on this cost model.** I replayed 360 greedy Llama 3.2 1B responses through exact speculation, using PyTorch model outputs and the Pi's 71 and 81 ms costs. The best drafters reach only 1.17× (2 MB n-gram table) and 1.14× (256 KB table). Prompt lookup reaches 1.07×. A 0.5M-parameter GRU reaches 1.06× after overfitting on about 200,000 training tokens, so better drafters aren't ruled out. Drafter run time isn't included.

## VLMs on the CPU

One slice takes 2.6–3.5 s to encode. Timings below are from one image at 4 threads, except the SmolVLM2-256M and LFM2.5 encoder times, which average two.

| Model | Slices at 512 px | Encoder | Image tokens into the LLM | Encoder share of time to first word | Generation (tok/s) | Memory (GB) |
|---|---:|---:|---:|---:|---:|---:|
| LFM2-VL-450M Q8 | 1 | 3.1 s | 0.77 s | 80% | 23 | 0.96 |
| SmolVLM2-500M Q8 | 2 | 7.0 s | 0.54 s | 93% | 22 | 1.08 |
| SmolVLM2-256M Q8 | 17 | 47 s | not separately timed | about 90% | not timed | 0.62 |
| LFM2.5-VL-1.6B Q4 | 1 | 12.6 s | not separately timed | not measured | not timed | 2.1 |

Captions looked sensible on the images I read, but accuracy wasn't scored. Moving the encoder to the NPU is the largest possible gain, and it needs the Dataflow Compiler.

## A language-guided robot policy split across NPU and CPU

**What's on the NPU today.** Model Zoo CLIP encoders run without the compiler, but output only one global embedding per image.

| HEF | FPS | Zero-shot, Imagenette, NPU / PyTorch | Output |
|---|---:|---:|---|
| CLIP ResNet-50 | 28.0 | 93.3% / 96.3% | 1024-dim global |
| CLIP ResNet-50x4 | 12.3 | 96.7% / 98.0% | 640-dim global |
| CLIP ViT-B/16 | 3.95 | 13% / 98.7% (unresolved, probably my input or output handling) | 512-dim global |

On 1,858 LIBERO frames, the ResNet-50 NPU embedding has 0.877 cosine with PyTorch, and 0.967 on held-out frames after a linear correction.

**Closed-loop results.** All on LIBERO in simulation, trained on the 1,693-episode dataset, one seed, 100 episodes per entry (about ±10 points at 95%). The small policies replan every 8 steps unless noted. The small policies share scene seeds, and SmolVLA's run uses the same starting seed through LeRobot's own evaluator, so scenes may not match exactly. Flow sampling is random.

![LIBERO success by policy](figures/6_libero_success.png)

| Policy | Spatial tasks | Object tasks |
|---|---:|---:|
| Trained SmolVLA, replanning every step | 77% | not run |
| ResNet-50 7×7 spatial features + flow head | 76% | not run |
| Global CLIP + flow head, PyTorch | 49% | 43% |
| **Global CLIP + flow head, real Hailo-8L in the loop** | **48%** | **61%** |
| Global CLIP + four crops + flow head | 33% | not run |
| ResNet-50 spatial features + L1 head | 30% (14% replanning every step) | 1% |
| Global CLIP + L1 head | 21% (9% replanning every step) | 7% |

- **The action head mattered most.** On the same global features, flow matching took spatial success from 21% to 49%.
- **Spatial detail matters next:** 76% against 49%, on the same backbone and head design.
- **Real NPU embeddings didn't hurt.** Spatial success held at 48%. Object success was higher than PyTorch (61% vs. 43%), which is unlikely to be chance alone at p≈0.01 but has no explanation yet. It needs another seed.
- **Crops hurt** rather than helped, so that compiler-free route is out.

**Cost on the Pi, measured**

| | SmolVLA, 605M parameters, CPU only | NPU + CPU policy, 12.6M-parameter head |
|---|---:|---:|
| One inference | **30.3 s** | **0.44 s** (8 flow steps, 4 threads) |
| Vision | 9.2 s | 68 ms for two frames |
| Everything else | 21.1 s | about 370 ms |
| Host power | not measured | 5.1 W, NPU chip excluded |

- **Faster head, measured 2026-11-08:** stock PyTorch was the main cost of the head, not the model. A NumPy path that runs the shared image, text and FiLM parts once gives the same actions (largest difference 7e-7) in 36 ms instead of about 305 ms at 8 flow steps. With the real Hailo-8L the full path is **106 ms** at 1 thread (NPU 68, calibration 1, head 36; 95th percentile 107), 91 ms at 4 steps and 79 ms at 1 step. This run fed two frames per inference and reused the previous inference's frames as history. Encoding the extra history frames would add an estimated 20 ms, so the simulator tests use 150 ms. Scripts: `rt_gate/pi_head2.py`, `rt_gate/pi_e2e2.py`.
- **Real-time margin (corrected 2026-11-08):** the simulator runs at 20 Hz (measured: 20 steps = 1.0 s of simulated time), not the 10 Hz in the dataset metadata. The small policy's 8-action chunk therefore lasts 0.4 s against 0.44 s of inference, about 0.9× real time, not the 1.8× stated earlier. Inference takes about 9 control steps. SmolVLA's checkpoint replans every step.
- **SmolVLA was FP32 and unoptimized.** A quantized build would be faster. Its vision stage is only 30% of the time, so moving vision alone gives at most about 1.4×.
- **Simulator pauses during inference** in the table above. The next section adds real latency and a moving object.

## Moving objects with real latency (2026-11-07/08)

**Test.** The target object rides a "belt": it slides ±5 cm sideways in a triangle wave at 5 cm/s (one-way trip 2 s) until the robot lifts it. Inference latency is simulated in control steps at 20 Hz. While a new plan is computed, the robot either keeps executing the old plan (async) or holds still (sync); each policy uses its better mode. "Lax" stops the belt once the object rises 5 mm; "strict" requires 3 cm, so a bump doesn't count. 50-100 episodes per point, 10 spatial tasks, one or two scene seeds. Code: `rt_gate/rt_eval.py`, results `/SSD/dl_imp_vla/rt/g2-g8`.

**Spatial encoder compiled for the Hailo-8L.** CLIP ResNet-50 to layer 4 plus the PCA (folded into a 1×1 conv, 7×7×64 output), Dataflow Compiler 3.34, optimization level 2, 1,536 calibration frames. 20.5 ms per frame on the chip; cosine 0.94 to PyTorch. Full spatial policy on the Pi at 1 thread: **74 ms** at 8 flow steps, **60 ms** at 4 steps (NPU 39 ms for two frames, head 35 or 21 ms; outputs match PyTorch to 2e-6). Assumes the previous frame was encoded ahead of time.

![Success vs latency at 5 cm/s](figures/7_latency_v5.png)

| 5 cm/s, latency | Spatial policy, real Hailo-8L | SmolVLA (GPU-simulated latency) |
|---|---:|---:|
| Lax, Pi latency (0.1-0.15 s vs. 30.3 s) | **52-64%** (n=50 each) | 25% (n=20) |
| Strict, Pi latency | **46-49%** (n=100 each) | **4%** (n=50) |
| Strict, zero latency (upper bound) | 46% (PyTorch) | 40% (n=100) |
| Still object, Pi latency | **80-84%** | 70% at zero latency |

- **At its real Pi latency the small policy wins by about 10×** on the strict test (49% vs. 4%), and it is at least as good as SmolVLA with zero latency (40%).
- **8-bit compilation cost nothing measurable:** real chip 80-84% still and 49% strict, against 76-78% and 44-46% in PyTorch.
- **The lax test flattered slow policies.** SmolVLA beyond 5 s scored 21-25% when a 5 mm bump stopped the belt, but 4-6% when the object had to be lifted.
- **The belt is periodic (4 s cycle), so very long delays can land in phase.** SmolVLA at 30 s is not meaningfully different from 5 s; anything past about 2 s is "fully stale".
- **Keeping an old plan running hurts more than holding still** when latency is large: spatial policy at 0.45 s, still object, 38% async vs. 78% sync. At the Pi's real latency (about 1.5 steps) the difference disappears.
- **Motion itself costs 20-30 points even at zero latency** (spatial 78% to 58%; SmolVLA 70% to 45%), and one task (task 5) fails for every policy on the belt. Success is not a function of displacement-since-observation alone (`rt_gate/stale.py`).
- **Prior art is close:** DynamicVLA (2601.22153) argues for compact fast models on moving objects; 2605.08168 compares async methods for SmolVLA on LIBERO up to 1 s. What this adds is measured edge-board latency (60 ms vs. 30 s on the same $100 board) and the NPU compile.

## How far to trust this

- **Rounds 3 and 4 were discarded:** I truncated the driver by mistake, and samplers accumulated. All batching and VLM numbers here come from clean reruns (rounds 5 and 6), except for CLIP accuracy, which isn't timing-sensitive.
- **Round 1 was contaminated by heat,** reaching 83 °C with soft throttling, and by a memory-test crash and a too-large default context. Headline results come from round 2, which cooled to about 58 °C before each run and shows no throttling.
- **Repeatability:** the same configuration in separate stages gave 15.34-15.43 tok/s at 2 threads and 14.25-14.53 at 4 threads. Energy for the same setting repeated within about 3% on longer runs and up to about 10% on the shortest.
- **Power excludes converter losses and the NPU.** There was no wall meter, so use the energy figures for comparison rather than as absolute values. All energy figures include about 2 W of idle power.
- **Scope:** one board, one llama.cpp build, and speed only. Q4_0, KleidiAI and other runtimes such as MNN weren't tested and could change the absolute speeds.

## Reproduce

- Scripts: `scripts/` (`03_round2.py` is the main run)
- Raw data: `raw/results` (round 1), `raw/results2` (round 2), `raw/results5`, `raw/results6`, `raw/results7`
- Closed-loop code and results: `../vla_gate/`, `../spec_gate/`
- Figures 5 and 6: `python3 analysis/figures2.py`
- Tables and figures 1–4: `python3 analysis/figures.py`, which writes `analysis/model_cost.csv`, `analysis/grid.csv`, `analysis/vision_cpu_npu.csv` and `figures/`
