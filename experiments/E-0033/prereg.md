# E-0033 — Which hard tasks make on-board speed count? (dynamic-task screen; project track, G-7)

- Track: project (G-5/G-6/G-7). A task-design screen in simulation; it picks the task family for the board head-to-head (E-0034) against pi0.5 and TurboVLA at their deployment timing.
- Runs on: sim (gs09 GPUs 4-7 and CPU; Slurm when free). No board in this experiment.
- Why: the on-board policy decides in ~40 ms on the Pi (E-0031: Pi NPU + head ~42-48 ms median); TurboVLA needs ~1.2 s per decision on a Pi 5 CPU; pi0.5 cannot run on the Pi. Earlier moving-belt results (docs/CLAIMS.md item 2) found speed mattered much less than expected on the standard belt (TurboVLA at 1.2 s: no significant difference at 5-10 cm/s), but the release belt favoured ours by +16 to +20 pp. So the gain from speed depends on task design: we need tasks where reaction time causally decides success.
- Question: on which dynamic task families does success fall steeply with decision latency, while our head at board latency still succeeds often enough to be useful?
- Families (each built on existing LIBERO / belt code, reuse first; rt_gate/rt_eval_v10.py and the belt runners hold the belt env):
  F1 fast belt: target object on the moving belt at 15 / 25 cm/s (beyond the 5-10 cm/s tested).
  F2 mid-task displacement: at a random time after the first approach starts, the target object is displaced 5-10 cm (sim teleport or push), once per episode.
  F3 release / handover belt: place onto a moving receptacle (extends the release-belt result) at 10 / 20 cm/s.
  F4 instruction switch: the instruction changes to another object once during the approach (E-0020 name-switch code).
- Latency arms (async execution as on the board; delay applied in sim): L0 board-like (the E-0031 fast-chain delay distribution, ~1 step of 50 ms), L1 0.35 s, L2 1.2 s (TurboVLA on a Pi CPU), plus stop-and-think at 1.2 s for L2 (TurboVLA's deployment mode). Policy: the deployed 12M head for each suite's scenes (BCall family). pi0.5 runs in sim at L0 and at its measured deployment latency on a GPU server (executor measures one number: pi0.5 per-decision latency on an RTX 3090 incl. preprocessing), as the reference.
- Units: 50 episodes per family x setting x arm, fixed seeds (E-0031 seed keying), paired by seed across arms.
- Selection rule (per family x setting; task-cluster or seed-cluster bootstrap 20k, seed 20261201, two-sided 95%):
  - SPEED-SENSITIVE if success(L0) - success(L2) >= 20 pp with lower bound > 0, and success(L0) >= 40%.
  - The E-0034 task = the speed-sensitive family x setting with the largest L0 - L2 gap whose pi0.5-at-deployment-latency reference is not above our L0 by more than 10 pp (a task we can plausibly win on the board). None qualifies -> report, no E-0034 on this list.
- Mechanism (read, not only scores): per failure, the phase (approach / grasp / transport / place) and, for F1-F3, the target's displacement between observation and action onset; trajectories of 5 paired seeds per family where L0 succeeds and L2 fails.
- Budget: <= 12 GPU-h equivalent (sim is CPU-bound; report wall x GPUs and CPU-h); if F1-F4 x all settings would exceed it, run F1-F4 at one setting each first (15 / random time / 10 / one switch) and the second settings only for families that pass.
