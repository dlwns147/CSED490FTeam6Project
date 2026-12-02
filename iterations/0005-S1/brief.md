**What changed.** We now have a test for when the object name stops steering the robot and a separate comparison for which policies share the failure.

**Question.** Once the gripper starts moving, does changing the requested object redirect its next command? Do the π0.5 teacher and the larger TurboVLA policy lift and place the requested object on those same scenes?

**Result.** The first experiment restores a moving decision and changes only the name. It scores the first action that can reach the robot after previously queued actions finish. Repeating the comparison just before closure can reveal a later wrong turn.

**Why we think so.** In one unaudited simulation, 82 of 100 crossed trials began toward the named object. Only 32 of those 82 produced a named first lift. Those counts motivate the experiment. The proposed explanations rest on reasoning only.

**What would prove it wrong.** If the expert reliably redirects one action on the same states and the student produces identical commands under both names, the student shows no name control at those tested decisions. If the expert also gives ambiguous commands, the one-action test is inconclusive.

**Disagreements.** The models differ on whether one action reveals the choice and how much trajectory correlations explain. We will measure both one-action and eight-action responses.

**Next.** Check one saved record per layout. Replay should take about one graphics processing unit hour, capped at three with new capture. The larger-model comparison is estimated at two to four additional hours, with no board time.

_Synthesis by codex, checked by claude._
