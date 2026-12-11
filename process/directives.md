# Directives (from the user)

> Every instruction the user gives, recorded before acting on it. Active ones first; a new one that replaces an old
> one says so and the old one moves to Retired. Scope: PI (the session), exec (executor briefs), audit, all.
> Converted 2026-12-07 from the engine-era list (archive/engine/directives_engine.md); wording kept as recorded there.

## Active
- D-003 · 2026-12-01 · all · "analyse beyond accuracy (tokens, logits, trajectories, timing, every clue); consider mathematical / theoretical backgrounds in every PoC."
  - PI reading: each verdict carries trajectory / timing / per-family splits, not only success rate.
- D-004 · 2026-12-01 · all · "Codex and Claude work independently, review each other and the overall process; only Claude writes code and runs experiments; every idea as Observation → Research Gap → Hypothesis → Falsification → Minimal PoC."
  - PI reading: Codex = scout/reviewer/auditor through the kit's `cx` (read-only sandbox works on the login node; the GS11 stdin-pack adapter scripts/agents/codex_ro.sh is no longer needed), never runs code.
- D-006 · 2026-12-02 · all · "Board steps must stay sequential (one Pi); never install anything on the Pi; never commit Pi access values."
- D-008 · 2026-12-06 · PI · "stop the progress for now"
  - PI reading: nothing runs (no experiments, engine, cron) until the user says resume.
- D-011 · 2026-12-12 · all · "gs11 actquant docker 에서 진행하던 pi project 를 여기서 진행할거임, GPU는 gs09 와 slurm RTX3090 (최대8개) 를 사용하고, docker 는 actquant를 사용 (/NAS/SJ 에 tar 가 있을 수 있음) , @/login2-data/leesangjun/SJ/ai-research-loop-template/ 도 반영할거고 1시간마다 진행상황 및 템플릿 업데이트 하도록, 진행할 준비를 해봐"
  - PI reading: the PI session now runs on the cluster login node (checkout /login2-data/leesangjun/SJ/POSTECH/dl_imp/project); GS11 is no longer used. GPU work goes to gs09 (dedicated, ssh) and Slurm partition RTX3090 (shared, at most 8 GPUs of ours at once), both inside the actquant image (docker on gs09, a Singularity image built from the same tar on Slurm). Apply the kit (563c2e4 -> template HEAD) now; the hourly check reports progress and applies kit updates (PROCESS.md hourly check, cron wake). "Get ready" = set up only; experiments start when the user says go (D-008 stays until then).
- D-012 · 2026-12-12 · all · "cron 으로 해도되고 claude 로 직접해도 1시간 점검해도 됨, 굳이 docker 에 다 포함해야 하나? 큰 데이터는 여기서 물려서 하면 되지 않나?"
  - PI reading: the hourly check may come from cron (scripts/wake.py) or the session itself. Images hold only the environment (actquant:261212slim, caches and credentials stripped); large data is mounted, not baked in or copied per machine: Slurm binds /data-store1/leesangjun/dl_imp_vla/ssd; gs09 binds one local copy /SSD/sj_dl_imp (the NAS cannot hold the assets' symlinks and is too slow for 950k files).

## Retired
- D-001 · 2026-12-01 · all · "suggest and test novel ideas for the Pi deployment; keep testing harder benchmarks on the board; primarily focus on board results." — retired 2026-12-12: moved to CHARTER 1 (G-1, process/goal_sources.md)
- D-002 · 2026-12-01 · all · "check recent research for novelty and proper baselines; compare against them; be constructively critical; no heuristic / easy / incremental proposals." — retired 2026-12-12: moved to CHARTER 1 (G-2, process/goal_sources.md)
- D-005 · 2026-12-01 · PI · "check progress every hour; clean GPU memory, storage and temporary files on GS11 and the Pi after jobs; no time limit; every hourly check advances a PoC." — retired 2026-12-12: superseded by D-011 (hourly check from the login node; GS11 retired)
- D-007 · 2026-12-02 · PI · "Budget cap 200 USD." (engine spend $147.28 at stop) — retired 2026-12-12: superseded by kit 099c50c (user 12-11: no total budget; per-experiment cap stays)
- D-009 · 2026-12-07 · PI · "템플릿 업데이트 하고 다른 세션에서 진행하게 정리해봐 한번" — retired 2026-12-12: done 2026-12-07 (kit migration)
- D-010 · 2026-12-11 · PI · "cluster 에서 진행하게 좀 정리해봐 github 에도 업데이트 하고" — retired 2026-12-12: done 2026-12-11; superseded by D-011 (cluster login node + gs09 + Slurm RTX3090)
- 2026-12-02 · "adopt the ai-research-loop-template (claims ledger, graveyard, hash-locked preregs, independent → blind review → synthesis → votes)" — superseded by D-009 (kit replaces the engine; ledger and preregs kept).
- 2026-12-02 · "Budget raised to $150" — superseded by D-007.
