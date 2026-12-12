status: infeasible        # running | smoke_pending | ready | done | failed | infeasible | blocked

# Report E-0035
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [ ] code written (files)
- [ ] sanity test (result)
- [ ] smoke through the production scorer (1-2 units; per_unit.jsonl written; score.py runs)
- [ ] full run launched (run ids in jobs.jsonl)
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Against published work
<!-- PI, at close, from the audit's `published` lines: published vs our value, difference and tolerance,
reproduction status; for settings that cannot be compared, the difference and the claim still open -->

## Calls
- 2026-12-13 · call 1: read prereg and E-0032/E-0034 tooling; checked gs09 (dlimp) and login for the training data of t2_ours_para_t; wrote this report. No jobs launched, no code written, no files changed outside report.md.

## Breakdown and outputs
<!-- score.py per-level table (every Breakdown factor); failure types counted in the outputs; 2-3 quoted examples per
arm (a win, a loss) with their signals -->

## Deviations from the prereg
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Problems / what a fix round needs
**status: infeasible** — the prereg's training step cannot run as written.
- Registered: N is fine-tuned from t2_ours_para_t with "its own old mix + the dynamic set" (baselines/train_t2.py --suite spatial --init_ckpt).
- Recipe found: /SSD/dl_imp_vla/rt/g377.sh (gs09 dlimp) trained t2_ours_para_t with `--dagger "$L/dagger_r[12]/*.npz,$L/dagger_bcall_Sp/*.npz,$L/dagger_sp_para/*.npz" --group_w "*dagger_sp_para/*:0.5" --task_text $L/bcall_text_para.json --task_text_raw 1 --hist_fix 1 --init_ckpt t2_ours_dagger3bcall.pt --iters 8000 --seed 0`, with L=/SSD/dl_imp_vla/turbo_ft.
- Missing: /SSD/dl_imp_vla/turbo_ft on gs09 holds only pi05_action_meanstd.npz and pi05feat_spatial.npz. dagger_r1, dagger_r2, dagger_bcall_Sp, dagger_sp_para and bcall_text_para.json are absent there. They are also absent from the login copy (/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/turbo_ft has only pi05feat_spatial.npz), from /SSD/sj_dl_imp/dl_imp_vla/turbo_ft on the gs09 host, and from bounded finds under /SSD (gs09) and /data-store1/leesangjun.
- Only the Spatial/LIBERO-10 old sets that E-0032 copied (work/E-0032/old: dagger_l10_[12], dagger_bcall_L10, bcall2_text.json) exist, and those are LIBERO-10, not Spatial.
- Smallest fixes (PI picks one): (a) restore turbo_ft/dagger_r[12], dagger_bcall_Sp, dagger_sp_para and bcall_text_para.json from wherever they were archived; (b) amend the prereg: N = t2_ours_para_t fine-tuned on the Spatial demos plus the dynamic set only (group_w 0.5), same 8000 iters / seed 0 / hist_fix 1, with the loss of the old DAgger mix named (it can raise the static-regression loss); (c) as (b) but with the static regression as the only guard.
- Also noted for the next call: GPUs 4-7 on gs09 each carry an E-0032 pi0.5 server (ports 10950-10957, 4-GPU pool), so our 2 clients per GPU plus servers share them; kit is 2 commits behind (watch.py).
- Not tested: collection (rt_eval_e34.py already supports --rec and --label_rport, so step 1 looks feasible) and training/eval code paths.

## Cleanup
Nothing created apart from this report; nothing deleted; no processes started.
