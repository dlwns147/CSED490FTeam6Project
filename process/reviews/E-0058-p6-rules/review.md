The reference is prospective in intent. P5 selects the first smoke request, while the first clean p6 default direct start supplies the reference. Rule 2 should make clear that chunk values and rollout outcomes cannot affect which start counts as clean.

Rules 3–5 are jointly satisfiable in principle once the inherited default-start requirement is replaced in full. The reference cache must cover the policy calls in both paths, and loading it must reproduce the reference outputs exactly. P5 measured variation across fresh default starts. It did not test cache replay.

**Applicability.** The opening line leaves the old cross-start qualification language in force, which can fail a repair that meets S1. Replace it with:

> Rules 1–6 below replace the openpi qualification text in p5_protocol.md up to the warm-latency measurement. The latency requirements and all other p5_protocol.md gates remain in force, with the scorer contact rule clarified by rule 7 below. Report the p5 default-start spread with the qualification result.

1. **Host.** Logging load alone permits a busy host to qualify. Restarting after node loss can also replace the designated reference. Replace with:

   > Use one physical Slurm node and one exclusive RTX 3090 for all reference and repair checks. Require one-minute host load below 8 throughout those checks and record it at each start. If the node is lost before the reference is designated, begin the sequence from the start on one replacement node and retain the attempt record. If the node is lost after designation, the reference is unavailable for qualification. Retire the attempt and preserve HOLD.

2. **Reference.** “Before any output is compared” still permits inspecting output before designation. “Without an error” could also be read to include a failed rollout. Replace with:

   > Designate the first p6 official direct start at default settings with an initially empty compile cache that completes the prescribed captures without a startup, execution or capture error. Before inspecting chunk values or rollout outcomes, record the designated start and retain the ordered attempt log. Keep the designation fixed. P5 starts are ineligible. Save the compiled program cache, the actual post-preprocessing tensors and injected noise, all 20 chunks, and the fixed-delay traces on task 8 init 47 and task 9 init 10 using the scorer in rule 7.

3. **Repair.** A logged hit could cover only part of inference. “No recompilation” could also fail a valid replay because unrelated startup code compiles. Replace with:

   > Use one repair configuration. Seed every repaired start from the same saved reference cache. Keep the official checkpoint, preprocessing, decoding and execution settings fixed, using the normal direct and served entry points for their respective checks. Verify from cache records that every policy inference executable used by the smoke requests and diagnostic traces was loaded from the saved reference cache without recompiling it.

4. **Order.** The text leaves open whether the largest-spread request counts among the 20 and whether both traces are checked in both paths and starts. Replace with:

   > Use the same smoke request order in the reference and repaired starts. Put the request with the largest recorded p5 spread first, breaking ties by its original request index, then run the remaining 19 in their original order. In each of the two new starts of each path, run that smoke sequence followed by both fixed-delay diagnostic traces.

5. **Pass.** A trace replay driven by saved chunks could pass while bypassing the repaired policy. Replace with:

   > In every repaired start, require the actual post-preprocessing tensors and injected noise for matched inputs to be bit-identical to the saved reference and require every smoke chunk to be bit-identical to its reference chunk. Run both diagnostics from the same saved initial states at the frozen fixed delay, using chunks produced by the path under test. Require the timing, order and values of all applied actions and scorer events to match the corresponding reference traces exactly. Any mismatch fails the single repair configuration.

6. **Boundary mismatch.** A tensor difference after a trajectory diverges can come from an earlier execution difference. Replace with:

   > For matched raw observations and prescribed noise, identify the first boundary mismatch and report the tensor or noise that differs. A boundary mismatch fails qualification. In a diagnostic trace, locate the first divergence before assigning cause. Later input differences following a trajectory divergence do not establish an input-path fault.

7. **Scorer.** The blanket body test can reject an incidental touch against the robot base when the base is outside the prohibited contact classes. Contact with a distinct second object on the plate already breaks the stay under S1’s “other scene-body” clause. The earlier p5 wording alone could permit that contact if the bowl remained plate-supported. Replace with:

   > In the E-0058 copy of recv.py, reset the stay timer whenever the bowl loses support from the moving plate or contacts the hand, table, a fixture or another scene body. Apply the contact test by physical entity, treating all components of the moving plate as the plate. Incidental contact with the robot base alone does not reset the timer if the bowl remains supported by the plate. Contact with a distinct movable scene object resets the timer even when that object is on the plate. Require all nine scorer fixtures and the scoring arithmetic to pass through the scorer used for qualification.

8. **Historical audit.** No verdict-changing issue. The audit is diagnostic.

9. **Meaning of a pass.** No verdict-changing issue. The pass qualifies the matched configuration, and p5 supplies the default-start spread.

verdict: accept with the replacements above