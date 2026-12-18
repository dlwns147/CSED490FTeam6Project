# Directives (from the user)

> How to work (process, reporting, resources, call rules), verbatim. Research content goes to CHARTER.md section 1
> (verbatim words in process/goal_sources.md). A later entry replaces only the clauses it changes. Scope: PI, exec,
> audit, scout, gate, all. Consolidated 2026-12-13 (kit 463b2d9); the previous file: git history.

## Active
- D-029 · 2026-12-18 · all · merged D-020, D-021 — At most 2 concurrent model calls of this project on the login node (kit.sh RLOOP_MAX_CALLS_PROJECT=2). Leave the slides alone in this session and keep the experiments going (replaces the PI's wrap-up-only plan of 2026-12-18).
- D-028 · 2026-12-18 · all · merged D-016, D-017, D-018, D-022 — Fix seeds as much as possible and repeat experiments, but keep experiments fast (the user asked what repeats cost). Keep trying to speed up board execution; touching the Pi is allowed; simulation first. Develop and compare in simulation with board-measured delays. Use the board once at the end to confirm the final comparison, plus short timing measurements a simulation needs. Running on the Pi mid-way is allowed if it makes execution faster.
- D-027 · 2026-12-18 · all · merged D-011, D-013, D-014, D-015, D-023, D-025, D-026 — Project runs on gsai-login-2 / Slurm with docker actquant (a tar may be in /NAS/SJ). Reflect /login2-data/leesangjun/SJ/ai-research-loop-template/. Report progress and update the template every hour. GPUs: prefer GS09 while available, use Slurm as much as possible, limited to 4 Slurm GPUs (RTX3090, A5000 also allowed). The gs09 line (gs09 @/NAS/SJ/POSTECH/dl_imp/project) is merged into the gsai-login-2 checkout; the gs09 session is closed. The CPU partition cpu-max10 may be used for file copies, no GPU. gsai-login-2 commits may be pushed to the public GitHub repository (Pi user name / port already public); the Pi address and key are never committed. The D-013/D-014/D-015/D-020 limits apply on Slurm.
- D-026a · see Retired.

## Retired
- D-003 · 2026-12-01 · all · "analyse beyond accuracy (tokens, logits, trajectories, timing, every clue); consider mathematical / theoretical backgrounds in every PoC." — merged into D-030
- D-004 · 2026-12-01 · all · "Codex and Claude work independently, review each other and the overall process; only Claude writes code and runs experiments; every idea as Observation → Research Gap → Hypothesis → Falsification → Minimal PoC." — merged into D-030
- D-006 · 2026-12-02 · all · "Board steps must stay sequential (one Pi); never install anything on the Pi; never commit Pi access values." (no-install clause removed by D-019) — merged into D-030
- D-011 · 2026-12-12 · all · "gs11 actquant docker 에서 진행하던 pi project 를 여기서 진행할거임, GPU는 gs09 와 slurm RTX3090 (최대8개) 를 사용하고, docker 는 actquant를 사용 (/NAS/SJ 에 tar 가 있을 수 있음) , @/login2-data/leesangjun/SJ/ai-research-loop-template/ 도 반영할거고 1시간마다 진행상황 및 템플릿 업데이트 하도록, 진행할 준비를 해봐" (Slurm count narrowed by D-013/D-014) — merged into D-027
- D-013 · 2026-12-12 · all · "진행해도 됨 slurm GPU는 4개로 제한하고 진행" — merged into D-027
- D-014 · 2026-12-12 · all · "slurm gpu 에 3090 및 A5000 도 사용해도 됨" — merged into D-027
- D-015 · 2026-12-12 · all · "GS09 GPU 를 우선적으로 사용하고 slurm gpu 도 최대한 사용" — merged into D-027
- D-016 · 2026-12-12 · all · "일단 시드를 최대한 고정하고 실험을 반복하는게 맞긴한데 비용이 얼마나 되지? 실험을 빠르게 해야 진행이 빠르잖아" — merged into D-028
- D-017 · 2026-12-12 · all · "보드 실행 자체를 빠르게 하는 걸 계속 시도하셈, 당연히 PI도 건드려도 되고, 시뮬레이션 위주로 해봐 일단" — merged into D-028
- D-018 · 2026-12-12 · all · "중간중간 필요하면 PI 에서 돌려봐도 됨 실행을 빠르게 할 수 있다면" — merged into D-028
- D-019 · 2026-12-12 · all · "그런 규칙이 왜있지, 실험마다 Pi 와 서버에서 불필요한 파일들을 지워야 하는데, 그런 규칙 지워도 됨" (removes D-006's no-install clause; each experiment deletes its unneeded files on the Pi and servers) — merged into D-030
- D-020 · 2026-12-13 · all · "여기 프로세스 제한 한 2개로 걸게" (read: at most 2 concurrent model calls of this project on the login node; kit.sh RLOOP_MAX_CALLS_PROJECT=2) — merged into D-029
- D-021 · 2026-12-18 · all · "아니 여기서 슬라이드 신경쓰지말고 진행이나 해" (read: leave the slides alone in this session and keep the experiments going; replaces the PI's wrap-up-only plan of the same day) — merged into D-029
- D-022 · 2026-12-18 · all · "보드는 최종적으로 측정하면되잖아" (read: develop and compare in simulation with board-measured delays; use the board once at the end to confirm the final comparison, plus short timing measurements a simulation needs; refines D-017) — merged into D-028
- D-023 · 2026-12-18 · all · "slurm 에서 진행하게 정리ㅓ해봐" (read: prepare the move of the PI session and the runs back to gsai-login-2 / Slurm; limits of D-013, D-014, D-015, D-020 apply there) — merged into D-027
- D-025 · 2026-12-18 · all · "slurm 연결이 끊겨서 ssh server 에서 진행했었고 최신 업데이트 받아서 다시 진행해 GS09 @/NAS/SJ/POSTECH/dl_imp/project 에서 진행했었음" (read: merge the gs09 line into the gsai-login-2 checkout and continue the project from here) — merged into D-027
- D-026 · 2026-12-18 · all · "1껏고 2 3 해도됨" (read: the gs09 session is closed; the CPU partition cpu-max10 may be used for file copies, no GPU; the gsai-login-2 commits may be pushed to the public GitHub repository, whose Pi user name / port matches were already public; the Pi address and key are still never committed) — merged into D-027
- D-024 · 2026-12-14 · all · "잠깐 프로세스 정지" + 16:42 "그니까 프로세스를 정지하라고" (read: pause the loop now: no watch, no hourly job, no new calls / runs / scouts until the user resumes; nothing was running at 04:35; 16:42 cron wake off for this project: kit.json {"wake": false}; remove it to resume) — retired 2026-12-18: the user resumed here (D-025). Was D-021 on the login2 line.
- D-012 · 2026-12-12 · all · "cron 으로 해도되고 claude 로 직접해도 1시간 점검해도 됨, 굳이 docker 에 다 포함해야 하나? 큰 데이터는 여기서 물려서 하면 되지 않나?" — retired 2026-12-13: kit (wake.py cron) + done (images env-only, data mounted; process/sites.md)
- D-008 · 2026-12-06 · PI · "stop the progress for now" — retired 2026-12-12: superseded by D-013 (resume)
- D-001 · 2026-12-01 · all · "suggest and test novel ideas for the Pi deployment; keep testing harder benchmarks on the board; primarily focus on board results." — retired 2026-12-12: moved to CHARTER 1 (G-1, process/goal_sources.md)
- D-002 · 2026-12-01 · all · "check recent research for novelty and proper baselines; compare against them; be constructively critical; no heuristic / easy / incremental proposals." — retired 2026-12-12: moved to CHARTER 1 (G-2, process/goal_sources.md)
- D-005 · 2026-12-01 · PI · "check progress every hour; clean GPU memory, storage and temporary files on GS11 and the Pi after jobs; no time limit; every hourly check advances a PoC." — retired 2026-12-12: superseded by D-011 (hourly check from the login node; GS11 retired)
- D-007 · 2026-12-02 · PI · "Budget cap 200 USD." (engine spend $147.28 at stop) — retired 2026-12-12: superseded by kit 099c50c (user 12-11: no total budget; per-experiment cap stays)
- D-009 · 2026-12-07 · PI · "템플릿 업데이트 하고 다른 세션에서 진행하게 정리해봐 한번" — retired 2026-12-12: done 2026-12-07 (kit migration)
- D-010 · 2026-12-11 · PI · "cluster 에서 진행하게 좀 정리해봐 github 에도 업데이트 하고" — retired 2026-12-12: done 2026-12-11; superseded by D-011 (cluster login node + gs09 + Slurm RTX3090)
- 2026-12-02 · "adopt the ai-research-loop-template (claims ledger, graveyard, hash-locked preregs, independent → blind review → synthesis → votes)" — superseded by D-009 (kit replaces the engine; ledger and preregs kept).
- 2026-12-02 · "Budget raised to $150" — superseded by D-007.
