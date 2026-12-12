# E-0032 smoke manifest (call 5, partial: analysis side only; sim side not re-smoked)
Code hash (find code -type f | sort | xargs sha256sum | sha256sum, inside experiments/E-0032): 2ebadc3a6cb39bf5 (chain2.py running; files can change later and then this hash is stale)
prereg has no predictions block: scripts/score.py has no win/kill rows; the registered rules are computed by code/analyze.py (below).

| registered quantity / rule | computed at | scorer | units, split | smoke rows carrying it |
|---|---|---|---|---|
| paired diff C-base, R-base, R-C (pp), task-cluster bootstrap 20k seed 20261201, 2-sided 95% percentile, inclusive | code/analyze.py:30 (boot), :39-41 | analyze.py | 105 Plus L10 cells (primary), 1 ep each, cluster = 10 tasks | results/smoke/smoke_analyze.md cases A,B,C,F |
| missing pair -> cell dropped for all arms and counted (after one re-run, chain2.py eval step) | analyze.py:28; chain2.py (rerun block) | analyze.py | Plus cells | case D (5 cells dropped, 100 used) |
| GO (best arm diff >= +8 pp and lo > 0) | analyze.py:42-44 | analyze.py | primary | case A (GO), C (point 9.5 >= 8, lo = 0 -> not GO) |
| FUTILE (both upper bounds < +5) | analyze.py:45 | analyze.py | primary | case B |
| INCONCLUSIVE otherwise; tie -> C | analyze.py:42,46 | analyze.py | primary | cases C, F |
| arm absent entirely | analyze.py:28 (present empty) -> no decision key | analyze.py | | case E (no decision emitted) |
| secondary std 10x20, descriptive | analyze.py:54 | analyze.py | 10 tasks x 20 | not in synthetic smoke (rows exist in real base eval) |
| mechanism: no-lift failures, closes/ep, lifted-not-completed, per arm x task | analyze.py:15 (lift_info, 2 cm / 40 steps), :63-69 | analyze.py | both panels | case A mechanism sums |
| discordant cells | analyze.py:71 | analyze.py | primary | not asserted |
| recovery trigger (first close with no >2 cm rise in 40 steps; rewind 20) | code/recover_plan.py:10 | recover_plan.py | failed pool episodes | NOT re-smoked this call (call 2 smoke had no failure) |
| matched teacher compute, sets C and R | code/build_sets.py:25-38 | build_sets.py | pool + recovery | NOT smoked (needs pool) |

Launch commands: code/chain2.py (kit helper E-0032/chain2) -> pool_sl.sh / pool.sh / run_det.sh / train_arm.sh / gen_jobs.py eval (as chain.py, see its source). Configuration read: results/all.jobs, code/eval_plus_ids.txt, code/train_plus_ids.txt, Slurm/gs09 ckpt/t2_l10_dagger3bcall.pt, task_classification.json (LIBERO-Plus).
