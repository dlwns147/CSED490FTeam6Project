status: infeasible        # running | smoke_pending | ready | done | failed | infeasible | blocked

# Report E-0028 — open-loop first-chunk comparison (teacher vs BCall, 30 Robot-init cells x 2 poses x 3 seeds)

## Milestones
- [x] code written: code/rt_eval_fc.py (copy of rt_gate/rt_eval_exp.py + `--firstchunk` hook, line 473), code/fc_query.py, code/serve_pi05_seed.py, code/run_cells.py, code/rt_run_fc.sh, code/full.sh, code/launch.sh, code/finalize.py, code/finalize.sh, code/test_finalize.py, code/smoke.sh
- [x] sanity test (results/smoke/smoke.md): (a) replay PASS, (c) synthetic offset PASS, (d) isolation PASS, **(b) teacher nominal heading FAIL on the 2 smoke cells** (0.312 rad mean |error| vs < 0.05; cell 270 ~0.6 rad, cell 291 0.02-0.04)
- [x] smoke through the production scorer (2 cells + 1 synthetic cell; per_unit.jsonl, metrics.json written; score.py: verdict none, problems [], checks [] — the prereg has no win/kill rows). Code hash `51ecad40ab97a2de3a20e42e12592788c6f066e363265395079e2e54feaaaff0`
- [ ] full run launched (not yet: waits for the pre-launch check; `bash experiments/E-0028/code/launch.sh`)
- [ ] done

## Against published work
Not applicable (no published first-chunk numbers for these cells).

## Calls
- 2026-12-12 · exec_1 · wrote the code above, served the teacher on gs09 GPU 6 (3 attempts, jobs.jsonl), ran the smoke on GPU 7, wrote results/smoke/*, launch.sh, finalize.sh. Files changed outside experiments/E-0028: none. Nothing was launched on the Pi.

## What the smoke showed (facts, 2 cells; not a result)
- Teacher weights load on gs09 (7473096344-byte model.safetensors); the 'Missing key ... language_model.embed_tokens.weight' warning appears here too. Teacher first actions on nominal cell 270 are (0.49, 0.44, 0.06), on 291 (-0.05, 0.22, -0.01): LIBERO-scale, in the same direction family as the student's, not garbage. The synthetic drive (+0.131 m x) moves both models' first chunk toward the +x-offset side (teacher +0.65 rad signed, student +0.65).
- Cell 270 nominal start: both models head ~0.6-0.7 rad away from the straight hand->bowl direction (the bowl is at dy=+0.25, dx=+0.09 from the hand; both first move mostly +x with z up). If the full run shows this on most cells, sanity (b) fails as registered (prereg: "the run is voided"); finalize.py then sets `void: true` in metrics.json and still writes finalize.done so the PI decides.
- Reruns of the same cells on the same code are bit-identical (student and teacher), so the 3 "noise seeds" are reproducible draws.

## Breakdown and outputs
Smoke only: results/smoke/metrics.json (teacher perturbed -0.300, BCall perturbed -0.260, agreement 0.5, n=2 cells). Per-cell, per-seed, per-model first-8 chunks and heading records are in results/smoke/outputs.jsonl (full 16-step chunks in results/smoke/cells/*.json). Full-run breakdown (per base task / task, nominal vs perturbed, delayed window plan[2:10], saturation) is produced by finalize.sh.

## Deviations from the prereg
- Registered replay tolerance 1e-5 cannot be checked: the E-0024 traces store actions rounded to 4 decimals; used 5e-5 (exact after rounding). Replay compares the student's plan[2:10] (what the d=2 async rollout executes) to the rollout; E-0024 gs09 records exist only for cell 270 (smoke) and gs11 legacy records for a few cells (informational, 1.7e-4 cross-site); other cells have no recorded factual command, so (a) is checked on the cells that have one and noted for the rest.
- The prereg does not define the heading axis, target or sign; fixed in code/fc_query.py (header) and results/smoke/manifest.md. Primary window = plan[0:8] (no delay); plan[2:10] reported as secondary.
- "Task-clustered bootstrap" clusters by base task (instruction text before ' view ').
- Synthetic offset (c) is made by driving the hand +0.1 m with OSC after reset on held-out task 271 (0.131 m reached in 11 steps), not by a reset-time pose edit.
- Teacher served from code/serve_pi05_seed.py (copy of baselines/serve_pi05.pre_vel.py + per-request seed; feature endpoint made optional because pi05feat_spatial.npz is absent on gs09). Same weights, same pre/post processors.

## Problems / what a fix round needs
- Sanity (b) already failed on the 2 smoke cells; whether the full run is void depends on the other 28 cells. If the PI wants the heading defined relative to a different target (e.g. the grasp point above the bowl, or a 3-D heading), that is a change to fc_query.py and a re-smoke; the raw chunks are saved so finalize.py can recompute headings without re-running the models.

## Cleanup
- Deleted: gs09 results/smoke_old (first smoke cells, bit-identical to the rerun), local scratchpad copies; teacher server E-0028-teacher-server3 killed (pid 9564). No __pycache__ left in code/.
- Left on purpose: results/smoke/ (cells, logs, outputs), teacher-server logs on gs09 only (experiments/E-0028/results/logs there; evidence of the 2 failed launches), code synced on gs09 under experiments/E-0028/code (launch.sh re-syncs it).

## PI disposition (2026-12-12): abandoned
- Revision 1 (model-relative waypoint reference) failed Codex review_1 with five blocking issues (experiments/E-0028/review_1.md). The decisive one: an open-loop first chunk has no target-independent reference — with the model's own nominal endpoint as reference, nominal travel distance alone flips WIN / KILL (two accurate policies score +0.177 rad); with a geometric target (r0) a curved approach voids the run (smoke 0.31 rad). The only fix that keeps the decision rows needs an independently justified common approach reference, which this design cannot supply without rollouts; the narrower fix (deviation from own endpoint) changes no claim. Per PROCESS "redesign, not fallback branches", E-0028 is abandoned; the C-0043 / C-0037 question stays with E-0027 (closed-loop teacher on matched nominal / perturbed starts), which needs no heading reference.
- Resources released: gs09 GPUs 6-7. Kept: code/, results/smoke/ (cited), prereg r0 (prereg.r1.md + lock), revision draft prereg.md + review_1.md.
