## Goal P refresh, 2026-12-19 (G-9): Pi-class policies, merged from two blind readers (scouts/frontier-261218/pi_class.md, reader2/codex.md)

Full tables are in the two files. This section holds what changes a choice; the 2026-12-13 rows below stay as they are. Numbers are as the readers read them; the PI has not opened the papers.

| Rank | Method or account (paper id, date) | Result on the goal's metric, or evidence (setting, numbers) | Cost | Code | What limits it (failure, assumption, open point, with the passage) |
|---|---|---|---|---|---|
| 1 real robot on a board of our class | ACT on RDK X5 (arXiv:2411.11406, 2024-11); reader 1 only | Measured on the board, 25 tests per condition: 76 / 64 / 52% on three tasks, 84 / 72 / 56% with the PC | 10-TOPS NPU, int16, 103 ms per prediction | not seen | Single task, no language, no perturbation (Table IV) |
| 1 Pi 5 CPU with language | IMPACT / vla.simd (arXiv:2609.24274, 2026-09); both readers | Timing on the Pi 5; success on other machines (LIBERO 76.4% on a GPU; SO-101 85 / 95 / 50% pooled over servers) | 1.21 s per 50-action query FP32; TurboVLA 1.28 s per query FP32 on the same Pi (ours measured: 1.19 s) | project page | No success rate attributed to the Pi; no perturbation test |
| 1 small policy under visual change (D1) | STAR (arXiv:2612.23995, 2026-12); reader 2 only, new | Sim, LIBERO-Plus six-family aggregate: 66.9% at 4.96M, 66.0% at 0.59M, against 48.2 / 36.5% for a distilled MINERVA; camera 48.6% at 0.59M and 40.3% at 4.96M | 4.3 ms on an RTX A6000; no Pi timing | project page | Task IDs instead of language; its own ablation credits a stratified distillation regularizer (+3.5 pp over feature MSE) |
| 1 sustained motion (D2) | frame-difference pi0.5 (arXiv:2612.25945, 2026-12); reader 2 only, new | Sim belt with inference delay charged: pick 97.5, place 94.3% at trained speeds, 89.3 / 67.2% at held-out ones; on the real belt at the top speed plain pi0.5 was better (17/18 vs 15/18, 8/18 vs 5/18; small counts) | pi0.5-size, 69.9 ms | unverified | No edge device |
| 2 moving targets, TurboVLA as a baseline (D2) | TSV (arXiv:2612.24688, 2026-12); reader 2 only, new | LIBERO-Dynamic sim, 1,800 conditions: pi0.5 56.9, TSV 52.3, TurboVLA 34.7% | 470M without planner; RTX 5090 | unverified | Fixed stage plans in sim; GPU only |

- Strongest rival account. For small policies under visual change, STAR's ablation credits how the student is regularized during distillation and not its size: the camera family is worse at 4.96M than at 0.59M. For moving targets, the age of the observation and the supply of actions are separate causes (VLALagBench, arXiv:2611.03103: +100 ms cost pi0.5 31 points at set-down and 12.5 at grasping).
- What no method here does yet. Both readers: no policy that runs on a Pi 5, RK3588 or RDK X5 has a success rate under LIBERO-Plus or another perturbation benchmark, and none is compared with pi0.5 and TurboVLA on a target that keeps moving through the success check, at timing measured on the device.

### Use in this project
- D1: STAR is a required comparison for any claim of a small camera-robust policy, and its regularizer a baseline beside arXiv:2608.06965 and 2611.24455. Its aggregate is not our 210-cell panel: no ranking against our 84.8% follows.
- D2: TurboVLA already trails pi0.5 on LIBERO-Dynamic on a GPU, so a win over TurboVLA alone would not show an advantage over the best method.

### Disagreements of the 2026-12-19 readers
- Success on an RDK X5: reader 1 cites Table IV of arXiv:2411.11406; reader 2 found none, and names only the vendor demo. Reader 2 does not cite that paper, so the row stays; its table is to be opened before it is cited outside.
- Other cells agree where both cover a method (IMPACT timing and trials, ACT on RK3588S 26-28 ms, 3/3 at one fixed position).

## Goal P: Pi-class deployment (edge CPU / NPU / Jetson-Nano-class compute, small robot policies) — G-9, merged 2026-12-13 from two blind readers (scouts/frontier-261213b)
