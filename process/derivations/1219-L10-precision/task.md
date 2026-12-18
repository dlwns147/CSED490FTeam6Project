# Derivation task: can the E-0057 comparison be made decisive?
- Plan step: 1219-0422-D1 S1
- Framing source: codex process/plans/1219-0422-D1/referee.md: "Using existing E-0057 development pairs only, compute infinite-within-task task-resampling error quantiles and sensitivity to noisy task means, within-task variance estimation and leave-one-task-out results."
- Goal served: D1. Not a charter math deliverable: the result is a design decision for one registered comparison.

## Question
Two fixed checkpoints are compared on ten tasks by paired success. The registered interval resamples tasks and then units within tasks. Is there a number of units per task at which the smallest true difference seen in 80% of panels falls below 13 points (seven-family average, perturbed) and below 10 points (clean episodes, lower one-sided 95% bound at true equality)? Give it for infinitely many units per task, and for finite panels.

Two plausible answers and the action each warrants (from the plan):
- Both the limit and a feasible finite panel are robustly below 13 and 10, and a decision rule exists that tells a worthwhile gain from equality and from concentrated harm: the panel is registered and locked (S2).
- One of them is not, or the development data cannot settle it, or no such rule exists: the checkpoint is not promoted and a new plan is made.

## What the answer must separate
- The true spread of the paired difference between tasks, from the spread of ten observed task means that each rest on 14 perturbed or 4 clean pairs.
- The error of the estimate itself, from the width of the interval the registered bootstrap would print for the same panel.
- What holds for any data, from what rests on these development numbers; how uncertain the estimated spread is with ten tasks.
- Leave-one-task-out, tasks 3 and 8 by name.

## The rule
The earlier plan (facts/plan_1219-0231-D1.md) and the prereg (facts/prereg.md) disagree on family intervals, on the clean condition (a loss of at most 5 points; against a point estimate of at least 0 with a lower bound above -10) and on the +8 point threshold. Derive how often each passes at true equality, under a Camera-only gain of 27 points, under a gain of 8 points in every family, and under the observed loss on task 8, and state one reconciled rule or say that none exists. The inference stays on tasks as a sample: a version with the ten tasks held fixed is for information only.

You cannot run code. Give closed forms with the numbers put in by hand, and name exactly which quantities a 20,000-draw check (seed 20261201) must reproduce and within what error.
Facts: facts/p2.md (per-task and per-family tables), facts/prereg.md, facts/reading_p2.md, facts/plan_1219-0231-D1.md. The sealed units are 208 perturbed (21 per task, 19 in task 7; 3 per task and family) and 100 clean (10 per task); no episode of them has been run.
