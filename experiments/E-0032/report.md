# Report E-0032

status: running

## Milestones
- [x] step 1 pipeline: base eval jobs written (code/gen_jobs.py), smoke of eval path, collection and takeover replay done
- [~] step 1 base eval on 105 plus cells + 10x20 std inits: RUNNING (run E-0032-base-eval, gs09 GPUs 4-7, 115 jobs, 16 parallel; started 2026-12-12 ~20:34 KST)
- [ ] step 2 data collection (arm C / R): not launched
- [ ] step 3 train C and R, evaluate, go rule: not launched
- Registered full smoke (rule 7: manifest.md, known-answer contrast on score.py, decision cases): NOT complete, see results/smoke/smoke.md.

## What was found / built (facts)
- Base checkpoint ckpt/t2_l10_dagger3bcall.pt (suite 'ten'); its training mix = turbo_ft/dagger_l10_[12] + dagger_bcall_L10 (train_t2.py --suite ten --tk_filter 0 --task_text_raw 1 --task_text bcall2_text.json, no --init_ckpt in the original; g301_chain.sh). Copied (npz only, 5.7 GB) from gs11 to gs09 /SSD/dl_imp_vla/work/E-0032/old/ plus pi05feat_spatial.npz (665 MB, needed by serve_pi05.py) to /SSD/dl_imp_vla/turbo_ft/ on gs09 (it was missing there).
- Evaluation cells: 105 LIBERO-Plus LIBERO-10 task ids = those of g329.jobs (code/eval_plus_ids.txt), seed 5000, init0 0, 1 ep each; standard: tasks 0-9, 20 eps each (init0 0), seed 5000.
- Training-side cells: the 280 LIBERO-Plus LIBERO-10 ids of the earlier collection g301c (code/train_plus_ids.txt, disjoint from the 105 eval ids; asserted in gen_jobs.py) and standard inits 20-29. Caveat: the base was itself trained on rollouts from those 280 ids (g301c) — they are training inits for it, as the prereg requires, but not new to it.
- Collection time: ~7 min per 2-episode job incl. teacher calls on a loaded GPU. A full collection of 140 plus ids x 2 eps + 10 std tasks x 10 eps = ~380 episodes; at 4 GPUs x 4 parallel that is about 2-3 h (estimate, not measured at scale).
- Takeover replay works as a recovery-segment collector: same seed gives a bit-identical student prefix (max abs diff 0.0 over 100 frames), pi0.5 takes over at the first plan >= K. So the plan for arm R: collect with the student alone (arm C data), list failed episodes from the json rows, replay each failed (task, init, seed) with --takeover K,K for K in {120,240,360} (code/gen_jobs.py recover --fails), keep teacher-successful episodes from the takeover frames on (code/mk_recovery.py). Deviation to flag: prereg step (3) says rewind "K states before the first irreversible event"; replay at fixed K steps is the implemented version.
- Open problem: train_t2.py loads all frames of --dagger files; the takeover files contain the student prefix frames too, mk_recovery.py keeps only tk frames of successful episodes. Matched steps/teacher budget for C vs R not yet fixed in code.
- prereg.md has no predictions block, so scripts/score.py has no win/kill rows; the go rule / C-base / R-C bootstraps must come from a script in code/ (not written yet).

## Next call
1. When E-0032-base-eval ends (gs09 work/E-0032/base_eval.end, results under work/E-0032/eval/base/), run `python3 code/summarize_eval.py <copied dir>` (per-unit ok, no-lift, closes) and compare with 57.1.
2. Launch collection (gen_jobs.py collect; pool.sh with TEACH=1 starts one pi0.5 server per GPU), then recovery replays, then train C and R (train_t2.py as in the g301 line, --init_ckpt t2_l10_dagger3bcall.pt, --hist_fix 1, same --iters), then eval of both with gen_jobs.py eval --ckpt.

## Breakdown and outputs
None yet (base eval still running). Smoke units only: results/smoke/eval_units.jsonl.

## Calls
2026-12-12 call 2 · read prereg/pipeline; copied old training data + pi05 feature file to gs09 (outside project); wrote code/{gen_jobs.py,pool.sh,sync_code.sh,summarize_eval.py,mk_recovery.py,eval_plus_ids.txt,train_plus_ids.txt}; smoke runs; launched base eval. Files changed: experiments/E-0032/{report.md,jobs.jsonl,code/*,results/smoke/*}. Nothing outside E-0032 changed in the repo.

## Deviations from the prereg
Replay at fixed takeover steps instead of "K states before the first irreversible event" (see above). Smoke not complete per rule 7.

## Cleanup
Left on purpose (running job / next call needs them): gs09 /SSD/sj_dl_imp/dl_imp_vla/work/E-0032/ (old/ 5.7 GB, eval/, smoke/, code/, jobs files) and /SSD/sj_dl_imp/dl_imp_vla/turbo_ft/pi05feat_spatial.npz (665 MB). Removed: scratchpad job files, teacher server logs. No teacher server is running.

## Note for the PI
notes_for_next_round.md (rev 2 / rev 3, 20:15-20:35) was written after this call's brief; this call followed rev 1. The base eval uses gs09 GPUs 4-7 only (GPUs 0-3 and Slurm lanes were idle per watch.py --lanes and are free for exec_3). Base-eval jobs follow rev 1 cells (105 plus + 10x20 std); lift definition of rev 3 (+2 cm within 40 steps) is not what summarize_eval.py uses (it uses the env's t_lift is None).
