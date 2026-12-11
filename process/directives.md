# Directives (from the user)

> Every instruction the user gives, recorded before acting on it. Active ones first; a new one that replaces an old
> one says so and the old one moves to Retired. Scope: PI (the session), exec (executor briefs), audit, all.
> Converted 2026-12-07 from the engine-era list (archive/engine/directives_engine.md); wording kept as recorded there.

## Active
- D-001 · 2026-12-01 · all · "suggest and test novel ideas for the Pi deployment; keep testing harder benchmarks on the board; primarily focus on board results."
  - PI reading: board-measured results lead every report; sim is a screen only.
- D-002 · 2026-12-01 · all · "check recent research for novelty and proper baselines; compare against them; be constructively critical; no heuristic / easy / incremental proposals."
  - PI reading: every idea framed vs prior art (π0.5, TurboVLA, LIBERO-Plus/PRO baselines) through the value gate.
- D-003 · 2026-12-01 · all · "analyse beyond accuracy (tokens, logits, trajectories, timing, every clue); consider mathematical / theoretical backgrounds in every PoC."
  - PI reading: each verdict carries trajectory / timing / per-family splits, not only success rate.
- D-004 · 2026-12-01 · all · "Codex and Claude work independently, review each other and the overall process; only Claude writes code and runs experiments; every idea as Observation → Research Gap → Hypothesis → Falsification → Minimal PoC."
  - PI reading: Codex = scout/reviewer/auditor via the stdin-pack adapter (scripts/agents/codex_ro.sh), never runs code.
- D-005 · 2026-12-01 · PI · "check progress every hour; clean GPU memory, storage and temporary files on GS11 and the Pi after jobs; no time limit; every hourly check advances a PoC."
  - PI reading: applies while work is running; currently stopped (D-008).
- D-006 · 2026-12-02 · all · "Board steps must stay sequential (one Pi); never install anything on the Pi; never commit Pi access values."
- D-007 · 2026-12-02 · PI · "Budget cap 200 USD." (engine spend $147.28 at stop)
- D-008 · 2026-12-06 · PI · "stop the progress for now"
  - PI reading: nothing runs (no experiments, engine, cron) until the user says resume.
- D-009 · 2026-12-07 · PI · "템플릿 업데이트 하고 다른 세션에서 진행하게 정리해봐 한번"
  - PI reading: migrate to kit 563c2e4 and leave records a fresh session resumes from; do not restart work.
- D-010 · 2026-12-11 · PI · "cluster 에서 진행하게 좀 정리해봐 github 에도 업데이트 하고"
  - PI reading: Slurm GPU cluster; kit comes from the private template clone (not committed); push to GitHub; work stays stopped (D-008).


## Retired
- 2026-12-02 · "adopt the ai-research-loop-template (claims ledger, graveyard, hash-locked preregs, independent → blind review → synthesis → votes)" — superseded by D-009 (kit replaces the engine; ledger and preregs kept).
- 2026-12-02 · "Budget raised to $150" — superseded by D-007.
