# E-0036 smoke (call 1, 2026-12-13)

Code hash (`cd experiments/E-0036 && find code -type f | sort | xargs sha256sum | sha256sum`): `7d44d8757ad134dd806aceaf4f81eb9f04e5d5e5cd114592d0402b8065040d1f`
Smoke run: `E-0036-smoke` (gs09 dlimp GPUs 0-3, `code/smoke.sh`, 57 s, EXIT 0). Raw jsons/logs: `results/smoke/raw/`; renamed to the production file names in `results/smoke/rawn/`, built with `analyze.py build` (same code as finalize.sh).

## Sanity test (static LIBERO-Spatial task 0, inits 0-4, seed 8000, wallcap 220; full executed action logs)
| comparison | expected | actual | tolerance |
|--|--|--|--|
| E8 vs RC, max abs diff over all executed actions, 5 cells | 0 | 0.0 (all 5 cells; stream lengths 77/77/78/73/73 equal) | 0 |
| E8 vs E8 replicate (determinism control) | 0 | 0.0 (5 cells) | 0 |

Caveat (fact): RC's extension rule did fire in 4 of 5 static cells (`extended` = 1 at t_plan 72 / 72 / 64 / 64; predicted open at index 10 / 12 / 11 / 13, i.e. beyond index 8). It fired in the last decision before success, and the episode ended inside the extended prefix, so the executed streams did not diverge. The prereg's sanity condition ("no predicted open beyond index 8") is therefore met by only 1 of the 5 cells (cell 1: open at index 7); the other 4 show identity because the episode ended first. A sanity on cells where RC changes the stream is the F3 smoke below (streams differ there, as intended).

## F3 v10 smoke (task 0, inits 0-1, seed 8000, both arms; production scorer)
`python scripts/score.py experiments/E-0036 --results results/smoke`: win and kill rows show a value (0.0, CI [0,0], n 2 per arm, paired); `problems`: only `prereg.lock missing or not the sha256 of prereg.md` (the prereg is not locked yet; it is not a code problem). `ran_on` problem fixed (rows now carry `ran_on: sim`).
Per cell: E8 init0 success (t=361), init1 fail (t=1200); RC init0 success (t=227), init1 fail (t=1200). Both arms 1/2.
Release-event readout (results/smoke/breakdown.md, outputs.jsonl): E8 38 releases (19/ep) in 2 episodes, RC 29 (14.5/ep); decisions whose predicted open was beyond the E8 prefix: E8 7.0/ep, RC 5.5/ep; RC extended 5.5 decisions/ep; mean executed prefix 9.08 (E8) vs 9.27 (RC). RC init0: the first release at t=82 sat at plan index 10 (E8 released at index 1 of the next plan at t=81).

## Known-answer contrast (`code/decision_cases.py`, `results/smoke/cases.json`)
Synthetic units, E8 0.50 -> RC 0.65 on 200 F3 units (static equal): registered difference +0.15, bootstrap CI [0.15, 0.15] -> WIN (sign and size as the prereg's formula predicts: RC - E8 = +0.15).

## Decision cases through `analyze.decide` (the function behind verdict_record.json)
| case | expected | actual |
|--|--|--|
| known answer +0.15, static equal | WIN | WIN |
| RC = E8 | KILL | KILL |
| task-heterogeneous gain (point +0.055, CI [-0.05, 0.16]) | INCONCLUSIVE | INCONCLUSIVE |
| +0.15 on F3 but static RC - E8 = -0.40 (lower bound below -5 pp) | INCONCLUSIVE | INCONCLUSIVE |
| F3 RC arm missing | INCOMPLETE (no decision) | INCOMPLETE |
| RC task 9 missing (partial arm, 180 pairs) | INCOMPLETE | INCOMPLETE |
| static arms missing | INCOMPLETE | INCOMPLETE |
Not covered by a case: the boundary "point >= +0.10 but lower bound <= 0" (the rule is coded as `diff >= 0.10 and lo > 0 and static_lo > -0.05`).

## Not run in smoke
F2 d8t (no smoke cell; same code path, `--f2 8,8 --tstar 26`, as in E-0035's eval). The full-run job list was checked by generation only (160 runs, 20 per worker; see report).
