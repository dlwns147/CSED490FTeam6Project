status: running        # first-setting screen launched detached on gs09 (run id E-0033-screen-first); builds, smoke, latency, analyze.py done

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
