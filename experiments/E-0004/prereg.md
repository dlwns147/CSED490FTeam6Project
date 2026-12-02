# Preregistration — E-0004: P-MIX: BCall mixture + 25% factorial expert stream (plan + closed loop)

> Retro-registered 2026-12-02 when the project adopted the ai-research-loop-template. The text below is the verbatim
> pre-registration from docs/QUEUE.md (its timestamp is the original registration time; QUEUE.md is in git history).
> Runs: g356, g357.

[2026-12-02 01:33 UTC] **P-MIX (pre-registered now; Codex round-23 rule):**
- **Arms (g356):** from BCall, its **original** training mixture (50% LIBERO demos + 50% DAgger: dagger_obj1/2 + dagger_bcall_Ob, teacher labels, tk_filter as BCall), with **half of the DAgger half routed to the reset-pinned g354 expert stream** (--group_w GLOB:0.5; early_w 8,0.5 inside that stream only): **ρ = 1** (consistent cells, 100 / 100 / 0 / 0) vs. **UNP ρ = 0** (50 / 50 / 50 / 50). Same init, frozen encoder / text / normalisation, AdamW 3e-4 cosine, seed 0, **8,000 updates**, final checkpoint. Frozen BCall = reference.
- **Gate 1, float P-REACH** (locked g345 panel, g353 control, same hits / exclusions / 4 noise draws / 20k bootstrap): in each layout UNP H ≥ 0.75 (lower bound > 0.50), C_plan ≥ 0.60, and C_plan(UNP) − C_plan(ρ1) ≥ 0.15 with lower bound > 0; crossed-cell hits 0B / 1A and first-8 commanded displacement + angular preference reported.
- **Gate 2, closed-loop sim P-XINST** (fresh **pinned** resets init 50-54, seed 9300, 10 tasks × 4 cells × 5 = 200 episodes per arm, BCall also on all 4 cells): round-20 rule — **advance** only if C_UNP − C_ρ1 ≥ 15 points with lower bound > 0, C_UNP ≥ 60%, H_UNP ≥ 75% in each layout with lower bounds > 50%, and nominal-A placement UNP − frozen BCall lower bound > −5 points. Switching up but placement down → execution cost, no promotion; widespread missed lifts → inconclusive.
- **Board:** only after both gates pass: matched-frame HEF replay of the plan probe on the Pi (both views, deployment text table, common noise, NFE4; same per-layout gate), then the 270-episode board test (2 heads × 10 tasks × 3 fresh resets × 4 cells + 30 frozen-BCall nominal references).
- **Fallback if selection passes and retention fails:** matched ρ = 0 / ρ = 1 direction-only selection loss (1 − cos of net first-8 xy reach on expert pre-close chunks) + same-noise full-chunk anchor to frozen BCall on its successful nominal trajectories.
