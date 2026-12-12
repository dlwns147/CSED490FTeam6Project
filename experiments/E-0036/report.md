status: ready        # smoke passed on code hash 7d44d8757ad134dd806aceaf4f81eb9f04e5d5e5cd114592d0402b8065040d1f; full run NOT started (brief)

# Report E-0036

## Milestones
- [x] code written: `code/rt_eval_e36.py` (copy of E-0035's `rt_eval_e35.py` + `--rc`, `--actlog`, per-decision / release logging), `gen_jobs.py`, `pool.sh`, `run_job.sh`, `run_all.sh`, `launch.sh`, `finalize.sh`, `sync.sh`, `smoke.sh`, `analyze.py`, `decision_cases.py`
- [x] sanity test: static task 0, 5 cells, E8 vs RC max abs action diff 0.0 (E8 vs E8 replicate also 0.0). Caveat: RC's rule fired in 4 of 5 cells at the last decision before success, so the identity there is because the episode ended first (see smoke.md)
- [x] smoke through the production scorer: F3 v10 task 0 inits 0-1 x both arms (E8 1/2, RC 1/2) + static 5 cells x both arms; `score.py --results results/smoke`: win and kill rows have values; only `problems` entry is `prereg.lock missing` (prereg not locked yet)
- [ ] full run launched (not started: brief says stop after smoke)
- [ ] done

## Launch (for the pre-launch check)
`bash experiments/E-0036/code/launch.sh` from the project root: syncs code to gs09 `/SSD/dl_imp_vla/work/E-0036/code`, appends the `E-0036-full` lines to jobs.jsonl, starts `run_all.sh` detached (log `/SSD/dl_imp_vla/work/E-0036/out/full.log`, own START/EXIT stamps; outputs `/SSD/dl_imp_vla/work/E-0036/out/full/*.json`). 160 runs = (F3 10 tasks x 4 chunks of 5 inits, F2 10 x 2, static 10 x 2) x 2 arms; the two arms of a chunk are consecutive on the same worker (same GPU, same seed/init0, order alternating); 8 workers = GPUs 0-3 x 2 (20 runs each); the pool is run twice (second pass fills only missing outputs). Then `bash experiments/E-0036/code/finalize.sh` (pulls the 160 jsons, builds per_unit.jsonl / outputs.jsonl / breakdown.md / verdict_record.json, writes `results/finalize.done`; refuses if the chain has no EXIT line or fewer than 160 files). Then `python scripts/score.py experiments/E-0036 --out experiments/E-0036/verdict.json`.
Time estimate: smoke ran 5 runs in 57 s; F3 episodes that fail run the full 1200 steps (~150-250 s each); expected wall ~1-2 h, within the prereg budget. No timing measured for the full grid.

## Rule as implemented (what RC does)
At each plan arrival (async loop), if the gripper command is closed and the new plan's gripper channel (index 6, `<= 0` = open) first flips to open at index k with k > E+d-1 (the index E8 would not execute with this decision's delay d; d = 1 in ~93% of decisions, so k > 8), the next decision is requested at plan index k (`req = max(E8 request, min(k, H-2))`), so the plan runs through index k (the next plan lands 1-2 steps later). Otherwise nothing changes. Releases already inside the E8 prefix are not touched. Choice not fixed by the prereg text: the trigger uses k > E+d-1 rather than literally k > 8 (identical when d = 1).

## Calls
- 2026-12-13 · call 1: copied the runner, implemented RC and the logging, wrote job generator / pool / launch / finalize / analyze, ran sanity + smoke on gs09 GPUs 0-3 (run id E-0036-smoke), decision cases · files: all under `experiments/E-0036/` (`code/`, `results/smoke/`, `jobs.jsonl`, `report.md`). Nothing outside `experiments/E-0036/` changed; no E-0035 file edited. On gs09: `/SSD/dl_imp_vla/work/E-0036/{code,out}` created.

## Breakdown and outputs (smoke only; 2 F3 cells, not evidence on the question)
F3 task 0 inits 0-1 (results/smoke/breakdown.md):
| arm | success | failure phase (grasp/carry/place) | decisions/ep | open beyond E8 prefix / ep | extended / ep | mean exec prefix | releases/ep |
|--|--|--|--|--|--|--|--|
| E8 | 1/2 | 0/0/1 | 97.5 | 7.0 | 0 | 9.08 | 19.0 |
| RC | 1/2 | 0/0/1 | 87.0 | 5.5 | 5.5 | 9.27 | 14.5 |
Examples (outputs.jsonl): F3 t0 i0 E8 success at t=361 after 3 releases (t=81 idx 1, 225 idx 1, 331 idx 3); RC success at t=227, first release t=82 at plan index 10 (extended decision at t_plan=72, predicted open index 10). F3 t0 i1: both arms fail at the 1200-step cap with 28-35 release events (the gripper repeatedly opens and closes while holding; target-receptacle xy offset at release 0.06-0.13 m); E8 offset at release stays 0.133 from t=544 on, RC 0.088 from t=490 on. Static: all 10 episodes succeed at t=73-78 in both arms.
Observation about the signal (fact): in F3 t0 i1 many releases occur at plan index 1-4 in both arms (open commands inside the E8 prefix), which the rule does not change.

## Deviations from the prereg
- Trigger uses k > E+d-1 (see above). Failure-phase labels and the 0.08 m "off-target" threshold in breakdown.md are mine (descriptive only, not in the registered test).
- Static cap: `--wallcap 220` as in the Units line; E-0035's static runs used 1200.
- Chunking: 5 inits per run (both arms consecutive on one worker) rather than one process per cell; pairing is by (task, init) with identical seed / init0.
- The code base is `rt_eval_e35.py` as instructed (E-0035's evaluation shards ran `rt_eval_e35c.py`, which differs only by the `--lab_dec` teacher-label option, unused here).

## Problems / what a fix round needs
- `prereg.lock` is missing (prereg not locked yet): score.py reports `invalid` until it exists.
- Sanity limitation above: no cell where RC changes the stream is compared against E8 beyond the F3 smoke (which differs, by design); the prereg's literal sanity (identity when no open beyond 8) is checked on 1 cell for certain and on 4 cells only through episode end.
- Not smoked: F2 d8t (same code path as E-0035's eval).
- `finalize.sh` and `launch.sh` were not executed (launch by design; finalize needs the full run).

## Cleanup
- Deleted: `experiments/E-0036/code/__pycache__` (created by running decision_cases.py).
- Left on purpose: `results/smoke/raw/` (5 run jsons + logs, ~0.9 MB, cited by smoke.md), `results/smoke/rawn/` (4 of them under production names, input of the smoke build); gs09 `/SSD/dl_imp_vla/work/E-0036/{code,out/smoke}` (small; code is what launch.sh syncs; remove with the experiment close per D-019).
- No background processes left (smoke ended with EXIT 0; no helpers started).

- 2026-12-13 call p1 (probe): F3 v10 tasks 0-9 x inits 40-43, E8 vs RC, gs09 GPUs 0-3 (run E-0036-p1b; E-0036-p1 failed on an unsynced code dir). Result: results/probes/p1.md (E8 20/40, RC 19/40). Files added: code/gen_probe_p1.py, code/probe_p1.sh, code/probe_p1_analyze.py, results/probes/{p1.md,p1_tables.md,p1raw/,p1_build/}, jobs.jsonl lines. report.md status line not changed.

## PI decision (2026-12-13 05:15): prereg dropped before lock
Probe p1 (40 development cells, inits 40-43) removes the premise: E8 does not postpone releases into a stall; both arms release about 16-18 times per episode, and only about a third of releases land within 8 cm of the receptacle. RC fired 147 times in 32 episodes and changed success 0.500 -> 0.475 (discordance 0.075). Every failure is in the place phase with the object released off-target (RC releases: median |across| 3.6 cm, along offsets 5-15 cm with a per-task sign). A registered run would test a mechanism the probe already shows absent; the measured off-target release is the input for batch 10 K1 (tracking-lag account). No registered run; nothing scored; cleanup of gs09 work/E-0036 by the next E-0036-touching call or site cleanup.
