# Directives (from the user)

> Every instruction the user gives, recorded before acting on it. Active ones first; a new one that replaces an old
> one says so and the old one moves to Retired. Scope: PI (the session), exec (executor briefs), audit, all.
> Converted 2026-12-07 from the engine-era list (archive/engine/directives_engine.md); wording kept as recorded there.

## Active
- D-003 · 2026-12-01 · all · "analyse beyond accuracy (tokens, logits, trajectories, timing, every clue); consider mathematical / theoretical backgrounds in every PoC."
  - PI reading: each verdict carries trajectory / timing / per-family splits, not only success rate.
- D-004 · 2026-12-01 · all · "Codex and Claude work independently, review each other and the overall process; only Claude writes code and runs experiments; every idea as Observation → Research Gap → Hypothesis → Falsification → Minimal PoC."
  - PI reading: Codex = scout/reviewer/auditor through the kit's `cx` (read-only sandbox works on the login node; the GS11 stdin-pack adapter scripts/agents/codex_ro.sh is no longer needed), never runs code.
- D-006 · 2026-12-02 · all · "Board steps must stay sequential (one Pi); never install anything on the Pi; never commit Pi access values." [no-install clause removed 2026-12-12 by D-017/D-019; what remains: one board job at a time (one physical Pi), never commit Pi access values (public repo)]
- D-011 · 2026-12-12 · all · "gs11 actquant docker 에서 진행하던 pi project 를 여기서 진행할거임, GPU는 gs09 와 slurm RTX3090 (최대8개) 를 사용하고, docker 는 actquant를 사용 (/NAS/SJ 에 tar 가 있을 수 있음) , @/login2-data/leesangjun/SJ/ai-research-loop-template/ 도 반영할거고 1시간마다 진행상황 및 템플릿 업데이트 하도록, 진행할 준비를 해봐"
  - PI reading: the PI session now runs on the cluster login node (checkout /login2-data/leesangjun/SJ/POSTECH/dl_imp/project); GS11 is no longer used. GPU work goes to gs09 (dedicated, ssh) and Slurm partition RTX3090 (shared, at most 8 GPUs of ours at once), both inside the actquant image (docker on gs09, a Singularity image built from the same tar on Slurm). Apply the kit (563c2e4 -> template HEAD) now; the hourly check reports progress and applies kit updates (PROCESS.md hourly check, cron wake). "Get ready" = set up only; experiments start when the user says go (D-008 stays until then; lifted by D-013).
- D-012 · 2026-12-12 · all · "cron 으로 해도되고 claude 로 직접해도 1시간 점검해도 됨, 굳이 docker 에 다 포함해야 하나? 큰 데이터는 여기서 물려서 하면 되지 않나?"
  - PI reading: the hourly check may come from cron (scripts/wake.py) or the session itself. Images hold only the environment (actquant:261212slim, caches and credentials stripped); large data is mounted, not baked in or copied per machine: Slurm binds /data-store1/leesangjun/dl_imp_vla/ssd; gs09 binds one local copy /SSD/sj_dl_imp (the NAS cannot hold the assets' symlinks and is too slow for 950k files).

- D-013 · 2026-12-12 · all · "진행해도 됨 slurm GPU는 4개로 제한하고 진행"
  - PI reading: resume (replaces D-008): E-0029 on the board from gs09 and the next G-4 scout batch go now, and GPU work restarts under the kit's idle-lane rules. Slurm RTX3090: at most 4 GPUs of this project at once (narrows D-011's 8); gs09 unchanged.

- D-014 · 2026-12-12 · all · "slurm gpu 에 3090 및 A5000 도 사용해도 됨"
  - PI reading: Slurm jobs may use partitions RTX3090 and RTXA5000 (24 GB cards both); the D-013 total of 4 GPUs of this project at once still holds across the two.

- D-015 · 2026-12-12 · all · "GS09 GPU 를 우선적으로 사용하고 slurm gpu 도 최대한 사용"
  - PI reading: gs09 GPUs are filled first; the Slurm share (RTX3090 + RTXA5000, <= 4 GPUs, D-013/D-014) is kept filled in parallel with gated work (PROCESS.md: dedicated first, shared queue kept at its limit; never filler runs).
- D-016 · 2026-12-12 · all · "일단 시드를 최대한 고정하고 실험을 반복하는게 맞긴한데 비용이 얼마나 되지? 실험을 빠르게 해야 진행이 빠르잖아" (fix seeds as far as possible and repeat runs; speed of iteration matters; PI answered with costs, Pi-server seed change awaits an explicit go under D-006)
- D-017 · 2026-12-12 · all · "보드 실행 자체를 빠르게 하는 걸 계속 시도하셈, 당연히 PI도 건드려도 되고, 시뮬레이션 위주로 해봐 일단"
  - PI reading: keep working on board throughput; the Pi may now be modified (server code, seed passing, settings; back up originals, log every change); D-006 is narrowed to: one board job at a time, never commit Pi access values. Answers Q-005: simulation-primary for now (decisive small-effect comparisons in sim, board for confirmation / deployment quantities). Answers the Pi-server seed question of D-016: go.

- D-018 · 2026-12-12 · all · "중간중간 필요하면 PI 에서 돌려봐도 됨 실행을 빠르게 할 수 있다면"
  - PI reading: the board (Pi 5 + Hailo-8L) may be used ad hoc between registered runs for short checks (profiling, timing probes, server tweaks, smoke episodes) whenever that speeds up iteration; still one board job at a time (never overlap a registered board run), originals backed up, each use logged in the experiment's report.

- D-019 · 2026-12-12 · all · "그런 규칙이 왜있지, 실험마다 Pi 와 서버에서 불필요한 파일들을 지워야 하는데, 그런 규칙 지워도 됨"
- D-020 · 2026-12-13 · all · "여기 프로세스 제한 한 2개로 걸게" (read: on this login node at most 2 concurrent model calls (Codex / Claude) of this project; others wait in the slot gate; scripts/kit.sh exports RLOOP_MAX_CALLS_PROJECT=2)
  - PI reading: the "never install anything on the Pi" clause of D-006 is removed; Pi changes need no separate ask (still back up originals, log changes). New duty: every experiment that touches the Pi or a server (gs09, Slurm nodes) deletes its unneeded files there when it ends (temp files, copied checkpoints, logs already pulled back, old backups once no longer needed); the experiment report lists what was removed.

## Retired
- D-008 · 2026-12-06 · PI · "stop the progress for now" — retired 2026-12-12: superseded by D-013 (resume)
- D-001 · 2026-12-01 · all · "suggest and test novel ideas for the Pi deployment; keep testing harder benchmarks on the board; primarily focus on board results." — retired 2026-12-12: moved to CHARTER 1 (G-1, process/goal_sources.md)
- D-002 · 2026-12-01 · all · "check recent research for novelty and proper baselines; compare against them; be constructively critical; no heuristic / easy / incremental proposals." — retired 2026-12-12: moved to CHARTER 1 (G-2, process/goal_sources.md)
- D-005 · 2026-12-01 · PI · "check progress every hour; clean GPU memory, storage and temporary files on GS11 and the Pi after jobs; no time limit; every hourly check advances a PoC." — retired 2026-12-12: superseded by D-011 (hourly check from the login node; GS11 retired)
- D-007 · 2026-12-02 · PI · "Budget cap 200 USD." (engine spend $147.28 at stop) — retired 2026-12-12: superseded by kit 099c50c (user 12-11: no total budget; per-experiment cap stays)
- D-009 · 2026-12-07 · PI · "템플릿 업데이트 하고 다른 세션에서 진행하게 정리해봐 한번" — retired 2026-12-12: done 2026-12-07 (kit migration)
- D-010 · 2026-12-11 · PI · "cluster 에서 진행하게 좀 정리해봐 github 에도 업데이트 하고" — retired 2026-12-12: done 2026-12-11; superseded by D-011 (cluster login node + gs09 + Slurm RTX3090)
- 2026-12-02 · "adopt the ai-research-loop-template (claims ledger, graveyard, hash-locked preregs, independent → blind review → synthesis → votes)" — superseded by D-009 (kit replaces the engine; ledger and preregs kept).
- 2026-12-02 · "Budget raised to $150" — superseded by D-007.
