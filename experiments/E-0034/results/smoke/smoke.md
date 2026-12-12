# E-0034 smoke (code hash ccbe8a35ceccffd19a12af880bfdffcc366fbf459bbe281290f278121ce99d3a)
Run: gs09 dlimp, run id E-0034-smoke, job list 6 jobs (task 0, 1 episode, init 5, seed 8000; F2 d8t / F3 v10 x OURS / TV / PI0), EXIT 0, 138 s incl. server start. Raw: results/smoke/raw/*.json, *.log.

## Sanity (runner behaviour the prereg needs)
| check | expected | actual | tolerance |
|---|---|---|---|
| episode not cut at 280 actions (holds + actions both count env steps) | F3 OURS failure runs to t = 1200 | t = 1200 (1 hold, 150 inferences) | exact |
| t_ok in env steps incl. holds | TV t_ok >> actions: F2 TV 244 steps with 168 holds | t_ok = 244, holds = 168 | exact |
| success not stopping an arm early: all arms can reach 20 s (400) / 30 s (600) / none | OURS F2 t_ok = 471 (23.6 s): counts for 30 s, not 20 s | analyze: OURS 20 s 0%, 30 s 100% | exact |
| F2 teleport fires at t* = 26 | fired = True in all three F2 arms | True / True / True | exact |
| TV chunk 12 / sync | TV holds ~ 12 inferences x 12-14 hold steps | F2 TV 168 holds, 7 inferences; F3 TV 150 holds, 6 | -

## Production scorer
`python scripts/score.py experiments/E-0034 --results results/smoke` -> verdict none, problems: "no ```predictions block with rows in prereg.md". The locked prereg has no predictions block (it cannot be edited), so score.py has no win / kill rows to evaluate; lock_ok = true. The prereg's stage-S rule is applied by code/analyze.py (results/<dir>/stageS.json, stageS.md). per_unit.jsonl in the score.py format is written (metrics success_20s / success_30s / success_none, group `FAM_setting|ARM`, `by` family / setting / arm / task).

## Known-answer contrast (code/test_analyze.py, synthetic per-job jsons through the same analyze.py finalize.sh uses; results/smoke/decision_cases.txt)
Case "deadline": OURS succeeds in all 100 seeds at t_ok = 300 (15 s), TV in all 100 at t_ok = 500 (25 s). Registered difference OURS - TV: expected +100 pp at 20 s, 0 at 30 s, 0 with no deadline. Actual: 1.0 / 0.0 / 0.0.

## Decision cases (expected vs actual)
| case | construction | expected | actual |
|---|---|---|---|
| go | F2 OURS 80% vs TV 50% (+30 pp), F3 equal | GO | GO |
| futile | both tasks 0 pp | FUTILE | FUTILE |
| inconc | F2 +10 pp, F3 0 | INCONCLUSIVE | INCONCLUSIVE |
| deadline | see above | GO | GO |
| missing seed | one PI0 seed absent (F2, task 0, ep 3) | dropped in all three arms, counted; n = 99 each | n = 99 each, dropped [(0,3)], GO |
| missing arm | all TV episodes of F2 absent | no decision from one task: INCOMPLETE | INCOMPLETE (rule would give GO on F3 only) |
Production-unit smoke through analyze.py: results/smoke/stageS.md (1 pair per task; its "FUTILE" is a 1-seed artifact, not a result).
