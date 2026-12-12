# E-0033 call 2 smoke (code hash at smoke time of the runner files: rt_eval_e33b.py, gen_jobs2.py, pool2.sh, servers.sh, run_screen2.sh; analyze.py edited afterwards and re-tested with test_analyze.py 8/8 PASS + the smoke jsons)
Run: E-0033-smoke2b (gs09, 8 jobs x 1 episode, task 0, seed 7000, results/smoke2/*.json), servers: 8 TurboVLA (official ckpt, downloaded from HF to gs09 /SSD/huggingface/H-EmbodVis, google-bert/bert-base-uncased) + 4 pi0.5.
Pilot (E-0033-pilot, results/pilot/, results/pilot/tstar.md): 10 L0 episodes, first step with end effector within 15 cm of the target: median 36 -> t* = 26.
Sanity: the only change from the first-screen runner is flags with defaults that leave behaviour unchanged (--tstar -1, --dd_lo 1, t_near15 log). Not re-run bit-for-bit (the sp head is not deterministic between runs, see report call 1); F2 with --tstar 26 fired at t_ev = 26 in both F2 smoke jobs (expected 26).
Checks (expected -> actual):
- pi0.5 delay mixture mean 2.414 steps (120.7 ms): dd values {2,3}, mean 2.39 over 35 decisions -> OK
- TurboVLA runs stop-and-think: delay 24, holds 480-576 steps, chunk 12 executed per pause -> OK (F1 v15 TV task0 ep0: success at t=710; v25: failure, never lifted)
- F2 (tstar 26): L0 success t=149 (lift 46), SAT success t=318, both fired True at 26 -> OK
- F1 v25 L0 / SAT run through the production path with the rand belt -> OK (1 episode each: failure)
Known-answer contrast (decision logic, analyze.py on synthetic arms, test_analyze.py): L0 100 %, L2 50 % -> L0-L2 = +50.0 pp, L0-SAT +80.0 pp: PASS (8 / 8 cases incl. missing L2 arm, pi0.5 exclusion). Contrasts for TV / PI0 use the same boot_diff function (checked on the smoke jsons: 0.0 diffs, no error).
scripts/score.py: not applicable (no predictions block; PI accepted analyze.py selection.json as scorer, notes_for_next_round.md 23:20).
