I've filled the frontier template below, searched through 2026-12-12. There was no `literature.md` in the folder, so nothing was skipped as already known. Five rows rest on a search snippet, abstract or project page I couldn't open fully, and are marked "unverified". These are A1-FM, AVA-VLA, the Princeton thesis, CIG's base model and setup, and VPP2.

The points most likely to affect the project's numbers:
- **LIBERO-Plus instruction text:** about 85% of its instructions contain file-name codes. That hurts small text encoders and muddies "language robustness" scores (TurboVLA goes from 68.9 to about 82.1 with clean instructions).
- **LIBERO-PRO Task scores depend on which instruction is passed:** π0.5 scores 0.01 or 0.26 depending on it.
- **No paper measures success for the same policy in simulation versus on a board.** Nothing small runs in real time on a Pi or NPU either.

```frontier
# Frontier: what works best now, for each goal in CHARTER.md (the PI keeps it; a literature reader fills it)

Refreshed: 2026-12-12 (by literature reader call scouts/frontier-261212/r_claude; searched through 2026-12-12)
Refresh when older than about two weeks, when the user asks for the latest work, or when a scout / gate / user names a
method that beats a row here. Gaps and areas are chosen from this file, never the other way round.

Protocol warnings that apply to every table below:
- (P1) LIBERO-Plus: about 85% of instructions carry file-name codes such as "view 317 15 100 0 0 initstate 0". Short-context
  text encoders are hurt by them: TurboVLA-FT scores 68.9 on the official text and about 82.1 on the parent task's clean
  instruction (github PrahladhRaja/vla-liberoplus, README, community, not peer-reviewed).
- (P2) LIBERO-Plus "zero-shot" (trained on LIBERO only) and "+PT / augmented" (trained on perturbed data) rows are not comparable.
- (P3) LIBERO-PRO Task column: by default the policy gets the original task's file-name instruction. π0.5's Task mean is
  0.01 that way and 0.26 with the BDDL (new-task) instruction (arXiv:2611.23517 App. C, Table IX, citing an issue thread).
- (P4) LIBERO-Plus runs 1 trial per task (10,030 cells); the project's 210-cell Spatial subset is not the full benchmark.

## Goal A: board-confirmed gain on a harder benchmark (LIBERO-Plus / LIBERO-PRO) at matched on-board cost (latency per decision, energy)
Ranked by robustness success among methods small enough to matter. Rows above about 1B parameters are rivals, not peers. No row was measured on a Pi, NPU or Jetson.
| Rank | Method or account (paper id, date) | Result on the goal's metric, or evidence (setting, numbers) | Cost | Code | What limits it (failure, assumption, open point, with the passage) |
|---|---|---|---|---|---|
| 1 (LIBERO-PRO, small) | RageVLA (arXiv:2611.23517, 2026-11) | LIBERO-PRO total 0.72 (s1, 0.21B) and 0.73 (n1, 0.27B), 12,000 episodes, one perturbation at a time. π0.5's leaderboard total is 0.53 (Table III). Pos+Task mean 0.55 vs at most 0.11 for prior VLAs (Table IV). Spatial Pos 0.53 vs π0.5 0.20 | 0.21B; DINOv3 perception plus TinyCLIP plus a flow DiT; chunk of 20, 10 executed, 10 Euler steps. Latency not reported | ? | Augmentations (re-layout, environment and surface transplants, paraphrase) are the same families LIBERO-PRO tests, and the Env test files were made with LIBERO-PRO's own code (Sec. V-A). Single seed; baselines copied from the leaderboard. Sec. VI: "all results are in simulation"; displacements ≥28 cm "still roughly halve the success"; shuffled positions 0.965 → 0.215 |
| 2 (LIBERO-Plus, perturbed-trained, small) | TurboVLA fine-tuned on LIBERO-Plus (community repo vla-liberoplus, 2026) | LIBERO-Plus 68.9 on official text, about 82.1 on clean instructions (P1). Released TurboVLA: 45.5. Standard LIBERO 96.5 | 216M; 2.56 ms per executed action on an A30; 0.43 GB | yes (repo) | Not peer-reviewed. One epoch of fine-tuning on the LIBERO-Plus training mix, so training and test perturbations overlap. A30 only, no edge device |
| 3 (LIBERO, small baseline) | TurboVLA (arXiv:2607.27205, 2026-07) | LIBERO avg 97.6 (Sp 97.0, Ob 100, Go 98.2, Lo 95.2) vs π0.5 96.9, VLA-Adapter 97.3, SmolVLA 87.3 (Table 1). No language gives 68.5; a task-ID embedding gives 96.6 (Table 3) | 0.2B; 31.2 ms and 0.9 GiB on an RTX 4090; 7.42 ms with CUDA Graph (Table 6) | yes (github H-EmbodVis/TurboVLA) | Sec. 5: "not specifically designed for open-ended commands"; no LIBERO-Plus or PRO results in the paper. Task-ID ≈ language (96.6 vs 97.6) means LIBERO does not test grounding |
| 4 (LIBERO-Plus, perturbed-trained, large) | CIG, Counterfactual Instruction Grounding (NeurIPS 2026 poster 152584) | LIBERO-Plus 86.3; RoboCasa 71.3 | A contrastive loss added to an already fine-tuned VLA; base model not named | yes (github SeeYooLeo/CIG-RoboCasa-Kitchen) | Unverified: base model, protocol (P2) and instruction text (P1) are not on the poster page; no arXiv version found |
| 5 (LIBERO-Plus, perturbed-trained, large) | CoTinyVLA (arXiv:2607.25487, 2026-07) | LIBERO-Plus suite totals: Sp 90.8, Ob 87.3, Go 86.6, Lo 80.7. Robot-init 44–74 is the weak axis; Long-Language 68.9 | 0.9B; 1.37 s median per step on an L40S (76% is chain-of-thought generation); 35B teacher labels | ? | Fine-tuned on all four LIBERO-Plus suites with no stated held-out split. Single seed; sim only; "semantic equivalence of the generated paraphrases … was not evaluated". Far over the board's cost |
| 6 (LIBERO-Plus, perturbed-trained, 7B) | SRPO online RL (arXiv:2511.15605, CVPR 2026) | LIBERO-Plus 82.1, up from 30.7 (OpenVLA*-One), trained in perturbed environments (Table 2). Zero-shot block: 59.6 | 7B OpenVLA* with online RL | yes (siiRL) | Needs online RL in perturbed simulators; the perturbation source is not specified. Camera 83.4 but Robot-init 62.0 |
| 7 (LIBERO-Plus, perturbed-trained, 7B) | OpenVLA-OFT+ (arXiv:2510.13626, CVPR 2026) | 79.5 (Table 2); 79.6 in the text; 80.5 on a community re-run. Camera 92.8, Robot 30.3 | 7.5B; 17.9 ms per executed action on an A30 | yes | Robot-init stays at 30.3 even after perturbed training: the one axis that augmentation does not fix |
| 8 (LIBERO-Plus, zero-shot) | NF-VLA (arXiv:2611.20314, 2026-11) | 72.6 zero-shot; Robot 53.8 (best zero-shot); Language 64.8 (below OFT's 79.5); LIBERO 98.4 | 303M flow plus a SmolVLM-500M backbone; 74.1 ms per chunk on an RTX 4080S | ? | No limitations section; "perturbation-dependent robustness profile". Language is the weak axis |
| 9 (LIBERO-Plus, zero-shot) | A1-FM (2026-04, via sota2 leaderboard) and AVA-VLA (LIBERO-Plus README list) | 75.3 and 74.7 | ? | ? | Unverified: leaderboard snippets only; for A1-FM the average does not equal the mean of its suites |
| 10 (tiny control) | MINERVA (arXiv:2609.03715, 2026-09) | 0.54M parameters: LIBERO 95.1; LIBERO-Plus 46–56; photometric robustness ≈0 | 5–9 ms per chunk on a laptop CPU | ? | Task-ID permutation drops success to near chance, so LIBERO conditioning is task selection. Shows that standard LIBERO does not separate a 0.5M policy from π0.5 |
| ref (agentic, out of scope) | HarnessPAI (arXiv:2609.29166); RoboDuo (arXiv:2610.34108) | LIBERO-PRO 96.5 (HarnessPAI); 8-condition mean 32.05 → 39.33 for frozen π0.5 (RoboDuo) | Off-board LLM or coding agent | ? | Violates "fully on the Pi" (CHARTER 2b) |
| ref | VPP2 (arXiv:2610.10270) | LIBERO-PRO overall 45.0 vs π0.5 11.0 | Video-prediction VLA | ? | Unverified: its π0.5 = 11.0 uses a different aggregation from the 0.53 leaderboard total (P3) |

- Strongest rival account of why #1 (RageVLA) works: the gains come from matching the training augmentation to the
  benchmark's perturbation families, not from its object-position perception engine. Evidence: Env files were generated
  with LIBERO-PRO's own code; no colour or texture augmentation, and the Obj column on LIBERO-10 is weak (0.45, Sec. VI).
  The same pattern holds on LIBERO-Plus (OpenVLA-OFT+ 69.6 → 79.5, TurboVLA 45.5 → 68.9, SRPO 30.7 → 82.1, all from
  perturbed training). RageVLA's own mechanism tests (Sec. V-D, Fig. 5-6, Table VII) are the passages to check.
- What no method here does yet: (i) any LIBERO-Plus or LIBERO-PRO number measured on a CPU, NPU or Jetson board.
  Every row is sim on a desktop GPU. (ii) Robot-initial-state robustness above about 62 for any model, perturbed
  training included (Robot column: OFT+ 30.3, SRPO 62.0, CoTinyVLA 44–74). (iii) A ≤0.3B model with a full LIBERO-Plus
  total that uses clean instructions and a held-out perturbation split.

## Goal A2: distillation from a large VLA into a small policy (relevant to the "BC on teacher rollouts" baseline)
| Rank | Method or account (paper id, date) | Result on the goal's metric, or evidence (setting, numbers) | Cost | Code | What limits it (failure, assumption, open point, with the passage) |
|---|---|---|---|---|---|
| 1 | Multi-teacher on-policy distillation with a velocity loss (arXiv:2610.21522, 2026-10) | Abstract: +22.55 absolute on LIBERO-40, +33.4 on CALVIN, +22.6 on MT50. Beats action-loss OPD and teacher-rollout SFT by 6.4–9.5 on LIBERO-40 | Student rollouts in simulation; teacher velocity queried along the student's flow path | ? | Only the abstract was read (PDF not parsed); student size and baseline not verified. No robustness benchmark |
| 2 | VLA-AD (arXiv:2605.16241, 2026-05) | 158M student vs π0.5-4B teacher (Table 2): mean 94.5 vs 90.5 (Sp 93.0, Ob 96.5, Go 94.0) | 13.2 Hz on an RTX 4090; VLM labels used offline only | ? | Limitations: "only three in-domain LIBERO suites"; LIBERO-PRO untested; single seed; no edge-latency measurement. The teacher scores only 90.5 here (π0.5 reaches 96.9 elsewhere), so "beats the teacher" may reflect a weak teacher run. Its "pp" labels are actually relative changes |
| 3 | Princeton thesis on π0.5 distillation (2026-04) | BC-Transformer 51.8 → 63.9 and SmolVLA 84.25 → 86.5 when trained on π0.5 rollouts vs human demos at equal data. Rollouts from perturbed initial states improve robustness | Teacher rollouts | ? | Unverified: abstract only |
| 4 | Verify, Act, Distill (arXiv:2610.14885) | LIBERO-Plus +3.9 ± 1.4 paired, on a 35-task subset | Test-time compute, then distillation | ? | The gain "essentially vanishes without its success filter" (snippet) |

- Strongest rival account: on-policy correction (the student's own states labelled by the teacher, as in #1 and DAgger)
  rather than offline teacher-rollout BC accounts for the gains; #1 reports the comparison directly.
- What no method here does yet: measures whether a distilled student inherits the teacher's LIBERO-Plus or LIBERO-PRO
  robustness profile per perturbation family; distils for an NPU and int8 target.

## Goal B: instruction grounding and paraphrase robustness without an off-board LM (understanding; ranked by evidence)
| Rank | Method or account (paper id, date) | Result on the goal's metric, or evidence (setting, numbers) | Cost | Code | What limits it (failure, assumption, open point, with the passage) |
|---|---|---|---|---|---|
| 1 | LIBERO-Para: object-level paraphrase is the bottleneck, and failures are planning-level (arXiv:2603.28301, EMNLP 2026) | LIBERO-Goal → Para success (Table 2): π0.5 97.6 → 71.4; VLA-Adapter (0.6B) 98.2 → 46.3; X-VLA 97.8 → 62.1; Xiaomi-R0 98.8 → 76.0. Object paraphrase costs 19.8–51.0 pp; 79.5–95.5% of failures pick the wrong task (Table 4) | Test: 4,000+ paraphrases on LIBERO-Goal, PRIDE metric | data on HF (HAI-Lab/LIBERO-Para) | "evaluates VLA models within the LIBERO simulation"; "single variation type along each axis at a time". Smallest model tested is 0.6B |
| 2 | Instruction acts as a task-ID selector (MINERVA arXiv:2609.03715; TurboVLA Table 3; LIBERO-Plus Sec. 2.3 Finding 3) | A permutation of the task-ID mapping drops success to near chance (MINERVA). Task-ID 96.6 vs language 97.6 (TurboVLA). LIBERO-Plus: "almost all models ignore the language instructions" (Sec. 8) | Cheap: blank-instruction or permutation test | — | Rival: LIBERO-Plus language scores are confounded by file-name codes (P1), so "insensitivity" is partly a text artifact for small encoders |
| 3 | Instruction shortcut overrides visual grounding (arXiv:2611.32206, 2026-11) | LIBERO-PRO Object Position, 6 VLAs: models reach toward the training location. PSG raises reach 22.0 → 52.6% and success 16.6 → 40.8% | Pathway-masking intervention | ? | Abstract only; masking the direct instruction-to-action pathway restores reaches to moved objects |
| 4 | CIG: the imitation optimum is language-invariant, so a contrastive counterfactual loss fixes it (NeurIPS 2026) | LIBERO-Plus 86.3 | A loss at the continuation stage | yes | See Goal A row 4 (unverified protocol) |
| 5 | LIBERO-CF with Counterfactual Action Guidance (arXiv:2602.17659); IGAR / ICBench (arXiv:2603.06001, ECCV 2026) | CAG: π0.5 +9.7% language-following, +3.6% success, training-free. IGAR: train-free attention recalibration on 30 LIBERO tasks | CAG needs a second, language-free policy (2× compute) | ? | Tested on large VLAs only |
| 6 | IndustrialVLA-Bench (arXiv:2609.25562) | Clean → Para drop: π0.5 25.19 pp, UnifoLM 15.67 pp. The LIBERO-Plus language rank does not equal the LIBERO-Para rank (Cosmos Policy is 2nd vs 5th) | — | ? | Unverified beyond the snippet (PDF not parsed) |

- Strongest rival account of #1: object-paraphrase failure comes from the frozen or small text encoder's lexical
  coverage (word-level out-of-vocabulary), not from a policy that ignores language. Evidence for it: TurboVLA is
  "robust to the choice of text backbone" only on in-distribution instructions (Table 4), and its T5 variant drops under
  RoboTwin randomisation (Table 11). Observation that would decide between them: a fixed-scene object-synonym swap
  with the encoder's embedding distance controlled.
- What no method here does yet: paraphrase or counterfactual grounding measured on a ≤0.3B on-device policy, or on
  hardware. No method fixes object-synonym failures without an LM or VLM at inference.

## Goal C: board-vs-sim gap, timing, latency and chunk execution under compute limits
| Rank | Method or account (paper id, date) | Result on the goal's metric, or evidence (setting, numbers) | Cost | Code | What limits it (failure, assumption, open point, with the passage) |
|---|---|---|---|---|---|
| 1 | A2C2 in a head-to-head of async-delay methods (arXiv:2605.08168, 2026-05) | LIBERO with SmolVLA (H=50): A2C2 leads by about 10 pp at d = 4, 8 and 15. At d=20: A2C2 ≈58, VLASH ≈56 (oracle states), TT-RTC 25–33, IT-RTC ≈20, naive 10–12. IT-RTC is best at d=0 (≈75) | 1.75× FLOPs per chunk (32M residual net); 412 ms vs 405 ms naive on an RTX 3090 | ? | Sec. 7: delay is a fixed integer; hyperparameters not retuned; "Simulation only"; 10 rollouts per task |
| 2 | Training-time RTC (arXiv:2512.05964, 2025-12) | Kinetix: beats IT-RTC at delay ≥2, marginally worse at 0–1. π0.6 real tasks: parity with IT-RTC and cheaper | Zero inference overhead; fine-tune with simulated delay and action-prefix conditioning | ? | Fixed d_max at training. Rival Soft RTC (arXiv:2605.25537): 0.809 vs 0.815 solve rate, 9–10% less jerk at high delay |
| 3 | FASTER horizon-aware sampling schedule (arXiv:2603.19199, 2026-03) | Time-to-first-action sets reaction time; near-term actions in 1 step, about 10× compression on π0.5 and X-VLA; real table tennis | Inference schedule change | ? | Abstract only, no numbers. Treats latency as constant |
| 4 | Leap-VLA stale-context conditioning (arXiv:2611.01011, 2026-10) | Cache age fed in through AdaLN and age-dependent corruption at training: LIBERO 95.2 at 1 s refresh vs 96.3 matched; 97.1 with soft-nudge | Large VLM at low rate | ? | No hardware or LIBERO-Plus results reported |
| 5 | RTPolicy on BPU boards (arXiv:2610.41625, 2026-10) | 32.9 Hz on RDK S600 (INT16, abstract; INT8 in another snippet); RoboTwin 2.0 52.26; real bimanual 72.0 | Edge BPU | ? | Sim and real are measured on different task sets, not as a paired gap |
| 6 | Profiling and runtimes (VLA-HWBench arXiv:2610.34717; vla.cpp arXiv:2606.08094; Jetson-PI arXiv:2607.12659; VLA-Perf arXiv:2602.18397) | Orin Nano: memory, not latency, is the binding limit (2606.08094); Jetson-PI 8.66× control frequency | — | ? | Latency only, no task success on board |
| 7 | NPU offloading of a frozen encoder (arXiv:2608.15002) | INT8 NPU-vs-GPU feature agreement; AlohaTransferCube | — | ? | "evaluation runs in simulation" (snippet) |

- Strongest rival account of #1: A2C2's margin comes from closed-loop residual correction using fresh observations
  (feedback) rather than from better chunk consistency; IT-RTC and TT-RTC only enforce continuity.
- What no method here does yet: a paired sim-vs-hardware success gap for the same policy under its real (variable)
  delay. Surveys say few works measure it (arXiv:2611.18372). Delay-method comparisons all assume a fixed integer delay.
  No VLA-class policy runs in real time on a Raspberry Pi: LiteVLA takes about 11.1 s per query on a Pi 4
  (arXiv:2511.05642).

## Disagreements between readers
- Single reader in this call. Conflicts between sources:
  - OpenVLA-OFT+ LIBERO-Plus total: 79.5 (Table 2) vs 79.6 (text and README) vs 80.5 (community re-run).
  - UniVLA total: 42.9 (paper, SRPO) vs 43.9 (README, NF-VLA).
  - OpenVLA-OFT: 69.6 (paper) vs 68.7 (community re-run).
  - π0.5 LIBERO-PRO Task: 0.01 vs 0.26, depending on the instruction source (P3).
  - VLA-AD "pp" labels vs relative %.
```

```searches
searches:
- {query: "LIBERO-Plus leaderboard robustness VLA 2026", where: "web / arXiv / CVPR", hits: ["arXiv:2510.13626 LIBERO-Plus"], open: "π0.5 not in the official table; 1 trial per cell"}
- {query: "LIBERO-PRO benchmark results VLA 2026 state of the art", where: "web / arXiv", hits: ["arXiv:2510.03827 LIBERO-PRO", "arXiv:2602.06556 LIBERO-X", "arXiv:2603.13966 vla-eval"], open: "no live ranked leaderboard found"}
- {query: "TurboVLA edge vision-language-action", where: "arXiv / HF", hits: ["arXiv:2607.27205 TurboVLA", "arXiv:2507.14049 EdgeVLA"], open: "no LIBERO-Plus/PRO in paper"}
- {query: "VLA on Raspberry Pi or Jetson Orin Nano real-time small policy arXiv 2026", where: "arXiv", hits: ["arXiv:2603.03380 LiteVLA-Edge", "arXiv:2511.05642 LiteVLA", "arXiv:2510.25122 NanoVLA", "arXiv:2607.12659 Jetson-PI", "arXiv:2606.08094 vla.cpp"], open: "no real-time VLA on Pi"}
- {query: "distilling vision-language-action model into small student policy arXiv 2026 LIBERO", where: "arXiv", hits: ["arXiv:2605.16241 VLA-AD", "arXiv:2610.21522 Multi-Teacher OPD", "arXiv:2611.25777 Hindsight Self-Distillation"], open: "no OOD tests of students"}
- {query: "VLA leaderboard LIBERO-Plus pi0.5 total success 2026 robust fine-tuning", where: "web", hits: ["sota2 LIBERO-Plus zero-shot page", "github sylvestf/LIBERO-plus"], open: "π0.5 LIBERO-Plus total not found"}
- {query: "LIBERO-Plus state-of-the-art robustness VLA total arXiv 2026", where: "web extended", hits: ["arXiv:2611.20314 NF-VLA", "arXiv:2604.11757 StarVLA-α", "arXiv:2607.13429"], open: "StarVLA-α table not parsed"}
- {query: "SRPO VLA LIBERO-Plus 82.1", where: "arXiv / CVPR", hits: ["arXiv:2511.15605 SRPO"], open: "perturbation source unspecified"}
- {query: "LIBERO-PRO pi0.5 results method improves LIBERO-PRO 2026", where: "web extended", hits: ["arXiv:2609.29166 HarnessPAI", "arXiv:2610.10270 VPP2", "arXiv:2610.34108 RoboDuo", "github adm080/libero-pro-search-distill"], open: "protocols differ (Task instruction source)"}
- {query: "real-time chunking action chunk delay flow policy 2026", where: "arXiv", hits: ["arXiv:2506.07339 RTC", "arXiv:2603.19199 FASTER"], open: "constant-latency assumption"}
- {query: "training-time action conditioning real-time chunking", where: "arXiv", hits: ["arXiv:2512.05964 TT-RTC", "arXiv:2605.25537 Soft RTC", "arXiv:2605.08168 async comparison"], open: "fixed delay; sim only"}
- {query: "paraphrase robustness VLA LIBERO 2026", where: "arXiv / ACL", hits: ["arXiv:2603.28301 LIBERO-Para", "arXiv:2609.25562 IndustrialVLA-Bench", "arXiv:2608.02497 Grounded Semantic Re-Binding", "arXiv:2611.23517 RageVLA"], open: "no ≤0.3B model tested"}
- {query: "VLA language grounding counterfactual swapped objects LIBERO 2026", where: "arXiv / NeurIPS", hits: ["arXiv:2602.17659 LIBERO-CF", "arXiv:2603.06001 IGAR", "NeurIPS 2026 152584 CIG"], open: "large VLAs only"}
- {query: "lightweight VLA under 300M LIBERO-Plus November 2026", where: "web extended", hits: ["github PrahladhRaja/vla-liberoplus", "arXiv:2611.01011 Leap-VLA", "arXiv:2604.20834 PokéVLA"], open: "file-name instruction artifact"}
- {query: "robot policy NPU int8 Hailo / edge TPU / Rockchip sim-to-hardware gap 2026", where: "arXiv", hits: ["arXiv:2604.10170 DC-QFA", "arXiv:2610.41625 RTPolicy", "arXiv:2608.15002 NPU offloading"], open: "no Hailo result; no paired gap"}
- {query: "distilled student robustness LIBERO-Plus / LIBERO-PRO 2026", where: "arXiv", hits: ["arXiv:2607.25487 CoTinyVLA", "arXiv:2609.03715 MINERVA", "arXiv:2610.14885 Verify-Act-Distill"], open: "inheritance of teacher robustness untested"}
- {query: "same policy sim vs on-device success gap async VLA 2026", where: "arXiv", hits: ["arXiv:2605.08168", "arXiv:2602.18397 VLA-Perf", "arXiv:2607.02646 EVA-Client", "arXiv:2611.18372 survey", "arXiv:2610.34717 VLA-HWBench"], open: "no paired sim-vs-board success measurement"}
refs:
- {id: "arXiv:2510.13626", title: "LIBERO-Plus: In-depth Robustness Analysis of Vision-Language-Action Models", url: "https://arxiv.org/html/2510.13626v3", checked: "2026-12-12"}
- {id: "arXiv:2510.03827", title: "LIBERO-PRO: Towards Robust and Fair Evaluation of Vision-Language-Action Models Beyond Memorization", url: "https://arxiv.org/abs/2510.03827", checked: "2026-12-12"}
- {id: "arXiv:2607.27205", title: "TurboVLA: Real-Time Vision-Language-Action Model at 32 Hz on an RTX 4090 with <1 GB VRAM", url: "https://arxiv.org/html/2607.27205v3", checked: "2026-12-12"}
- {id: "github:PrahladhRaja/vla-liberoplus", title: "vla-liberoplus", url: "https://github.com/PrahladhRaja/vla-liberoplus", checked: "2026-12-12"}
- {id: "github:sylvestf/LIBERO-plus", title: "LIBERO-plus repository leaderboard", url: "https://github.com/sylvestf/LIBERO-plus", checked: "2026-12-12"}
- {id: "arXiv:2611.23517", title: "RageVLA: Augmentation-Trained Perception and Action for State-of-the-Art Robustness on LIBERO", url: "https://arxiv.org/html/2611.23517", checked: "2026-12-12"}
- {id: "arXiv:2511.15605", title: "SRPO: Self-Referential Policy Optimization for Vision-Language-Action Models", url: "https://arxiv.org/html/2511.15605v2", checked: "2026-12-12"}
- {id: "arXiv:2611.20314", title: "NF-VLA: A Normalizing-Flow Baseline for Vision-Language-Action Learning", url: "https://arxiv.org/html/2611.20314", checked: "2026-12-12"}
- {id: "arXiv:2607.25487", title: "CoTinyVLA: Chain-of-Thought Distillation for a ...", url: "https://www.alphaxiv.org/abs/2607.25487", checked: "2026-12-12"}
- {id: "NeurIPS2026:152584", title: "Counterfactual Instruction Grounding for Vision-Language-Action Models", url: "https://neurips.cc/virtual/2026/poster/152584", checked: "2026-12-12"}
- {id: "arXiv:2603.28301", title: "LIBERO-Para: A Diagnostic Benchmark and Metrics for Paraphrase Robustness in VLA Models", url: "https://arxiv.org/html/2603.28301v1", checked: "2026-12-12"}
- {id: "arXiv:2611.32206", title: "Seeing Is Not Reaching: Instruction Shortcuts Override Visual Grounding in Vision-Language-Action Models", url: "https://arxiv.org/abs/2611.32206", checked: "2026-12-12"}
- {id: "arXiv:2602.17659", title: "When Vision Overrides Language: Evaluating and Mitigating Counterfactual Failures in VLAs", url: "https://arxiv.org/abs/2602.17659", checked: "2026-12-12"}
- {id: "arXiv:2603.06001", title: "IGAR / ICBench (linguistic blindness)", url: "https://arxiv.org/abs/2603.06001", checked: "2026-12-12"}
- {id: "arXiv:2609.25562", title: "IndustrialVLA-Bench: A Traceable Multi-Axis Evaluation of Open Robot Policy Models", url: "https://arxiv.org/pdf/2609.25562", checked: "2026-12-12"}
- {id: "arXiv:2609.03715", title: "MINERVA: How Small Can a Manipulation Policy Be and Still Solve LIBERO?", url: "https://arxiv.org/abs/2609.03715", checked: "2026-12-12"}
- {id: "arXiv:2605.16241", title: "Offline Semantic Guidance for Efficient Vision-Language-Action Policy Distillation", url: "https://arxiv.org/html/2605.16241v1", checked: "2026-12-12"}
- {id: "arXiv:2610.21522", title: "Multi-Teacher On-Policy Distillation for Flow-Based Vision-Language-Action Models", url: "https://arxiv.org/abs/2610.21522", checked: "2026-12-12"}
- {id: "princeton-thesis-2026", title: "Princeton thesis on distilling VLAs for robust manipulation", url: "https://theses-dissertations.princeton.edu/entities/publication/4602f31b-5ebb-4b1b-ba49-60bef1d5f0af", checked: "2026-12-12"}
- {id: "arXiv:2610.14885", title: "Verify, Act, Distill: Turning Test-Time Compute into Test-Time Adaptation for Vision-Language-Action Models", url: "https://arxiv.org/pdf/2610.14885", checked: "2026-12-12"}
- {id: "arXiv:2605.08168", title: "comparison of IT-RTC, TT-RTC, VLASH, A2C2 under inference delay", url: "https://arxiv.org/html/2605.08168", checked: "2026-12-12"}
- {id: "arXiv:2512.05964", title: "Training-Time Action Conditioning for Efficient Real-Time Chunking", url: "https://arxiv.org/abs/2512.05964", checked: "2026-12-12"}
- {id: "arXiv:2605.25537", title: "Action-Prior Denoising for Smooth Real-Time Chunking", url: "https://arxiv.org/abs/2605.25537", checked: "2026-12-12"}
- {id: "arXiv:2603.19199", title: "FASTER: Rethinking Real-Time Flow VLAs", url: "https://arxiv.org/abs/2603.19199", checked: "2026-12-12"}
- {id: "arXiv:2611.01011", title: "Leap-VLA: High-Rate Robot Control from a Low-Rate VLM Backbone", url: "https://arxiv.org/abs/2611.01011", checked: "2026-12-12"}
- {id: "arXiv:2610.41625", title: "RTPolicy: Real-Time (32.9 Hz) Multi-View Visuomotor Policy for Robotic Manipulation on Edge Devices", url: "https://arxiv.org/abs/2610.41625", checked: "2026-12-12"}
- {id: "arXiv:2511.05642", title: "Lite VLA: Efficient Vision-Language-Action Control on CPU-Bound Edge Robots", url: "https://arxiv.org/html/2511.05642v1", checked: "2026-12-12"}
- {id: "arXiv:2611.18372", title: "Vision-Language-Action Models: A Life-Cycle Survey of Design, Training and Deployment", url: "https://arxiv.org/pdf/2611.18372", checked: "2026-12-12"}
- {id: "arXiv:2608.15002", title: "NPU Offloading of a Frozen Visual Encoder for Robot Policy Training", url: "https://arxiv.org/pdf/2608.15002", checked: "2026-12-12"}
- {id: "arXiv:2609.29166", title: "HarnessPAI: An Evolving Harness for Physical AI", url: "https://arxiv.org/html/2609.29166v1", checked: "2026-12-12"}
- {id: "arXiv:2610.10270", title: "Video Prediction Policy 2: Predict Better, Act Better", url: "https://arxiv.org/pdf/2610.10270", checked: "2026-12-12"}
- {id: "arXiv:2610.34108", title: "RoboDuo: Attempt, Check and Atomic Recovery through Code for Vision-Language-Action Models", url: "https://arxiv.org/pdf/2610.34108", checked: "2026-12-12"}
- {id: "sota2:libero-plus-zero-shot", title: "Success rate on LIBERO-Plus zero-shot", url: "https://sota2.com/research/sota/success-rate-on-libero-plus-zero-shot", checked: "2026-12-12"}
papers:
- {id: "arXiv:2611.23517", title: "RageVLA", date: "2026-11", result: "LIBERO-PRO total 0.72/0.73 (0.21B/0.27B) vs π0.5 0.53; Pos+Task 0.55 vs ≤0.11", assumption: "augmentation families match the test perturbations; single seed", endpoint: "LIBERO-PRO success fraction, 12,000 episodes", open: "sim only; no latency; ≥28 cm displacement halves success; shuffled positions 0.965→0.215", contradicts: "LIBERO-PRO claim that small models collapse"}
- {id: "arXiv:2607.27205", title: "TurboVLA", date: "2026-07", result: "LIBERO 97.6 at 31.2 ms, 0.9 GiB, 0.2B (RTX 4090); task-ID 96.6 vs language 97.6", assumption: "desktop GPU", endpoint: "LIBERO success %, ms per chunk", open: "no LIBERO-Plus/PRO; open-ended commands", contradicts: ""}
- {id: "github:PrahladhRaja/vla-liberoplus", title: "vla-liberoplus", date: "2026", result: "TurboVLA LIBERO-Plus 45.5 → 68.9 after fine-tuning; about 82.1 with clean instructions; 2.56 ms on A30", assumption: "1 trial per task; fixed order; McNemar tests", endpoint: "LIBERO-Plus %", open: "not peer-reviewed", contradicts: "reading LIBERO-Plus Language scores as instruction-insensitivity"}
- {id: "arXiv:2510.13626", title: "LIBERO-Plus", date: "2025-10 (CVPR 2026)", result: "OFT 69.6 zero-shot, OFT+ 79.5; models largely ignore language", assumption: "1 trial per cell", endpoint: "success % across 7 dimensions", open: "π0.5 absent; file-name instructions", contradicts: ""}
- {id: "arXiv:2511.15605", title: "SRPO", date: "2025-11 (CVPR 2026)", result: "LIBERO-Plus 82.1 (perturbed RL) from 30.7; zero-shot block 59.6", assumption: "online RL in perturbed simulators", endpoint: "LIBERO-Plus %", open: "perturbation source unspecified; 7B", contradicts: ""}
- {id: "arXiv:2611.20314", title: "NF-VLA", date: "2026-11", result: "LIBERO-Plus 72.6 zero-shot; Robot 53.8; LIBERO 98.4; 74.1 ms on 4080S", assumption: "SmolVLM backbone", endpoint: "%", open: "Language 64.8 weak; no limitations section", contradicts: ""}
- {id: "arXiv:2607.25487", title: "CoTinyVLA", date: "2026-07", result: "LIBERO-Plus suite totals 90.8/87.3/86.6/80.7; 1.37 s per step on L40S", assumption: "trained on all LIBERO-Plus suites; 35B teacher labels", endpoint: "%", open: "no held-out split; single seed; sim only", contradicts: ""}
- {id: "NeurIPS2026:152584", title: "Counterfactual Instruction Grounding for VLA Models", date: "2026", result: "LIBERO-Plus 86.3; RoboCasa 71.3", assumption: "imitation optimum is language-invariant", endpoint: "%", open: "base model and protocol unverified", contradicts: ""}
- {id: "arXiv:2603.28301", title: "LIBERO-Para", date: "2026-03", result: "π0.5 97.6→71.4; VLA-Adapter 98.2→46.3; object paraphrase costs 19.8–51.0 pp; 79.5–95.5% of failures are planning-level", assumption: "LIBERO-Goal shared initial state", endpoint: "SR %, PRIDE", open: "sim only; one axis at a time; no model <0.6B", contradicts: ""}
- {id: "arXiv:2611.32206", title: "Seeing Is Not Reaching", date: "2026-11", result: "PSG: reach 22.0→52.6%, success 16.6→40.8% on LIBERO-PRO Object Position", assumption: "pathway masking isolates the shortcut", endpoint: "reach %, success %", open: "abstract only", contradicts: "the pure visual-memorisation account of LIBERO-PRO failure"}
- {id: "arXiv:2602.17659", title: "When Vision Overrides Language (LIBERO-CF)", date: "2026-02", result: "CAG: π0.5 +9.7% language-following, +3.6% success", assumption: "second language-free policy", endpoint: "%", open: "2× compute", contradicts: ""}
- {id: "arXiv:2603.06001", title: "IGAR / ICBench", date: "2026-03", result: "train-free attention recalibration on 30 LIBERO tasks", assumption: "attention access", endpoint: "%", open: "numbers not read", contradicts: ""}
- {id: "arXiv:2609.25562", title: "IndustrialVLA-Bench", date: "2026-09", result: "Clean→Para drop π0.5 25.19 pp; Plus-language rank ≠ Para rank", assumption: "", endpoint: "pp", open: "unverified beyond snippet", contradicts: "using LIBERO-Plus Language as a paraphrase measure"}
- {id: "arXiv:2609.03715", title: "MINERVA", date: "2026-09", result: "0.54M parameters: LIBERO 95.1; LIBERO-Plus 46–56; 5–9 ms on CPU", assumption: "", endpoint: "%", open: "photometric robustness ≈0; task-ID permutation → chance", contradicts: "parameter count as the driver of LIBERO success"}
- {id: "arXiv:2605.16241", title: "VLA-AD", date: "2026-05", result: "158M student 94.5 vs π0.5 teacher 90.5 (3 suites); 13.2 Hz on 4090", assumption: "VLM labels offline", endpoint: "%", open: "no OOD; single seed; no edge latency", contradicts: ""}
- {id: "arXiv:2610.21522", title: "Multi-Teacher On-Policy Distillation for Flow VLAs", date: "2026-10", result: "velocity OPD +22.55 on LIBERO-40; +6.4–9.5 over teacher-rollout SFT", assumption: "student rollouts in sim", endpoint: "%", open: "student size unverified", contradicts: "offline BC on teacher rollouts as sufficient"}
- {id: "princeton-thesis-2026", title: "Princeton thesis on π0.5 distillation", date: "2026-04", result: "BC-T 51.8→63.9, SmolVLA 84.25→86.5 with teacher rollouts", assumption: "equal data", endpoint: "%", open: "unverified", contradicts: ""}
- {id: "arXiv:2610.14885", title: "Verify, Act, Distill", date: "2026-10", result: "LIBERO-Plus +3.9 ± 1.4 on 35 tasks", assumption: "success filter", endpoint: "pp", open: "gain vanishes without the filter", contradicts: ""}
- {id: "arXiv:2605.08168", title: "Async delay methods compared", date: "2026-05", result: "A2C2 leads by about 10 pp at d≥4 on LIBERO with SmolVLA; IT-RTC best at d=0", assumption: "fixed integer delay", endpoint: "success %, FLOPs, ms", open: "sim only", contradicts: "RTC as sufficient under large delay"}
- {id: "arXiv:2512.05964", title: "Training-Time RTC", date: "2025-12", result: "beats IT-RTC at delay ≥2 (Kinetix); parity on π0.6 real", assumption: "fixed d_max", endpoint: "solve rate", open: "variable delay", contradicts: ""}
- {id: "arXiv:2605.25537", title: "Soft RTC", date: "2026-05", result: "0.809 vs 0.815; −9.1% delta, −9.6% jerk", assumption: "", endpoint: "solve rate", open: "Kinetix only", contradicts: ""}
- {id: "arXiv:2603.19199", title: "FASTER", date: "2026-03", result: "horizon-aware schedule, about 10× time-to-first-action compression", assumption: "constant latency", endpoint: "reaction time", open: "numbers not read", contradicts: ""}
- {id: "arXiv:2611.01011", title: "Leap-VLA", date: "2026-10", result: "LIBERO 95.2 at 1 s cache refresh; 97.1 with soft-nudge", assumption: "cache age as input", endpoint: "%", open: "no hardware or LIBERO-Plus", contradicts: ""}
- {id: "arXiv:2610.41625", title: "RTPolicy", date: "2026-10", result: "32.9 Hz on RDK S600; RoboTwin 52.26; real 72.0", assumption: "BPU", endpoint: "Hz, %", open: "no paired sim-real", contradicts: ""}
- {id: "arXiv:2511.05642", title: "LiteVLA", date: "2025-11", result: "about 11.1 s per query on a Pi 4 CPU (4-bit GGUF)", assumption: "", endpoint: "s/query", open: "not real-time", contradicts: ""}
- {id: "arXiv:2611.18372", title: "VLA Life-Cycle Survey", date: "2026-11", result: "few works measure sim→real predictiveness", assumption: "", endpoint: "", open: "", contradicts: ""}
- {id: "arXiv:2608.15002", title: "NPU Offloading of a Frozen Visual Encoder", date: "2026-08", result: "INT8 NPU-vs-GPU feature agreement", assumption: "", endpoint: "", open: "sim only", contradicts: ""}
- {id: "arXiv:2609.29166", title: "HarnessPAI", date: "2026-09", result: "LIBERO-PRO 96.5%", assumption: "off-board agent", endpoint: "%", open: "out of scope", contradicts: ""}
- {id: "arXiv:2610.10270", title: "Video Prediction Policy 2", date: "2026-10", result: "LIBERO-Pro 45.0 vs π0.5 11.0", assumption: "own aggregation", endpoint: "%", open: "protocol unverified", contradicts: ""}
- {id: "arXiv:2610.34108", title: "RoboDuo", date: "2026-10", result: "π0.5 8-condition mean 32.05→39.33", assumption: "coding agent", endpoint: "%", open: "out of scope", contradicts: ""}
```

Sources:
- [LIBERO-Plus (arXiv 2510.13626)](https://arxiv.org/html/2510.13626v3) and its [GitHub leaderboard](https://github.com/sylvestf/LIBERO-plus)
- [LIBERO-PRO (arXiv 2510.03827)](https://arxiv.org/abs/2510.03827)
- [TurboVLA (arXiv 2607.27205)](https://arxiv.org/html/2607.27205v3) and the [vla-liberoplus repository](https://github.com/PrahladhRaja/vla-liberoplus)
- [RageVLA (arXiv 2611.23517)](https://arxiv.org/html/2611.23517)
- [SRPO (arXiv 2511.15605)](https://arxiv.org/html/2511.15605v2)
- [NF-VLA (arXiv 2611.20314)](https://arxiv.org/html/2611.20314)
- [CoTinyVLA (arXiv 2607.25487)](https://www.alphaxiv.org/abs/2607.25487)
- [CIG (NeurIPS 2026 poster)](https://neurips.cc/virtual/2026/poster/152584)
- [LIBERO-Para (arXiv 2603.28301)](https://arxiv.org/html/2603.28301v1)
- [Seeing Is Not Reaching (arXiv 2611.32206)](https://arxiv.org/abs/2611.32206)
- [LIBERO-CF (arXiv 2602.17659)](https://arxiv.org/abs/2602.17659)
- [IGAR / ICBench (arXiv 2603.06001)](https://arxiv.org/abs/2603.06001)
- [IndustrialVLA-Bench (arXiv 2609.25562)](https://arxiv.org/pdf/2609.25562)
- [MINERVA (arXiv 2609.03715)](https://arxiv.org/abs/2609.03715)
- [VLA-AD (arXiv 2605.16241)](https://arxiv.org/html/2605.16241v1)
- [Multi-Teacher OPD (arXiv 2610.21522)](https://arxiv.org/abs/2610.21522)
- [Princeton thesis on π0.5 distillation](https://theses-dissertations.princeton.edu/entities/publication/4602f31b-5ebb-4b1b-ba49-60bef1d5f0af)
- [Verify, Act, Distill (arXiv 2610.14885)](https://arxiv.org/pdf/2610.14885)
- [Async delay comparison (arXiv 2605.08168)](https://arxiv.org/html/2605.08168)
- [Training-time RTC (arXiv 2512.05964)](https://arxiv.org/abs/2512.05964)
- [Soft RTC (arXiv 2605.25537)](https://arxiv.org/abs/2605.25537)
- [FASTER (arXiv 2603.19199)](https://arxiv.org/abs/2603.19199)
- [Leap-VLA (arXiv 2611.01011)](https://arxiv.org/abs/2611.01011)
- [RTPolicy (arXiv 2610.41625)](https://arxiv.org/abs/2610.41625)
- [LiteVLA (arXiv 2511.05642)](https://arxiv.org/html/2511.05642v1)
- [VLA life-cycle survey (arXiv 2611.18372)](https://arxiv.org/pdf/2611.18372)
- [NPU offloading of a frozen encoder (arXiv 2608.15002)](https://arxiv.org/pdf/2608.15002)
- [HarnessPAI (arXiv 2609.29166)](https://arxiv.org/html/2609.29166v1)
- [VPP2 (arXiv 2610.10270)](https://arxiv.org/pdf/2610.10270)
- [RoboDuo (arXiv 2610.34108)](https://arxiv.org/pdf/2610.34108)
- [sota2 LIBERO-Plus zero-shot page](https://sota2.com/research/sota/success-rate-on-libero-plus-zero-shot)
