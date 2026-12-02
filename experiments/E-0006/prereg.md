# Preregistration — E-0006: Q-Pi40: BC-adapted TurboVLA on the Pi CPU vs board BCall on the Q-Pi39 cells

> Retro-registered 2026-12-02 when the project adopted the ai-research-loop-template. The text below is the verbatim
> pre-registration from docs/QUEUE.md (its timestamp is the original registration time; QUEUE.md is in git history).
> Runs: g359 (board), g360 (pi0.5 sim reference).

[2026-12-02 02:33 UTC] **Q-Pi40 (pre-registered now; Codex round-24 card): proper baseline on the hard fresh panel — BC-adapted TurboVLA (216M, decision graph on the Pi 5 CPU, onnxruntime) vs. our board BCall on the exact 210 Q-Pi39 cells.**
- **Arms:** BCall board outcomes = g339 (unchanged, already complete). TurboVLA = the g304 deployment path (turbo_bcall.pth + turbovla_decision_text.onnx, MD5 79c72e1f9f7f d94c4934b5b7 ), E12 synchronous, measured delay (--dauto), same task / reset / episode keys (init 0, seed 5000), g359 on the Pi (≈ 160 s per episode → ≈ 10-12 h). Teacher reference (separate, not the comparison): π0.5 remote at native E5, zero delay, sim, same keys (g360, after g358).
- **Primary:** equal-family success difference **board BCall − deployment-timed TurboVLA**, paired by cell, family-stratified bootstrap (20k, seed 20261201; cells resampled within family; sensitivity: clustered by base task where the LIBERO-Plus table identifies it). **BCall competitive** if the lower bound > −5 points; **superior** if the lower bound > 0; **material deployment deficit** if the upper bound < −5; otherwise inconclusive. Reported: discordances, seven family scores, failures before / after lift, per-episode elapsed time, measured Pi latency and delay; the Q-Pi39 floor verdict stays as is.
