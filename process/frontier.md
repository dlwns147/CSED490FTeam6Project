# Frontier: what works best now, for each goal in CHARTER.md (the PI keeps it; literature readers fill it)

Refreshed: 2026-12-12 (merged from two blind readers: scouts/frontier-261212/codex.md and claude.md; searched through 2026-12-12)
Refresh when older than about two weeks, when the user asks for the latest work, or when a scout / gate / user names a
method that beats a row here. Gaps and areas are chosen from this file, never the other way round.

Protocol warnings for every table (both readers):
- P1 LIBERO-Plus: ~85% of instructions carry file-name codes; small text encoders suffer (TurboVLA-FT 68.9 official text vs ~82.1 clean; community repo PrahladhRaja/vla-liberoplus, not peer-reviewed).
- P2 LIBERO-Plus zero-shot vs perturbed-trained rows are not comparable; P3 LIBERO-PRO Task cells depend on the instruction source (π0.5 0.01 filename vs 0.26 BDDL; arXiv:2611.23517 App. C).
- P4 Our 210-cell Spatial subset, full Plus pooled success, seven-family means and PRO 20-cell totals have different denominators.

## Goal A: board-confirmed success on harder benchmarks (LIBERO-Plus / LIBERO-PRO) at matched on-board cost (latency / decision, energy)
| Rank | Method or account (paper id, date) | Result on the goal's metric, or evidence (setting, numbers) | Cost | Code | What limits it (failure, assumption, open point, with the passage) |
|---|---|---|---|---|---|
| 1 on target board | Our BCall student (CHARTER 3, 2026-12) | Board 84.8 on 210 Plus Spatial cells vs π0.5 89.5 sim same cells, TurboVLA 57.1 | 9.5M int8 Hailo encoder + 12M Pi CPU flow head, 32-47 ms | project | No energy per decision or paired interval in the charter; 210 cells ≠ full Plus (P4); Robot-init and long-horizon weakest (observations) |
| 2 small PRO (sim) | RageVLA s1/n1 (arXiv:2611.23517, 2026-11) | PRO total 0.72 (0.21B) / 0.73 (0.27B) vs π0.5 0.53; Pos+Task 0.55 vs ≤0.11 | 0.21-0.27B, DINOv3 + TinyCLIP + flow DiT; latency unreported | partial | Augmentations match PRO's perturbation families (Env files made with PRO code, §V-A); single seed; sim only; shuffled poses 0.965→0.215 |
| 3 edge PRO (Jetson) | Ash-Libero (Multiverse release, 2026-12-04) | Full PRO 58.1 vs π0.5 rerun 53.7 (+4.4 [3.4, 5.4]) | 1.46B, 221 ms on Jetson Orin Nano Super | weights | Compression + healing alone 53.9; task-variation fine-tuning gave most of the gain |
| 4 small Plus perturbed-trained | TurboVLA-FT on LIBERO-Plus (community, 2026) | 68.9 official text, ~82.1 clean (P1); released TurboVLA 45.5 | 216M; 1.28 s / fresh query on a Pi 5 CPU (arXiv:2609.24274 Table III); 31.2 ms on RTX 4090 | yes | Train/test perturbations overlap; not peer-reviewed |
| 5 closest by size (clean LIBERO) | MicroVLA seqGRU 12.37M (HF Ngseo, 2026); MINERVA 0.54M (arXiv:2609.03715) | 90.45 clean LIBERO (MicroVLA); MINERVA 95.1 clean but Plus 46-56 | 12M / 0.5M, CPU ms | yes / ? | MINERVA: task-ID permutation → chance (clean LIBERO = task selection); MicroVLA: shifted scenes untested |
| 6 Plus leaders, large (out of cost) | Motubrain 2.0 (95.1 pooled), InteractVLA + RSI (99.4 with planner), CoTinyVLA 0.9B, SRPO 7B (82.1), OpenVLA-OFT+ (79.6), NF-VLA 72.6 zero-shot | see readers | ≥0.3B, desktop GPU, some off-board planners | mixed | Robot-init axis ≤ ~62 for small and perturbed-trained models (OFT+ 30.3, SRPO 62.0), but Motubrain 2.0 94.2 and InteractVLA + RSI 98.9 (corrected 12-12) |
| 7 PRO leaders, agentic (out of scope) | K9D-v2 93.8 (RGB-D + skills, arXiv:2612.08663), HexaShell 96.7 (subset), HarnessPAI 96.5 | | off-board agents / depth | | violate "fully on the Pi" |

- Strongest rival account of #1/#2: gains come from matching training data/augmentation (or teacher-rollout coverage) to the benchmark's perturbation families, not from architecture (OFT 69.6→79.5, TurboVLA 45.5→68.9, SRPO 30.7→82.1 all from perturbed training; Princeton thesis: teacher rollouts 51.8→63.9 at equal data).
- What no method does yet: any LIBERO-Plus / PRO success measured on a CPU / NPU / Jetson board with energy; Robot-initial-state robustness above ~62 at <=0.3B (corrected 2026-12-12: Motubrain 2.0 Table 17 reports Robot 94.2 and InteractVLA + RSI 98.9 with a planner; no-homing not independently verified; source scouts/261212-0600-G4b2/attack_codex.md); a ≤0.3B policy with full Plus total on clean instructions and a held-out perturbation split.

## Goal A2: transfer π0.5 into a small policy (success at fixed student cost)
| Rank | Method or account (paper id, date) | Result on the goal's metric, or evidence (setting, numbers) | Cost | Code | What limits it (failure, assumption, open point, with the passage) |
|---|---|---|---|---|---|
| 1 | On-policy distillation with teacher velocity: FastOPD (arXiv:2610.02832) and multi-teacher velocity OPD (arXiv:2610.21522) | FastOPD 2-step student 81.8 vs SmolVLA 71.4 (clean 4-suite); MT-OPD +6.4-9.5 over teacher-rollout SFT on LIBERO-40 | 451M student; teacher queried along student flow path | partial | Long 59.6 vs teacher 94.8; "on-policy" = denoising state, not robot-state errors; no robustness benchmark |
| 2 | VLA-AD (arXiv:2605.16241) | 158M student 94.5 vs its π0.5 rerun 90.5 (3 suites) | offline VLM labels | ? | No Long, no PRO; weak teacher rerun |
| 3 | Teacher-rollout BC (Princeton thesis 2026-04; our BCall) | BC-T 51.8→63.9 with π0.5 rollouts at equal data; perturbed starts help under shift | teacher rollouts | — | abstract only (unverified); 10× data inconsistent |

- Strongest rival account: on-policy correction on the student's own robot states (DAgger-like) explains the gains, not velocity matching.
- What no method does yet: whether a distilled ≤20M student inherits the teacher's per-family Plus / PRO robustness profile; distillation targeting an int8 NPU encoder.

## Goal B: instruction grounding and paraphrase robustness without an off-board LM (understanding; ranked by evidence)
| Rank | Method or account (paper id, date) | Result on the goal's metric, or evidence (setting, numbers) | Cost | Code | What limits it (failure, assumption, open point, with the passage) |
|---|---|---|---|---|---|
| 1 | LIBERO-Para (arXiv:2603.28301, EMNLP 2026) | π0.5 97.6→71.4, VLA-Adapter 98.2→46.3; object synonyms cost 19.8-51.0 pp; 79.5-95.5% of failures diverge early (wrong task) | benchmark | data on HF | smallest model 0.6B; one axis at a time; sim only |
| 2 | Instruction = task-ID selector (MINERVA; TurboVLA Table 3 task-ID 96.6 vs language 97.6; LIBERO-Plus "models ignore language") | | cheap permutation / blank tests | — | Confounded by file-name codes (P1) |
| 3 | Crossed positions: RageVLA pose shuffle (96.5→3.0 swapped Object); Anchor-Align position swap 22.6 vs 2.3 (arXiv:2607.13429); "Seeing Is Not Reaching" PSG 16.6→40.8 (arXiv:2611.32206) | | training / masking interventions | partial | Most position-swap episodes still fail; noun-to-object binding source not isolated |
| 4 | Counterfactual guidance / losses: VA-CAG (arXiv:2602.17659) grounding 30.8→46.3, success 13.2→21.7; CIG (NeurIPS 2026) Plus 86.3 | | second branch (2× compute) / contrastive loss | yes | large VLAs only; CIG protocol unverified |
| 5 | Word-order sensitivity in a 12M student: MicroVLA GRU read-out (action cosine 0.14 vs ≈1.00 mean-pool) | | 93K GRU | yes | no closed-loop counterfactual target attainment |

- Strongest rival account of #1: lexical coverage of a small / frozen text encoder (object-word OOV), not a policy that ignores language; deciding observation: fixed-scene object-synonym swaps with controlled embedding distance.
- What no method does yet: paraphrase or counterfactual grounding measured on a ≤0.3B on-device policy or on hardware; fixing object-synonym failures without an LM / VLM at inference; counterfactual target attainment (scene and start fixed) for a small policy.

## Goal C: board-vs-sim gap, repeatability and moving-task success under real execution delay
| Rank | Method or account (paper id, date) | Result on the goal's metric, or evidence (setting, numbers) | Cost | Code | What limits it (failure, assumption, open point, with the passage) |
|---|---|---|---|---|---|
| 1 on target board | Our BCall heads (CHARTER 3) | board − sim within ±6 points (Q-Pi19/20/39); 28/210 cells disagree at Δ −1.0 | Pi + Hailo | project | not an interval; per-cell disagreement unexplained (observations) |
| 2 delay methods (sim) | A2C2 vs VLASH vs RTC (arXiv:2605.08168); LIBERO-Dynamic (arXiv:2610.24579): async 48.4 / sync 43.1 / RTC 37.8, VLASH 55.4 | A2C2 leads ~10 pp at d≥4 (SmolVLA) | +1.75× FLOPs residual net | yes / ? | fixed integer delay; sim only; horizon effects model-specific |
| 3 delay prediction | VLALagBench (arXiv:2611.03103): +100 ms → 71.5→40.5 on a moving task; model RMS 4.2 pts | | | ? | sign reversal at fastest targets (sync wins) |
| 4 edge timing only | vla.simd Pi 5 (arXiv:2609.24274), VLA-HWBench (arXiv:2610.34717), RTPolicy BPU 32.9 Hz (arXiv:2610.41625), OpenHorizon async-on-edge (async 4/30 vs sync 14/30 at 0.64-chunk delay) | | | | latency without paired task success on the device |

- Strongest rival account: a small aggregate board-sim gap can coexist with consequential feedback delay and per-cell flips; lockstep simulators hide target motion during inference; stale observations and idle time act differently.
- What no method does yet: a paired sim-vs-hardware success gap for the same policy under its real, variable delay; delay methods that handle variable (jittered) delay rather than a fixed integer.

## Disagreements between readers
- Plus leader: benchmark table 79.6 (OFT+) vs Motubrain 95.1 pooled vs InteractVLA 99.4 with planner (Codex); Claude lists CoTinyVLA / SRPO / CIG instead. Checked: both hold; populations and inputs differ (P2) — none is a cost-matched peer.
- PRO leader: RageVLA 0.72-0.73 (both readers) vs K9D-v2 93.8 with depth + skills (Codex only) vs HexaShell 96.7 subset; K9D-v2 is out of scope (extra input, off-policy skills).
- TurboVLA clean success 97.7 (paper, Codex) vs 97.6 (Claude, Table 1 / repo); its 31.2 ms is RTX 4090, Pi 5 CPU is 1.28 s / query (Codex, arXiv:2609.24274).
- Distillation #1: FastOPD (Codex) vs multi-teacher velocity OPD (Claude, abstract only); merged as one on-policy row.
