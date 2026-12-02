**What changed.** We now have a way to measure whether individual Raspberry Pi and simulation disagreements recur, even when their average success rates are close.

**Question.** Do the same scenes reliably favor one system? Separately, when a reach returns to an object's usual slot, did the policy follow its recent motion or the nearby slot?

**Result.** Repeat the same scenes independently on both systems and compare disagreement across systems with disagreement within each. For grounding, compare two reaches arriving at the same pose from opposite directions, including a hand close to the usual slot but moving away. Change the object name under each history.

**Why we think so.** The calibration recorded 13 board-only successes and 15 simulation-only successes in 210 scenes tested once per system. The repeat comparison follows from probability theory. The motion and proximity mechanisms are reasoning only. An earlier single-seed simulation reported 82 named starts in 100 crossed trials, of which only 32 first lifted the named object.

**What would prove it wrong.** A precisely positive excess between systems would rule out run variation alone. Reliable name-directed reversals under opposing histories would weaken motion substitution.

**Disagreements.** One model prioritizes fresh board evidence. The other prioritizes replaying later approach decisions, whose saved inputs have yet to be verified.

**Next.** Check historical episode runtimes and one late record per layout at zero new rollout cost. Use those checks to size sequential board repeats and the matched-history simulation.

_Synthesis by codex, checked by claude._
