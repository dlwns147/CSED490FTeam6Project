**What changed.** We now have a structured set of competing explanations for why the robot's weakest robustness family is "Robot-init" (scenes where only the arm's starting pose is perturbed), instead of one unexplained weakness; nothing new was measured this round.

**Question.** Why does the deployed policy — a 9.5-million-parameter 8-bit vision encoder plus a 12-million-parameter action head, together "BCall" — succeed on only 20 of 30 Robot-init scenes on the robot (19/30 in simulation), its worst family?

**Result.** Eight mechanistically distinct explanations: the starting pose itself causes the failures (a faulty opening motion, a reach/clearance limit, or starts outside what training covered); the scenes are just hard; the episode times out; single-run luck; the larger teacher model it was distilled from fails the same way; or the small/quantized model. The one measurement that separates "the pose" from "the scene" is to change only the start pose while holding the scene fixed and compare outcomes.

**Why we think so.** Reasoning and prior results only. One verified benchmark paper reports perturbed robot starts as a general weakness across such models, and our robot, simulation and a larger baseline agree — but no audited experiment has yet isolated the cause here.

**What would prove it wrong.** If the same scenes fail just as often from the normal start, the pose is not the cause.

**Disagreements.** One model judged the free retrospective analyses sufficient and the small/quantized-model and single-run explanations already excluded; the other model and both reviews held that only new within-system and within-scene measurements can settle them — the latter view is adopted.

**Next.** A free check of which start poses and training records exist, then a within-scene paired simulation; a repeatable effect earns a sequential robot run at deployment timing. The simulation, repeats and continuations each need new runs; exact compute is set at preregistration.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._
