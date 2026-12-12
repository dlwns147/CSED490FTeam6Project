**K1 — PARK, moderate value.** The revised primary test answers whether floating-point simulation represents the deployed controller on the 210 original Spatial cells, at a stated RMS tolerance. The remaining feasibility question is whether the available board draws can resolve that tolerance within 12 board-hours. The timing and calibration interpretations need narrower decision rules, but neither determines the primary WIN.

The earlier objection was that “both registered squared shifts are 0.04 while the deployment shift is zero.” The revision answers it with “WIN and KILL now decide on the direct S(board-A, fp).” At fp = 0.93, emu-A = 0.73, and board-A = 0.93, the direct population shift is zero. The signed interaction records the cancellation. The first gate’s “A matches fp while B loses eight points” counterexample is also resolved because B enters only the secondary comparison. These conclusions require all 210 original cells, with fresh draws conditional on each cell’s original initial state. Selecting only the 28 observed disagreements would change the question.

Three limits matter for the decision.

- **A bounded RMS shift supports a bounded substitution claim.** Six cells could flip deterministically, three in each direction, while the other 204 retain identical success probabilities. Then the aggregate gap is zero and \(S=6/210=0.0286\), inside the proposed retirement tolerance. Even a perfectly measured KILL would leave six reproducible disagreements. It would justify using fp within the stated panel-wide RMS tolerance. The clause treating the historical flips as rollout variation goes further than the bound permits.
- **Action replay does not isolate timing.** A board runtime that applies one stale action after a queue handoff can return exactly the x86 action on every logged observation and still change closed-loop success. Record the residual as *board execution* unless changing timing alone changes success with the action-delivery behavior held fixed. The A/B magnitude contrast does fix the earlier correlation objection. A material result shows sensitivity to those two calibration draws. An imprecise or small result leaves the choice between other calibrations and weight or interface precision open. [VLALagBench, execution modes and latency intervention](https://mast.stanford.edu/pubs/vlalagbench/paper.pdf)
- **Board precision is close enough to the cutoff to change the verdict.** At the proposed two-draw clustered SE of 0.014, a conventional 95% upper endpoint near a zero estimate is about 0.0274, only 0.0026 below KILL. That SE is assumed. Two fresh 210-cell passes require a mean of at most 102.9 seconds per episode under the cap, or 98.6 seconds if the pilot uses half a board-hour. The proposed 79–111-second range crosses both limits. The cheapest check is to audit the C-0028 reset, seed and elapsed-time records, then use a timed repeat across the registered task/family groups to estimate the attainable upper bound. A historical pass plus one fresh pass gives **two** board draws. Distinct seed labels are useful only if the runner consumed them and preserved the registered cells.

The closest published result leaves the deployment decision open. VLAQuantBench Table 16 compares calibration sets at fixed W4A4 over 200 simulated LIBERO-Spatial episodes. Its three disjoint sets yield 97.0% each for the action head and 88.0–90.5% end to end. It measures aggregate success without the Pi/Hailo execution path or the board-hour constraint. C-0028 supplies the target population and the 28 disagreements. E-0025 tests a family ranking, and E-0027’s audited hold concerns teacher overlap. Kang’s unverified protocol now bears only on the calibration follow-up. [VLAQuantBench, Appendix C, Table 16](https://arxiv.org/html/2609.25376#A3)

```gate
gate:
- id: "K1"
  verdict: PARK
  class: moderate
  pattern: ""
  parent: ""
  missing: "Can the independent board passes that fit within 12 board-hours resolve the registered one-sided retirement decision on the 210 fixed cells? Audit C-0028 for consumed seeds, identical resets and elapsed times, then use a timed, task/family-stratified repeat to project the direct contrast's clustered upper endpoint under negligible shift. Advance the scoped test if the available passes support an upper endpoint below 0.03; otherwise return the two-outcome qualification claim for redesign."
  searched: "2026-12-12. Reused the earlier searches on embedded int8 board–sim discrepancy, disjoint calibration sets, within-scene variance and direct per-cell squared shift. Revision-only query: 'robot policy simulator hardware equivalence replay same observations actions timing isolation inference delay closed loop hardware paired fixed observation replay VLAQuantBench latency'."
  nearest: "arXiv:2609.25376 Appendix C Table 16 and released calib_set records; arXiv:2611.03103 execution-mode and latency interventions; NeurIPS2026-178329 within-scene variance. Internal: Goal C row 1, C-0028 open, E-0025 preregistered, E-0027 audited hold."
  shown: "Aggregate calibration stability and within-scene rollout variance have been measured. C-0028 observed 28/210 disagreements at a −1.0-point aggregate gap. Its single comparison leaves a reproducible deployment shift unidentified."
  open: "At deployment timing, is mean squared board–fp success-probability shift material on the 210 original Plus Spatial cells, or can its upper bound be placed below 0.03? The signed interaction distinguishes reinforcement from offset. Kang's protocol remains unverified for the secondary calibration interpretation."
  reason: "Direct S(board-A,fp) resolves both earlier false-WIN examples. A valid answer changes qualification for this controller and panel. Current board runtime and clustered precision estimates straddle the feasibility boundary, and the packet contains no qualifying measurement."
  contribution: "A material direct shift would require device qualification for this controller; a sufficiently tight upper bound would permit fp substitution on this panel within the declared RMS tolerance."
  repair: "Establish in-budget precision. Limit KILL to panel-wide RMS agreement. Keep the board residual labeled execution until timing is isolated, and use the A/B contrast to establish sensitivity only over the tested draws."
```

```searches
searches:
- date: "2026-12-12"
  query: "robot policy simulator hardware equivalence replay same observations actions timing isolation inference delay closed loop hardware paired fixed observation replay VLAQuantBench latency"
  where: "Web and authors' VLALagBench paper"
  found: ["arXiv:2611.03103 (already mapped)"]
  conclusion: "VLALagBench varies inference latency and execution mode in closed loop. Equality of replayed policy outputs alone leaves action delivery as a rival explanation."
refs: []
papers: []
```