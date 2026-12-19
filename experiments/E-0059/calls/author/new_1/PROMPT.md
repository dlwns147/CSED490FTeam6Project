# Amend your registration of E-0059 for the final run

You wrote `new_1/prereg_current.md` (not locked yet). The plan now in force is `new_1/plan.md`; the user's latest words are in `new_1/user_words.md`. New records: `new_1/results/p5.md` to `p8.md`, `new_1/results/panel210_manifest.json`, readings in `new_1/readings/`. The final result is due: give one complete, runnable registration, shorter than the current one wherever a sentence does not change what is run, scored or decided.

Change, and nothing beyond what these need:
1. Primary score: completed tasks per minute of robot time; a success is charged its time including waits, a failure 60 s; robot ticks of 50 ms from the first observation after the ten settling waits. Statistic: ratio ours / rival with equal weight per family, and the two one-stage paired cluster bootstraps as registered (base task, family). Win: both lower bounds above 1.
2. Safeguard: success within 280 executed actions. State the rule that makes the win fail when our success is lower; say plainly what 70 pairs can and cannot show about it (p6, p8: the chance to prove +10 points is about 40%).
3. Beside them, never deciding: the whole curve of success against robot time from 5 to 60 s, and the ratio when a failure is charged its own end instead of 60 s (archived pairs: 2.62 [2.09, 3.34] at 60 s, 4.09 [3.60, 4.69] at own end), so a reader sees how much the 60 s matters.
4. Panel: 70 pairs, one per family and base task, taken from `panel210` by a fixed rule without looking at outcomes; five blocks of 14, at most 4 h each, 9 board-hours planned, 12 at most. The remaining 140 stay sealed.
5. Simulation screen `dev70` first, at most 12 GPU-hours: opens the board run when the ratio is above 1 and success is not more than 5 points lower.
6. Harness `code/rt_eval_p8v2.py`, server `code/pi_policy_server_p7.py`, episodes run to success or 280 actions; noise seed from `noise_rule.py`; the 530-row head file; clock governor as found (ondemand), logged; every picture drawn.
7. The broken-block rule of p8 part 5, blind to scores.
8. Scope said openly: the starts are new as cells, but p7's counts of reused layouts and instructions hold; scenes are at rest, so a win says "does more work per minute on the Pi", not "reacts better to motion"; time per success was chosen as the score after seeing the archived pairs.
9. Remove what no longer applies (the 14-second score, the choice among panel sizes, open probes that have been run). Update the predictions block, the decision table, the analyzer's name and the list of analyzer changes it needs, with fixtures.

Answer with the complete amended registration in one fenced block, in the form of `templates/prereg.md`, then at most ten lines on what you changed beyond the list.
