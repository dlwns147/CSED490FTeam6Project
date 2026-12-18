status: done

# Report E-0035
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->
Prereg revision 1 (prereg.md, 02:08): one paired estimand, F3 v10 N - base success at 60 s on 200 cells (tasks 0-9 x init 0-19); F2 d8t and E-0034 TurboVLA / pi0.5 descriptive; static regression 10 x 10, 220-step cap; label cadence = one pi0.5 label per student decision point. Calls 2 (this section; collection, training of N, N's evals on gs09) and 3 (base arm on Slurm, last section) run in parallel.

## Milestones
- [x] code written: experiments/E-0035/code (rt_eval_e35c.py, gen_jobs2.py, run_all2.sh, train_t2_e35.py, train_N2.sh, serve_pi05_mt.py, analyze2.py, collect_stats.py, launch2.sh, finalize2.sh)
- [x] sanity test: results/smoke/smoke.md (student rollouts, one label per decision exact, 8 concurrent clients on 4 teachers, 30-iteration training with masked sampling)
- [x] smoke through the analyzer: results/smoke/per_unit.jsonl, verdict_record.json; known-answer and decision cases in results/smoke/known_answer. `scripts/score.py` returns verdict `none` with problems "no predictions block in prereg.md" and "prereg.lock missing" (prereg revision 1 has no predictions block, lock is prereg.r1.lock only): PI side. The registered rule is applied by code/analyze2.py.
- [x] full run launched: E-0035-chain2 (gs09 dlimp, GPUs 4-7, log /SSD/dl_imp_vla/work/E-0035/out/chain2.log, states in out/state, failure file out/FAILED). Code hash at launch in the jobs.jsonl line.
- [x] done (call 6): after the chain log shows `EXIT 0` and call 3's base arm is complete (30 jsons), run `bash experiments/E-0035/code/finalize2.sh` (pulls N's jsons and the base jsons, runs analyze2.py, score.py, writes results/finalize.done), then results/verdict_record.json is the registered verdict.

## Against published work
<!-- PI, at close -->

## Calls
- 2026-12-13 · call 1: read prereg and E-0032/E-0034 tooling; found the Spatial training sets missing on gs09 (status infeasible).
- 2026-12-13 · call 2: copied dagger_r1, dagger_r2, dagger_bcall_Sp, dagger_sp_para (npz, 3.4 GB) + bcall_text_para.json from gs11 container actquant and turbo_ft/spatial_meta.npy (4 MB, needed by train_t2.py) to gs09 /SSD/dl_imp_vla/turbo_ft/; wrote the code; 7 smoke runs (E-0035-smoke..smoke7b); launched E-0035-chain2. Changed files: experiments/E-0035/code/*, results/smoke/*, jobs.jsonl, this report. Nothing outside experiments/E-0035 changed; on gs09 only /SSD/dl_imp_vla/work/E-0035, /SSD/dl_imp_vla/turbo_ft (copied sets, dagger_dyn35 later), /SSD/dl_imp_vla/ckpt/t2_ours_E35_N.pt (later).

## What the chain does (code/run_all2.sh, seeds / manifests)
1. Teachers: one pi0.5 server per GPU 4-7 (ports 10504-10507, code/serve_pi05_mt.py: the stock serve_pi05.py accepts one client at a time; this copy has one model thread and a thread per connection so two clients share a teacher). E-0032's servers were gone when the chain started (GPU 4-7 memory 4 MiB).
2. Collection: student t2_ours_para_t (async, delay mix of E-0034 OURS) on F2 d8t (`--f2 8,8 --tstar 26`) and F3 v10 (`--recbelt 1 --belt rand --v 10 --amp 10 --rel 0.03`), tasks 0-9, init 20-39 (4 jobs of 5 episodes per family and task, seed 9000+100*task; 80 jobs, 400 episodes), labels at decision points only (`--lab_dec 1`: one teacher chunk label at the first step with t >= nxt, every E = 8 steps; all other steps are recorded for the history frame with weight 0). No teacher rollouts. Manifest: out/collect.jobs; per family and task episodes, successes, recorded and labelled states, queries, label wall time: out/collect_stats.md; data hash: out/dyn_manifest.sha.
3. Training N: `train_N2.sh` = g377 recipe (/SSD/dl_imp_vla/rt/g377.sh): `--feat ours --task_text_raw 1 --task_text bcall_text_para.json --dagger "dagger_r[12],dagger_bcall_Sp,dagger_sp_para,dagger_dyn35" --hist_fix 1 --init_ckpt t2_ours_para_t.pt --iters 8000 --seed 0`; `--group_w dagger_dyn35:0.5` (g377 gave dagger_sp_para 0.5; here the single group is the new set, everything else shares the other 0.5). Checkpoint t2_ours_E35_N.pt; hash out/N_ckpt.sha.
4. Eval of N (30 jobs): F3 v10 init 0-19 (20 episodes per task, seed 8000+100*task, the same call shape as call 3's base shards), F2 d8t init 5-14 (E-0034 stage-S seeds), static LIBERO-Spatial init 0-9; wallcap 1200 env steps. A missing job is re-run once (second pool pass), then its cells are scored as failure for that arm (analyze2.py).
5. Base arm: call 3, Slurm (results/base/..., raw jsons under /data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/work/E-0035/basefull).

## Breakdown and outputs
Finalize ran (code/finalize2.sh, rc 0; 30 base jsons = 8 Slurm + 22 gs09, 30 N jsons, 0 missing cells). Files: results/analyze.out, report_tables.md, breakdown.md, verdict_record.json, per_unit.jsonl, finalize.done, ../verdict.json.
`scripts/score.py` -> verdict.json = `none` (no predictions block in prereg.md, prereg.lock missing: known PI-side problem). Registered rule via analyze2.py: **INCONCLUSIVE**.
- F3 v10 (primary) N - base success@60s: +0.070 [-0.020, +0.160] (200 cells)
- static regression N - base (220-step cap): +0.010 [+0.000, +0.030] (100 cells)
- F2 d8t (descriptive) N - base: -0.020 [-0.180, +0.150] (100 cells)

| cell | arm | n | success % | t_ok median s | throughput/min | fail approach | grasp | transport | place |
|---|---|---|---|---|---|---|---|---|---|
| F3_v10 | N | 200 | 61.5 | 6.1 | 1.301 | 0 | 0 | 22 | 55 |
| F3_v10 | base | 200 | 54.5 | 5.8 | 1.022 | 1 | 0 | 27 | 63 |
| F3_v10 | TV (E-0034) | 100 | 62.0 | 18.4 | 1.059 | 3 | 0 | 15 | 20 |
| F3_v10 | PI0 | 100 | 68.0 | 6.2 | 1.607 | 0 | 0 | 8 | 24 |
| F2_d8t | N | 100 | 51.0 | 7.1 | 0.869 | 23 | 4 | 15 | 7 |
| F2_d8t | base | 100 | 53.0 | 9.3 | 0.910 | 22 | 4 | 15 | 6 |

Per task success N / base (%):
- F3_v10: t0 65/55, t1 55/60, t2 65/35, t3 65/65, t4 70/45, t5 40/55, t6 85/60, t7 60/55, t8 35/30, t9 75/85. N higher on 6 tasks, equal on 1, lower on 3 (t1, t5, t9); the largest gains (t2 +30, t4 +25, t6 +25) are 20 episodes each, so single-task differences are within noise.
- F2_d8t: t0 60/70, t1 60/70, t2 60/90, t3 80/20, t4 0/0, t5 10/0, t6 90/80, t7 20/70, t8 80/80, t9 50/50. Gains and losses of 50-60 points cancel (t3 +60, t7 -50, t2 -30); tasks 4 and 5 fail in both arms.
- REG_static: 100/100 on all tasks except t5 90/90 and t8 100/90.
Failure phase on F3: failures are in transport and place for both arms (N 22+55 of 77, base 27+63+1 of 91); no grasp failures. On F2 d8t most failures are in approach (N 23, base 22). Holds (mean 1.06, holds>=2 share 0.06) and release offset are the same for the two arms (breakdown.md). Per-task, per-host and phase tables: results/breakdown.md.
The claim "N > base" holds on F3 only as a point estimate; the interval includes 0. No example transcripts were quoted: per-episode outputs are in results/outputs.jsonl and rawN / rawbase.

### Timing per arm x host (results/breakdown.md)
| cell | arm | host | episodes | plan ms/query | env step ms | dd=1 | dd=2 | dd>=3 |
|---|---|---|---|---|---|---|---|---|
| F3_v10 | N | gs09 | 200 | 26.3 | 22.9 | 0.928 | 0.072 | 0 |
| F3_v10 | base | gs09 | 120 | 46.6 | 469.2 | 0.926 | 0.074 | 0 |
| F3_v10 | base | slurm | 80 | 26.8 | 399.7 | 0.928 | 0.072 | 0 |
| F2_d8t | N | gs09 | 100 | 26.6 | 22.7 | 0.932 | 0.068 | 0 |
| F2_d8t | base | gs09 | 80 | 44.3 | 460.8 | 0.931 | 0.069 | 0 |
| F2_d8t | base | slurm | 20 | 26.6 | 391.1 | 0.923 | 0.077 | 0 |
| REG_static | N | gs09 | 100 | 28.4 | 34.4 | 0.937 | 0.063 | 0 |
| REG_static | base | gs09 | 80 | 50.0 | 571.2 | 0.944 | 0.056 | 0 |
| REG_static | base | slurm | 20 | 29.1 | 484.1 | 0.917 | 0.083 | 0 |
Timing differs for the base arm on gs09: plan ms/query is 44-50 vs 26-29 for N and for base on Slurm (about +70%), and env step ms is about 460 vs 23 for N (about 400 on Slurm). The delay mix (dd=1 / dd=2 shares, no dd>=3) is the same in every arm x host. Success of base by host on F3: Slurm 0.537 (80 eps) vs gs09 0.550 (120 eps); F2: Slurm 0.650 (20) vs gs09 0.500 (80); no host effect is separable from task mix (shards differ in tasks).

## Deviations from the prereg
- Static regression: prereg says "standard 220-step cap"; base (call 3) and N both run with wallcap 1200 env steps; analyze2.py scores static success as ok and t_ok <= 220 (and reports uncapped). Does not change the comparison.
- Dynamic-set training weight: the prereg says "its own old mix + the dynamic set" with no weight; the dynamic set gets group weight 0.5 (g377's weight for its newest set), recorded here as a choice, no per-arm tuning.
- The train script is a copy with a per-row label mask (code/train_t2_e35.py; baselines/train_t2.py unchanged), needed because labels exist only at decision points while hist_fix needs the previous frame.
- The prereg's text "about 60k queries": measured counts come from out/collect_stats.md after collection.
- Smoke runs 1-5 used `--takeover 0,0` (teacher-driven); found and removed before the registered collection.

## Problems / what a fix round needs
- scripts/score.py cannot score this prereg (no predictions block, prereg.lock missing).
- gs09 GPU memory at launch: E-0032 servers gone; if they return while the chain runs the 8 clients + 4 teachers (about 7.5 GB per teacher GPU plus about 1.5 GB per client) may not fit.
- The chain takes several hours (collection, 8000-iteration training, 30 eval jobs); nothing waits for it in this call.

## Call 6 (finalize)
- 2026-12-13 · call 6: confirmed no rt_eval_e35 process on gs09 and 30 base jsons (22 gs09 + 8 Slurm); ran code/finalize2.sh (rc 0) -> verdict_record.json INCONCLUSIVE, verdict.json `none` (prereg has no predictions block / lock); filled Breakdown and timing; cleanup. Changed: results/{analyze.out,report_tables.md,breakdown.md,descriptive.json,metrics.json,outputs.jsonl,per_unit.jsonl,finalize.done,score.out,rawN,rawbase,logs,collect_stats.md}, results/logs/base_lanes (lane logs), verdict.json, this report.

## Cleanup (call 6)
Deleted: gs09 /SSD/dl_imp_vla/work/E-0035 (3.2 GB: out, basefull, code, code4), gs09 turbo_ft/{dagger_r1,dagger_r2,dagger_bcall_Sp,dagger_sp_para} (2.8 GB copies; sources remain on gs11), Slurm store work/E-0035 (24 MB). pi05feat_spatial.npz not present in the Slurm store, nothing to delete. Kept on purpose: gs09 turbo_ft/dagger_dyn35 (3.1 GB, collected dynamic set, ~5000 s of teacher labels, hash in results/logs/dyn_manifest.sha) and ckpt/t2_ours_E35_N.pt (47 MB) for any follow-up; delete at close via process/site_cleanup.sh.

## Cleanup (earlier calls)
Deleted: gs09 turbo_ft/dagger_dyn35_smoke and ckpt/t2_E35_smoke.pt (smoke leftovers). Kept on purpose: gs09 turbo_ft/dagger_r1, dagger_r2, dagger_bcall_Sp, dagger_sp_para, bcall_text_para.json, spatial_meta.npy (the chain's training reads them; stay until E-0035 closes), work/E-0035/{code,out} (the chain's files), smoke outputs under out/smoke*, results/smoke.

## Call 3 (base eval, Slurm)
- 2026-12-13 · call 3: BASE arm only (t2_ours_para_t.pt), 400 episodes on Slurm: F3 v10 tasks 0-9 x inits 0-19 (seed 8000+100*task, 20 eps per task), F2 d8t (init0 5, 10 eps/task, E-0034 stage-S seeds), static LIBERO-Spatial (init0 0, 10 eps/task). Flags identical to code/gen_jobs.py eval/reg (--d 2 --dauto 1 --dd_mix 0.07 --mode async --E 8 --nfe 4, wallcap 1200, trace 1). Smoke: results/smoke_base.md (F3 t0, 2 episodes, OK).
- Launch: `code/slurm_base_launch.sh full <work dir>` → 12 one-GPU jobs E-0035-basefull-s0..s11 (Slurm 1765501-1765512), 4 lanes (job k starts after job k-4, so at most 4 GPUs), each ≤4 h, balanced by estimated time; each job records its start/end line in jobs.jsonl. Raw per (family, task) json + log: /SSD/dl_imp_vla/work/E-0035/basefull/ (login: /data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/work/E-0035/basefull/).
- Status at the end of this call: wave 1 (s0-s3) running, s4-s11 pending on dependencies. Jobs skip a task whose json exists, so a timed-out job can be resubmitted from its shard file.
- To finish (after all 12 end): `python3 experiments/E-0035/code/slurm_base_finalize.py <work dir>/basefull experiments/E-0035/results/base` → results/base/per_unit.jsonl + summary.md (missing cells listed).
- Pairing note: base is run with --init0/--seed per whole task (20 eps in one process), so per-episode streams are seed+ep. N must be run with the same F3 call shape (task, eps 20, init0 0, seed 8000+100*task) to be paired exactly; call 2's gen_jobs.py eval mode (init0 5, 10 eps) differs from this for F3.
- Files created: experiments/E-0035/code/slurm_base_gen.py, slurm_base_run.sh, slurm_base_launch.sh, slurm_base_finalize.py; results/smoke_base.md, results/smoke_base_F3_t0.log; jobs.jsonl lines; this section. Nothing outside experiments/E-0035 changed, call 2 files untouched.
- Cleanup: deleted work/E-0035/basesmoke2 shards (smoke leftovers). Left: basefull work dir (jobs read/write it).
- Scratch (login scratchpad synthetic known-answer inputs) deleted; the known-answer outputs are kept in results/smoke/known_answer.

## Call 4 (base shards s4-s11 moved to gs09)
- 2026-12-13 · call 4: moved the 8 PENDING base shards (s4..s11) from Slurm to gs09 GPUs 6 and 7, 2 lanes per GPU, same per-job commands / flags / `--out` paths (/SSD/dl_imp_vla/work/E-0035/basefull/ on gs09), same eval script (copy of code/ in gs09 work/E-0035/code4, so call 2's code dir is untouched). Lanes (run ids, jobs.jsonl): E-0035-basefull-g6a3 (GPU 6, shards 4,8), g6b3 (GPU 6, 5,9), g7a3 (GPU 7, 6,10), g7b3 (GPU 7, 7,11). Log: gs09 /SSD/dl_imp_vla/work/E-0035/basefull/lane_<id>.log; each lane writes its end line to `<id>.end` next to it (gs09 cannot see the login jobs.jsonl), the PI/next call appends it. Then `scancel` of the 8 PENDING Slurm ids 1765505-1765512 (s0-s3, running, untouched).
- Status at end of call: s0-s3 running on Slurm; four gs09 lanes running (first jobs F3_v10_base_t4 etc. rendering and stepping; first episode ok). Not finished; all 12 shards are NOT done, so no merge was made (results/base/ is unchanged).
- Two failed launch attempts first (g6a/g6b/g7a/g7b, g6a2..g7b2; 25 s each, no output): robosuite's EGL check wants MUJOCO_EGL_DEVICE_ID in CUDA_VISIBLE_DEVICES while software EGL only has device 0.
- **Deviation from "identical"**: lanes run with CUDA_VISIBLE_DEVICES unset and the shard line's `--dev cuda:0` rewritten to `--dev cuda:6` / `cuda:7` (the only change; same GPU model). GPUs 4-7 on gs09 carry call 2's pi0.5 servers and clients as well (nvidia-smi shows ~12 GB used per GPU), so the lanes share GPUs 6/7 with them; wallcap-1200 runs are wall-clock based, so this extra load could change timing-dependent outcomes versus the Slurm shards. No check was made of this effect.
- To finish: when all four `.end` files exist on gs09 and Slurm s0-s3 are done: `bash experiments/E-0035/code/gs09_base_pull.sh` (copies the gs09 jsons into the login basefull dir; Slurm shards write there), then `python3 experiments/E-0035/code/slurm_base_finalize.py /data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/work/E-0035/basefull experiments/E-0035/results/base`. A lane skips tasks whose json exists, so a failed lane can be relaunched with the same script.
- Files created: code/gs09_base_lane.sh, code/gs09_base_pull.sh; jobs.jsonl lines; this section. gs09: work/E-0035/code4/ (copy of code), basefull/shard*.jobs and lane logs. Nothing outside experiments/E-0035 changed.
- Cleanup: removed the failed attempts' lane logs on gs09; left code4/ and basefull/ (running lanes read them).

## Call 5 (finalize, unfinished)
- 2026-12-13 05:1x · call 5: state found: N chain EXIT 0 (30 N jsons pulled to results/rawN, chain logs to results/logs); base 8 jsons (Slurm s0-s3) on login, 6 on gs09 at the start, 16 base jsons still unfinished: the four gs09 lanes (GPU 6/7) were slow (about 15-35 min per job). To finish in time I killed the four lane shells (by pid; their running python jobs F2 t0, F3 t9, REG t2, REG t5 continue alone) and launched 8 new lanes e0a..e3b on free gs09 GPUs 0-3 (code/gs09_base_lane5.sh, mkdir `.lock` per output, jobs.jsonl lines; GPUs 0-3 checked idle with nvidia-smi first). Same per-job command as the original lanes (copy code4, same flags, only --dev differs). Not done: complete base arm, finalize, verdict.
- To finish: when `ls /SSD/dl_imp_vla/work/E-0035/basefull/*.json | wc -l` on gs09 plus the 8 Slurm jsons reaches 30 (lanes e*.end files exist), run `bash experiments/E-0035/code/finalize2.sh` from the project root (use `python3`; the login has no /opt/conda). Any missing json after the lanes end: re-run once, then scored as failure by analyze2.py. Then fill "Breakdown and outputs" from results/breakdown.md and report_tables.md.
- Files changed: code/gs09_base_lane5.sh, code/breakdown2.py (new), code/finalize2.sh (adds the base pull, python3, breakdown2), results/probes/p1.md, results/collect_stats.md, results/rawN, results/logs, jobs.jsonl, this report. gs09: work/E-0035/code4/gs09_base_lane5.sh, `*.lock` dirs in basefull/.
- Deviation additions: base shards run on both Slurm (s0-s3) and gs09 (s4-s11, GPUs 0,1,2,3,6,7 shared with other loads); prereg rev 1 was not reviewed before data; dynamic weight 0.5; static scored at 220 steps (see above).
- Cleanup: removed the partial-copy scratch (results/rawbase_partial, breakdown_partial.md). Left on purpose: gs09 work/E-0035 (running lanes), basefull locks, turbo_ft sets and N checkpoint (audit / D-019 cleanup after the verdict).

## Audit answers
- Audit 1 finding 1 (registration): answered — revision 1 is the git-committed prereg.md (8d52711, 02:08) before any registered data (02:45 / 03:02); registration_provenance.md; audit_2 pass.
- Audit 1/2 nonblocking (budget): accepted — base arm used at least 14.9 GPU-h, above the 12 GPU-h cap; no within-budget claim.
- Audit 1/2 nonblocking (evaluator paths): accepted — attribution restricted to the observed gs09 / Slurm paths; one smoke seed (F3 t0 init 0) differs between them.

## Against published work
- TurboVLA v3 (97.6% LIBERO avg, 97.0% clean Spatial; 31.2 ms RTX 4090): not comparable (perturbed dynamic tasks, deadline; no matched hardware).

## Merge note (PI, 2026-12-18)
- The gs09 line had closed this as superseded because code and results were only on gsai-login-2. They are here and complete; the verdict above (INCONCLUSIVE, hold) stands. The F3 v10 panel stops moving after release (G-10), so its estimand does not answer D2. Head N was also an arm of the gs09 E-0038.
