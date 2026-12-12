# E-0033 smoke (code hash `find code -type f | sort | xargs sha256sum | sha256sum` = c50bf84074e8630dcf43d438580c2026aa92a9406db7793cc8a4267b02ee31bb; runner rt_eval_e33.py sha256 prefix 6c46a27764569346, unchanged since the final smoke run; analyze.py got `ran_on` after it, finalize/launch/run_screen scripts were written after it)

## Sanity test (new flags are inert)
Unmodified E-0031 runner (rt_gate/rt_eval_exp31.py) vs the E-0033 runner, same F1-style arguments without any E-0033 flag (`--policy sp --ckpt t2_ours_dagger3bcall.pt --suite libero_spatial --task 0 --eps 2 --seed 7000 --belt rand --v 15 --amp 10 --rel 0.03 --d 2 --dauto 1 --dd_mix 0.07 --mode async`), 2 episodes.
Expected: identical ok, t_ok, t_lift, t, acts, holds, ninf, dmin, dd; tolerance 0. Actual: identical in both episodes (ep0 ok, t=230; ep1 fail, t=281). Files: results/smoke/sanity/orig_F1_L0.json vs results/smoke/raw/F1_v15_L0_t0.json.

## Production-scored units
16 jobs (F1 15 cm/s, F2 5-10 cm, F3 10 cm/s receptacle, F4 switch x L0/L1/L2/SAT), task 0, 2 episodes each, through gen_jobs.py + pool.sh + analyze.py: results/smoke/per_unit.jsonl (32 lines, `by` = family, setting, arm, task), outputs.jsonl, metrics.json, selection.md, mechanism.md; raw job files results/smoke/raw/. All 16 exit 0 (no Traceback).
Check of the F4 success predicate against the env's own success on the ORIGINAL target (`geom_orig` vs env `is_success`): 8 / 8 episodes agree (1 success, 7 failures). The first predicate (gripper open, z < basket + 6 cm) disagreed on that success and was replaced (contain region z < basket + 20 cm); a second fix added "lifted >= 3 cm since the switch" after an episode where the switched object could count without being moved.
Checks that the new flags act: F2 fired in 8/8 episodes (t_ev 30-ish, 5-10 cm); F4 switch happened in 8/8 (steps 16-53); F3 receptacle displacement visible (`disp_rec`); L2 arm: first version (time-aligned plans) never moved the arm (24-step delay > 16-step chunk; episodes ran to the 6000-step cap, 0 successes); fixed with `--from_start 1` (see report "Deviations").

## score.py
`python scripts/score.py experiments/E-0033 --results results/smoke` -> results/smoke/score_out.txt: `problems: ["no ```predictions block with rows in prereg.md"]`, verdict none. The prereg (locked, not editable) is a selection rule with no predictions block, so score.py cannot give a value for any row; the selection rule is applied by code/analyze.py instead. All other problems (ran_on) are cleared.

## Known-answer contrast and decision cases (synthetic rows, code/test_analyze.py; full list in results/smoke/decision_cases.md; 8 / 8 pass)
- A: L0 = 100%, L2 = 50% (tasks 5-9 succeed) -> registered difference L0 - L2 = +0.50, expected sensitive: actual +0.500 [0.200, 0.800], sensitive True; L0 - SAT with SAT = 20% -> +0.800 as computed.
- B: gap exactly 20 pp: diff +0.200, lower bound 0.000 -> not sensitive (rule needs lower bound > 0).
- C: L0 = 30%, gap +30 pp -> not sensitive (L0 < 40%).
- D: L2 arm missing -> no L0 - L2 entry, no decision, E-0034 None.
- E1-E3: two sensitive cells (gaps 0.6 and 0.4): pi0.5 reference +15 pp above L0 on the first -> E-0034 = the second; reference within 10 pp -> the larger gap; no reference -> larger gap with `pi05_reference_available: false`.
- F: none sensitive -> E-0034 None.
These ran through analyze.py, which is the only scorer here; finalize.sh (pull + analyze + finalize.done) could not be run before the screen ends, because it checks the run's EXIT line.
