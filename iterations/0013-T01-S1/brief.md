**What changed.** We turned the low score for perturbed arm starts into two tests, one for the cause and one for whether the board ranking repeats.

**Question.** Does changing the arm’s starting pose cause the placement losses, and does the deployed policy consistently perform worse on these scenes than on the Language family?

**Result.** The deployed policy completed 20 of 30 placements with perturbed starts, compared with 22 of 30 Language placements in the same board evaluation, with one run per cell. Compare nominal and perturbed starts in identical simulated scenes and record the opening commands, actual gripper motion, and which object lifts.

**Why we think so.** This design is based on reasoning and existing logs. At least five of the ten perturbed-start board failures followed some lift. We don’t know yet which objects lifted or where those failures began. The cheapest check is to inspect the saved traces.

**What would prove it wrong.** A precise, small pose difference with the same scenes repeatedly failing at the same stage would undermine a material pose penalty. Comparable opening motion followed by later losses would undermine an opening-reach explanation.

**Disagreements.** One model prioritized screening the existing records. The other prioritized the paired simulation. They also differed on measuring ranking repeatability in simulation or on the board.

**Next.** Check the saved starts and traces without accelerator compute, then run the paired simulation for an estimated four to six graphics processing unit hours. Repeat both board families within twelve board-hours.

_Synthesis by codex, checked by claude._
