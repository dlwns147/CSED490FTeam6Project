**What changed.** The low score on perturbed-start cells is now organised into a clear set of competing explanations split into "what goes wrong before the robot first lifts an object" and "what goes wrong after it lifts one", and we found that most failures happen after a lift.

**Question.** Why is the perturbed-initial-robot-pose family the weakest on the board (20 of 30 placements, versus 22 of 30 on the paraphrased-command family, one run per cell), and is that ranking even stable?

**Result.** We will label each saved failure trace by the first thing that went wrong — never lifted, lifted the wrong object, lifted the intended object then dropped it in carry, released it too early, held it stuck away from the goal, or still held it heading for the goal when time ran out — and also check whether a valid placement was simply scored as a failure. This costs no accelerator time if the recordings were saved; if they were not, it needs re-running the 30 board cells with extra logging (up to about twelve board-hours on the single Pi, which runs one job at a time).

**Why we think so.** This is reasoning over existing board logs, not a tested result. At least five of the ten perturbed-start failures followed some lift. We do not yet know which object was lifted or whether it was still held at the deadline.

**What would prove it wrong.** If most failures turn out to have never lifted anything, or if the same scenes fail at the same stage from the normal start too, the "perturbed start causes the loss" story is wrong.

**Disagreements.** One model emphasised the before-lift reach errors; the other emphasised the after-lift carry and release errors, including a stall in goal-directed transport. Both are kept.

**Next.** Run the no-accelerator trace screen, then a frozen-policy continuation from the exact cutoff to tell "ran out of time" apart from "stuck short of the goal"; the paired normal-versus-perturbed simulation (about four to six accelerator-hours) and the board repeat (up to twelve board-hours) are already queued.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._
