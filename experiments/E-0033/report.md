status: done          # call 2: F1 15/25 + TurboVLA + pi0.5 arms and F2 common-t* re-run finished, analysed (results/selection.md); PI reads

# Report E-0033 (executor call 1)

## Milestones
- [x] code written: code/make_runner.py -> code/rt_eval_e33.py (E-0031 fast-chain runner + F2 / F3 / F4 flags + per-episode signals), gen_jobs.py, pool.sh, run_e33.sh, run_screen.sh, launch.sh, finalize.sh, analyze.py, test_analyze.py, pi05_latency.py, sync.sh
- [x] sanity test: E-0033 runner with no new flag = unmodified E-0031 runner, 2 / 2 episodes identical (ok, t, t_lift, acts, holds, ninf, dmin, delays); tolerance 0 (results/smoke/smoke.md)
- [x] smoke through the production path (16 jobs: F1-F4 x L0/L1/L2/SAT, 2 episodes each; per_unit.jsonl, metrics.json, manifest.md, smoke.md). `scripts/score.py` runs but gives `problems: no predictions block with rows in prereg.md` (the locked prereg is a selection rule, not win / kill rows) -> see Problems. Code hash (code/ dir): c50bf84074e8630dcf43d438580c2026aa92a9406db7793cc8a4267b02ee31bb.
- [x] pi0.5 per-decision latency, one RTX 3090 (gs09 GPU 7): **median 120.7 ms, std 0.5 ms, p5-p95 120.0-121.6 ms, mean 120.8 ms, n = 40 calls after 5 warm-up** (pre-processing + 50x7 chunk + post-processing, random 256x256 images, 8-D state, one sentence, host load average 23). = 2.4 control steps of 50 ms. results/latency/pi05_latency.json.
- [x] first-setting screen launched (run id `E-0033-screen-first`, jobs.jsonl): 160 jobs x 5 episodes = 800 episodes (F1 v15, F2 5-10 cm, F3 v10, F4 one switch; L0, L1, L2, SAT; 10 tasks x 5 init states = 50 per family x arm), gs09 GPUs 4-7, 2 clients per GPU. Log /SSD/dl_imp_vla/work/E-0033/out/full_first.log (gs09), per-job outputs .../out/full_first/*.json; start stamp 1797084587.
- [ ] done: when the log shows `EXIT 0` run `bash experiments/E-0033/code/finalize.sh first` (pulls the jsons, runs analyze.py, writes results/finalize.done, selection.md, mechanism.md, per_unit.jsonl, outputs.jsonl). Not yet run end to end (needs the EXIT line); analyze.py itself was exercised on the smoke jobs and on 8 synthetic decision cases.

Progress at the time of writing: 7 of 160 jobs done after ~9 min (L0 jobs); L2 and SAT episodes are 3-5x longer (up to ~1100 steps), so my estimate is **~3-3.5 h wall** for the whole list on 4 GPUs = ~12-14 GPU-h equivalent, i.e. at or slightly over the prereg's 12 GPU-h cap for the first settings alone (CPU-bound: ~25 CPU-h at 8 clients). Estimate only; the real wall x GPUs goes in the next call. The second settings (F1 25 cm/s, F3 20 cm/s; 80 more jobs) are NOT launched: `bash code/launch.sh second` does it.

## Against published work
Not applicable in this call (a screen; no published number reproduced).

## Calls
- 2026-12-12 · exec_1: built the F2 / F3 / F4 flags in a copy of the E-0031 runner, sanity + smoke, pi0.5 latency, analyze.py + synthetic tests, launched the first-setting screen on gs09 · files changed: experiments/E-0033/code/* (new), results/*, jobs.jsonl, report.md. Nothing outside experiments/E-0033/ in the repo. On gs09: /SSD/dl_imp_vla/work/E-0033/ (code copy, gl_nv copy of E-0031's EGL libs 89 MB, out/).

## Breakdown and outputs
Smoke only (2 episodes per cell, task 0; counts are NOT results): results/smoke/selection.md, mechanism.md, outputs.jsonl. Facts seen there that the full run will test:
- F1 / F2 / F3: L2 (1.2 s async) executes the old plan to its end then holds (mean 160 hold steps per episode); mean target displacement between observation and plan arrival grows with latency: F1 0.79 (L0) / 3.55 (L1) / 5.04 (L2) / 6.79 cm (SAT); displacement at the first close command 0.87 / 0.97 / 15.4 / 6.9 cm.
- F4: the switch happens (steps 16-53) in 8 / 8 episodes; in 1 of 8 (L1, salad dressing) the head lifted the switched object and put it in the basket; in the others it did not (approach failures 4, place failures 3). Earlier board work found these heads follow the instruction rarely (P-XINST), so F4 may show near-zero success in every arm.
- Two runs of the same configuration did not give the same episode outcomes (F1 L0 task 0 episode 0: success at t = 230 in the sanity run, failure in the last smoke run), because the sp head's flow noise / GPU kernels are not deterministic between runs; arms are paired by scene and torch seed, not bit-for-bit.
Per-level tables, failure phases and 2-3 quoted examples per arm come from the full run (analyze.py output).

## Deviations from the prereg
- **L2 arm uses `--from_start 1`**: with H = 16 planned steps (0.8 s) a 1.2 s delay makes every time-aligned action expired (first smoke: 0 / 2 successes in all four families, runs to the 6000-step cap). L2 = the arm keeps running the old plan until it ends, then holds; a plan is executed from its first action on arrival. SAT (sync) differs only in holding during the wait. Changes what L2 means; does not change the rule.
- **L0 = simulated delay (1 step with p 0.93, 2 steps p 0.07, `--dd_mix 0.07`)**, not a replay of the board; policy `t2_ours_dagger3bcall.pt` run in sim (`--policy sp`).
- **Suites**: F1-F3 on LIBERO-Spatial (BCall Spatial head), F4 on LIBERO-Object (BCall Object head; needs several objects and a basket). Prereg says "each suite's scenes" without naming one.
- **Belt parameters not in the prereg**: random-reversal release belt (`--belt rand`, mean run 1 s), range +-10 cm (`--amp 10`), release at 3 cm lift (`--rel 0.03`) for F1; same for F3 on the receptacle, which stops once the target was lifted and the gripper opens. F2 timing: first plan arrival + U{5..40} control steps, only if the target is not lifted and the gripper not closed (else `fired = False`, recorded).
- **F4 success** = the switched-to object lifted >= 3 cm after the switch and in the basket's contain region (calibrated: the same geometry agreed with the env's success on the original target in 8 / 8 smoke episodes); the env's original-task success is kept as `ok_env` in outputs.jsonl.
- **pi0.5 sim reference arms (L0 and at its measured latency 120.7 ms) were not run in this call** (the brief's Do list has the latency number, not the sim arms). analyze.py takes them through `--pi05 file.json` ({"F1|v15": {"rate": x}, ...}); without it `pi05_ok` is null and the E-0034 pick lists the largest sensitive gap without the 10 pp exclusion.
- **Launched without the pre-launch check**, following the brief's item (3). **Only first settings launched** (brief); the prereg's budget clause allows all settings if the cap holds, which my estimate puts in doubt (see Milestones).
- Episode cap: each episode ends after `maxs` executed actions (Spatial 220, Object 280) as in all earlier runs, not after a wall-time cap, so slow arms get the same number of actions.

## Problems / what a fix round needs
- scripts/score.py cannot decide: the locked prereg has no ```predictions block. Smallest fix: a prereg v2 with a predictions block (e.g. a `role: win` row per family x setting: metric success, group L0, vs L2, direction above, threshold 0.20), or accept analyze.py's selection.json as the scorer.
- finalize.sh has not run against a finished run (needs `EXIT 0` in the gs09 log).
- jobs.jsonl: the screen job has its start line and a submitted line (no pid; detached `docker exec -d`); the end line must be added by the PI from the log's `EXIT` stamp (gs09 cannot see the project folder).
- gs09 load average was 22-28 during the run; sim speed (and so wall time) depends on it.

## Cleanup
- Deleted: gs09 /SSD/dl_imp_vla/work/E-0033/out/smoke*, out/sanity, smoke job lists (~3.4 MB); scratchpad temp dirs (sm, ta, ta2); `code/__pycache__`.
- Left on purpose: gs09 /SSD/dl_imp_vla/work/E-0033/ (94 MB: code copy, gl_nv EGL libs, out/full_first running, pi05_latency.json) - the running screen uses it; to be removed at close with process/site_cleanup.sh (D-019). No files on the Pi (no board in this experiment). results/smoke/raw (1.6 MB) and results/smoke/sanity kept: cited by smoke.md.

## PI read of the first screen (2026-12-12 23:45; results/selection.md, mechanism.md)
- Async 1.2 s (L2) is ~0% in every family (160 hold steps per episode: the action queue runs dry). That is a property of async execution at long delay, not evidence that slow deployment loses: the deployment mode of a 1.2 s policy is stop-and-think (SAT).
- SAT vs L0 (the contrast that matters for an on-board speed advantage): F2 SAT 72 vs L0 60 (L0 - SAT -12 [-22, -2]: pausing wins on a one-shot displacement); F3 60 vs 62 (+2 [-12, +14]); F4 12 vs 12; only F1 (continuous belt) favours speed, +10 [0, +20], and there L0 itself is only 20%.
- So by the rule F2 is selected, but by the deployment reading (review issue 2) F2 / F3 / F4 do not show an advantage for a fast policy: a slow policy that stops and re-observes does as well or better. The advantage appears only where the world keeps moving during the pause (F1), where our head is weak (20%, failures mostly in transport 23/40).
- Moderate async delay (L1 0.35 s) costs 16-24 pp in F1-F3: the head's async execution degrades with delay; at the board's ~50 ms this is not an issue.
- Next (call 2): F1 at 15 and 25 cm/s with SAT, TurboVLA itself (SAT 1.2 s) and pi0.5 async at 120.7 ms on the same seeds; F2 re-run with a common t* for L0 vs SAT only (rev 1 deviation). Selection for E-0034 by the deployment reading: ours L0 vs TurboVLA SAT.


---
# Call 2 (exec_2, 2026-12-12/13)

## Milestones
- [x] F2 t* pilot (E-0033-pilot, 10 L0 episodes, tasks 0-9): first step with the end effector within 15 cm (3-D) of the target: 19 23 30 31 36 36 36 45 46 76 -> median 36, **t* = 26** (results/pilot/tstar.md). Teleport (8 cm, seeded direction) fires at env step 26 only if the target is not lifted and the gripper not closed: fired in 50/50 (L0) and 50/50 (SAT) episodes, so no pair is excluded.
- [x] code: code/make_runner_b.py -> rt_eval_e33b.py (flags --tstar, --dd_lo, t_near15 log), gen_jobs2.py, pool2.sh, servers.sh, run_screen2.sh, launch2.sh, analyze.py extended (arms TV, PI0; deployment-contrast table; L0 / SAT vs TV paired-seed lists). Code hash at the end: see below.
- [x] smoke (E-0033-smoke2b, 8 jobs x 1 episode, results/smoke2/smoke.md, manifest.md). First smoke try (smoke2) failed: TurboVLA checkpoint and BERT were not on gs09; downloaded from Hugging Face (H-EmbodVis/TurboVLA `turbovla_libero.pth` 825 MB, google-bert/bert-base-uncased 421 MB) into gs09 /SSD/huggingface/ and relaunched.
- [x] full run `E-0033-screen-c2`: 80 jobs x 5 episodes = 400 episodes, gs09 GPUs 4-7, 2 clients per GPU, 8 TurboVLA servers + 4 pi0.5 servers (one server per client). Wall 1143 s (start 1797087427, end 1797088570, EXIT 0, 80 / 80 jsons). Cost: 1143 s x 4 GPUs = 1.27 GPU-h for this run (+ ~0.25 GPU-h pilot / smokes); first screen 1611 s x 4 = 1.79 GPU-h; total E-0033 so far ~3.3 GPU-h of the 12 GPU-h cap. CPU-bound.
- [x] finalize: `bash code/finalize.sh first c2` -> results/finalize.done (run ids E-0033-screen-first, E-0033-screen-c2; 1200 units), selection.md / .json, mechanism.md, per_unit.jsonl, outputs.jsonl, trajectories.md.
- Reused from the first screen (same seeds 7000 + 100 x task, init states 0-4, so paired): F1 v15 ours L0 / SAT (and L1, L2). Not re-run.

## Arms as run (facts)
- ours L0 / SAT: as in call 1 (L0 delay 1 step p 0.93 / 2 steps p 0.07, E 8; SAT delay 24 steps, sync, E 8).
- **TV** = TurboVLA official LIBERO checkpoint (official suite stats, `baselines/serve_turbovla2.py`, bf16), `--policy remote --mode sync --d 24 --E 12`: the arm holds still for 24 steps (1.2 s) per decision, then executes 12 actions (its chunk). The same 280-action cap per episode as every arm (holds are not counted).
- **PI0** = pi0.5 (lerobot, `serve_pi05.py`, 50-step chunk), async, E 8, delay 2 steps with p 0.586 or 3 steps with p 0.414 (mean 2.414 steps = 120.7 ms, the measured median). Logged delays {2, 3}, mean 2.39 in smoke. pi0.5 inference itself ran at zero simulated cost (delay is the injected one).

## Results (success %, 50 episodes per cell = 10 tasks x 5 init states; paired by (task, episode); task-cluster bootstrap 20k, seed 20261201)
| family | setting | L0 | SAT | TV | PI0 | L0-SAT | L0-TV | L0-PI0 | SAT-TV |
|---|---|---|---|---|---|---|---|---|---|
| F1 | v15 | 20 | 10 | 16 | 8 | +10 [0, +20] | +4 [-6, +12] | +12 [0, +24] | -6 [-16, 0] |
| F1 | v25 | 4 | 8 | 16 | 4 | -4 [-12, +4] | -12 [-22, -2] | 0 [-6, +6] | -8 [-20, +2] |
| F2 | d8t (t* = 26, 8 cm) | 38 | 60 | - | - | -22 [-36, -8] | - | - | - |
(For comparison, first screen F2 with arm-relative timing, d5-10: L0 60, SAT 72, L0-SAT -12 [-22, -2].) F3 / F4 unchanged from call 1 (results/selection.md).
Per task tables: results/selection.md. Sensitivity rows (L0 - L2) exist only for the first-screen cells; **v25 and F2 d8t have no L2 arm, so the registered speed-sensitive rule is not evaluated there** (selection.json shows `speed_sensitive` absent). selection.json still lists F2 d5-10 as the rule's E-0034 pick (L0 - L2 +60, pi0.5 reference not in that cell). Rule-based pi0.5 viability (L0 >= PI0 - 10 pp) holds in F1 v15 (20 vs 8) and v25 (4 vs 4). Viability vs TurboVLA (L0 - TV >= +10 pp) is **not met** in either F1 setting (+4, -12).
- The task asked for ours L0 - TurboVLA SAT and ours L0 - pi0.5@120.7 ms; these are the L0-TV and L0-PI0 columns. F2 has no TV / PI0 arm (brief item 2: L0 and SAT only), so those two contrasts do not exist for F2.

## Breakdown and outputs (results/mechanism.md has the full table)
Failure phase counts (failures: approach / grasp / transport / place), mean hold steps, mean target displacement between observation and action onset (cm), displacement at the first close command (cm):
| cell | arm | fails | approach | grasp | transport | place | holds | disp obs->act | disp at close |
|---|---|---|---|---|---|---|---|---|---|
| F1 v15 | L0 | 40/50 | 4 | 10 | 23 | 3 | 1.1 | 0.63 | 0.98 |
| F1 v15 | SAT | 45/50 | 7 | 8 | 30 | 0 | 788 | 4.70 | 5.38 |
| F1 v15 | TV | 42/50 | 8 | 4 | 29 | 1 | 533 | 4.90 | 3.80 |
| F1 v15 | PI0 | 46/50 | 4 | 9 | 29 | 4 | 2.5 | 1.31 | 1.83 |
| F1 v25 | L0 | 48/50 | 1 | 9 | 37 | 1 | 1.1 | 0.84 | 2.23 |
| F1 v25 | SAT | 46/50 | 3 | 4 | 34 | 5 | 806 | 4.05 | 4.14 |
| F1 v25 | TV | 42/50 | 5 | 6 | 29 | 2 | 535 | 4.75 | 4.35 |
| F1 v25 | PI0 | 48/50 | 3 | 12 | 30 | 3 | 2.5 | 1.98 | 3.18 |
| F2 d8t | L0 | 31/50 | 11 | 4 | 11 | 5 | 1.1 | 0.20 | 0.54 |
| F2 d8t | SAT | 20/50 | 7 | 2 | 9 | 2 | 557 | 0.50 | 0.28 |
- In F1 most failures of every arm are in transport (23-37 of 40-48): the target was lifted and did not reach the receptacle within the action cap. F1 success is low for all arms (4-20 %); the largest contrast in v15 (+12 vs PI0, +10 vs SAT) has lower bound 0.0, so it does not exclude zero; the only interval strictly away from zero in F1 is v25 L0 - TV = -12 [-22, -2] (TurboVLA better).
- Paired-seed lists (mechanism.md): F1 v15 L0 ok & TV fail 5, TV ok & L0 fail 3; F1 v25 L0 ok & TV fail 1, TV ok & L0 fail 7; F2 d8t L0 ok & SAT fail 0, SAT ok & L0 fail 11.
- Read 3 + 3 paired seeds (results/trajectories.md, summary from the per-episode record; per-step traces in full_raw/*.json rows[].tr):
  - L0 ok, TV fail (F1 v15): task 0 ep 4: L0 lifted at t = 48, success t = 66; TV lifted at t = 298, ended in transport, target had moved 12.0 cm between observation and the first close command, 576 hold steps, 856 steps. Task 2 ep 1: L0 success t = 174; TV lifted at t = 155 but 13.7 cm displacement at close, fail in transport. Task 4 ep 1: both lifted at t = 3 (target already rising at the start), L0 success t = 122, TV did not complete within its 280 actions (disp at close 0.0 cm).
  - TV ok, L0 fail (F1 v25): task 2 ep 0: L0 lifted t = 112, failed in transport at the action cap (281 steps); TV lifted t = 176 (15.7 cm displacement at close) and succeeded at t = 396. Task 2 ep 3: both lifted t = 27; L0 fail (transport), TV success at t = 462. Task 4 ep 1: both lifted t = 2; L0 fail (transport) at 281 steps, TV success t = 639 (432 hold steps).
  - In these six, the L0 failures at v25 end at the 280-action cap while TV completes transport after more simulated time (396-639 steps including holds): L0 lifted the target, then did not carry it to the receptacle in 280 actions.
- Facts that bear on reading the table (no interpretation): (a) per-episode action cap is 280 actions, holds are free, so slow arms get more simulated time; (b) F1 uses the release belt (belt stops driving the target at a 3 cm lift); (c) t_lift = 2-3 in several seeds means the target was already above its start height when first checked.

## Deviations (call 2)
- F1 v15 L0 / SAT come from the first screen (not re-run), same seeds.
- TurboVLA assets were downloaded to gs09 (HF) because they were not staged there; the checkpoint hash was not compared with the earlier sites' copy.
- pi0.5 delay is a 2 / 3-step mixture matching 120.7 ms; pi0.5 runs with E 8 (not its native chunk length), async, no own latency in the loop. TV uses E 12 (its native chunk) at 24-step delay.
- F2 t* is one fixed step (26) for all seeds and arms (prereg: a fixed step); for SAT the teleport at step 26 falls in the arm's first 24-step hold window or right after it.
- No TV / PI0 arm for F2 (brief).
- scripts/score.py not run (no predictions block; analyze.py selection.json is the scorer by PI decision).

## Problems
- The first-screen F2 (d5-10, arm-relative timing) and the rev-1 F2 (d8t) disagree in level (L0 60 vs 38; SAT 72 vs 60): the two use different displacement (5-10 cm vs 8 cm) and event time; sign of L0 - SAT is the same (-12 vs -22).
- code hash and jobs.jsonl: E-0033-screen-c2, -pilot, -smoke2b have start and end lines; E-0033-smoke2 has a failed line (killed by me, TurboVLA files missing).

## Cleanup (call 2)
- Deleted: scratchpad temp dirs (ta, sm2, sm2out); gs09 out/srv, out/pilot, out/smoke2 (copies are in results/); all 12 baseline servers stopped by run_screen2.sh (checked: no serve_* process).
- Left on purpose: gs09 /SSD/huggingface/H-EmbodVis (825 MB) and /SSD/huggingface/google-bert (421 MB), needed for any TurboVLA run on gs09 (E-0034); /SSD/dl_imp_vla/work/E-0033/ (code, gl_nv, out/); to be removed at close with process/site_cleanup.sh (D-019). results/smoke2 and results/pilot kept (cited).

## Calls (call 2)
- 2026-12-12/13 · exec_2: t* pilot, built rt_eval_e33b.py + job / server scripts, smoke (one failed try for missing TurboVLA files), full run E-0033-screen-c2 (80 jobs), finalize, extended analyze.py · files changed: experiments/E-0033/code/{make_runner_b.py, rt_eval_e33b.py, gen_jobs2.py, pool2.sh, servers.sh, run_screen2.sh, launch2.sh, pilot.sh, analyze.py}, results/{pilot, smoke2, full_raw (c2 jsons added), selection.*, mechanism.md, per_unit.jsonl, outputs.jsonl, metrics.json, finalize.done, trajectories.md}, jobs.jsonl, report.md. Outside the project: gs09 HF downloads listed above. Nothing else in the repo.
- Code hash (code/ dir, end of call 2): 9a83782f55aec07541feaa973dcd213153dd5e9dd21c42a3238ea6230f84480b

## PI close (2026-12-13 00:35)
- Registered rule: F2 d5-10 picked by L0 - L2, but L2 (async 1.2 s) fails by queue exhaustion, and the deployment-mode contrasts do not favour speed when time is unlimited: L0 - SAT F2 d8t -22 [-36, -8], F3 +2, F1 v15 +10 [0, +20]; L0 - TurboVLA F1 v15 +4, v25 -12 [-22, -2].
- PI re-score (results/pi_rescore/time_cap.md, exploratory, not registered): the arms ran with an equal ACTION cap, so slow arms got 2-4x more simulated time (holds free). Every success of ours finishes within 14 s; stop-and-think needs 30-40 s to reach its final rate. With a 20 s deadline: F2 d8t ours 19 vs SAT 10, F2 d5-10 30 vs 12, F3 31 vs 8, F1 v15 10 vs TurboVLA 4. Without a deadline the slow policy catches up or passes.
- Reading: the on-board advantage is time-to-completion. A hard task where it counts is one with a deadline or throughput target (items leave, a person waits), not merely a moving object. F4 (instruction switch) is out: our head rarely follows the new instruction (success ~12%, t_ok not logged for F4).
- Outcome: HOLD (no family selected under the registered rule; E-0034 is preregistered with an explicit deadline, TurboVLA itself on F2 / F3, and a board stage).
