status: running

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

## Call 3 (base eval, Slurm)
- 2026-12-13 · call 3: BASE arm only (t2_ours_para_t.pt), 400 episodes on Slurm: F3 v10 tasks 0-9 x inits 0-19 (seed 8000+100*task, 20 eps per task), F2 d8t (init0 5, 10 eps/task, E-0034 stage-S seeds), static LIBERO-Spatial (init0 0, 10 eps/task). Flags identical to code/gen_jobs.py eval/reg (--d 2 --dauto 1 --dd_mix 0.07 --mode async --E 8 --nfe 4, wallcap 1200, trace 1). Smoke: results/smoke_base.md (F3 t0, 2 episodes, OK).
- Launch: `code/slurm_base_launch.sh full <work dir>` → 12 one-GPU jobs E-0035-basefull-s0..s11 (Slurm 1765501-1765512), 4 lanes (job k starts after job k-4, so at most 4 GPUs), each ≤4 h, balanced by estimated time; each job records its start/end line in jobs.jsonl. Raw per (family, task) json + log: /SSD/dl_imp_vla/work/E-0035/basefull/ (login: /data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/work/E-0035/basefull/).
- Status at the end of this call: wave 1 (s0-s3) running, s4-s11 pending on dependencies. Jobs skip a task whose json exists, so a timed-out job can be resubmitted from its shard file.
- To finish (after all 12 end): `python3 experiments/E-0035/code/slurm_base_finalize.py <work dir>/basefull experiments/E-0035/results/base` → results/base/per_unit.jsonl + summary.md (missing cells listed).
- Pairing note: base is run with --init0/--seed per whole task (20 eps in one process), so per-episode streams are seed+ep. N must be run with the same F3 call shape (task, eps 20, init0 0, seed 8000+100*task) to be paired exactly; call 2's gen_jobs.py eval mode (init0 5, 10 eps) differs from this for F3.
- Files created: experiments/E-0035/code/slurm_base_gen.py, slurm_base_run.sh, slurm_base_launch.sh, slurm_base_finalize.py; results/smoke_base.md, results/smoke_base_F3_t0.log; jobs.jsonl lines; this section. Nothing outside experiments/E-0035 changed, call 2 files untouched.
- Cleanup: deleted work/E-0035/basesmoke2 shards (smoke leftovers). Left: basefull work dir (jobs read/write it).
