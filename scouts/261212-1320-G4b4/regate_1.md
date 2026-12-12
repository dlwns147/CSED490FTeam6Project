**K1 — REJECT as revised. The question has strong value.** The revision resolves the capacity objection and makes a precise loss actionable. Two design choices still allow the wrong recipe to win on the board.

1. **Capacity and scope.** The earlier objection was “One edge-student contrast cannot estimate the capacity interaction.” The revision answers it with “for this student, this budget and LIBERO-10 only, with no claim about other capacities.” A common failure-recovery rate across sizes is now compatible with a useful recipe decision. Apply that scope to WIN as well as KILL. A win can justify adopting the recipe for the tested head; the phrase “for ≤21M on-device VLAs” extends beyond the comparison.

2. **Velocity supervision.** The earlier objection was “A velocity-supervised student could also beat all three arms.” The revision adds a teacher-GPU-seconds budget and arm V, but specifies velocity targets “at teacher-rollout states.” The cited A2 method collects observations by executing the **student** and supervises velocity along the student’s flow path at those observations. If access to recovery states carries the gain, B can beat the proposed V by seven points while the published collection recipe would tie or beat B. Matching teacher compute makes that contest meaningful once V uses the cited operation. [Multi-Teacher OPD, §§4.1–4.2 and Appendix A](https://arxiv.org/html/2610.21522v1)

3. **Board winner.** The earlier repair asked the author to “carry the offline comparison needed for the claimed board endpoint.” The revision instead fixes the comparator as “whichever of A, D, V has the highest sim-screen score.” Suppose simulation ranks A one point above D, while board success is A 70%, B 78%, D 81%. With a sufficiently precise paired B–A difference, the rule adopts B even though D wins on the board. A one-point ranking error suffices. The alternate branch also drops B entirely when V or D leads it by five points in simulation. The promised secondary B–A and B–V board results cannot both be computed from a two-arm run.

4. **Precision and eligibility.** The earlier objection was that “An observed tie would therefore miss the +3 pp upper-bound KILL.” The revised “upper bound < +7” answers it for a comparison precise enough to exclude the minimum useful gain. At 500 pairs and the assumed 25% discordance, the nominal half-width is 4.4 points before task clustering. The proposed Step 0 identifies what to measure, but the packet supplies neither an eligible board L10 roster nor episode wall times. Two arms on 500 cells fit 12 board-hours only at an average of **43.2 seconds per episode**, including overhead. If the ten standard sets of 50 initial states supply the entire eligible pool, reserving 100 disjoint simulation cells also leaves at most 400 board cells from that pool. These facts affect feasibility. Even favorable measurements would leave the two recipe-selection failures above.

```gate
gate:
  - id: "K1"
    verdict: REJECT
    class: strong
    pattern: "strawman-rival"
    parent: ""
    missing: ""
    searched: "2026-12-12. Reused 'on-policy distillation VLA student robot states DAgger teacher labels vs velocity matching flow policy 2026', the PAD β-ablation search, the DART comparison and the previously opened internal records. Searched the addition with 'LIBERO Long student VLA PAD DART velocity distillation matched teacher compute GPU seconds edge board December 2026'. Checked Multi-Teacher OPD §§4.1–4.2 and Appendix A and the FastOPD release."
    nearest: "arXiv:2612.14407 §3.4 and Fig. 4 for PAD versus teacher-only collection and velocity OPD. arXiv:2610.21522 §§4.1–4.2 for velocity supervision at student-visited robot states. arXiv:1703.09327 for DART versus DAgger. Internally, C-0023 is hypothesized and concerns one pre-close replan. E-0029 was promoted for paraphrase retention on Plus. E-0024 is an audited hold on the Robot-init pose contrast."
    shown: "PAD reports 91.9% versus 87.8% for mixed versus teacher-only collection on a π0.5-family student in simulated L10 at roughly 61,000 queries, and 67.9% for its velocity comparison. Multi-Teacher OPD establishes a velocity recipe with student-driven collection. DART establishes noise-injected offline coverage as a competitive option on control tasks. These results and the internal comparisons leave open the four-recipe ordering on this head at 0.5 teacher GPU-h per arm."
    open: "At matched teacher GPU-seconds and deployment cost, does mixed physical-action labelling deliver a useful board L10 advantage over plain offline coverage, DART and velocity supervision with student-driven collection on the deployed head?"
    reason: "Restricting V to teacher-visited robot states removes a component of the cited frontier rival. Screening all rivals down to one also lets B pass against A while D or V has higher board success. The fallback can select a recipe without executing B on the board. These failures persist at arbitrarily high precision on the selected pair."
    contribution: "A board-confirmed gain over the strongest eligible recipe would justify spending this head’s fixed teacher budget on mixed-rollout labelling. An upper bound below seven points against a board-tested alternative would retire the claimed deployment premium for this head, budget and suite."
    repair: "Use student-driven robot-state collection for the velocity arm and charge its teacher work to the common budget. For a four-recipe winner claim, obtain board contrasts that establish the ordering needed for adoption and allow an inconclusive result where a rival remains unresolved. If only two arms fit, name the pair and restrict both decisions to that comparison. Verify the disjoint L10 roster, episode duration and attainable clustered precision for the chosen endpoint."
```

```searches
searches:
  - date: "2026-12-12"
    query: "LIBERO Long student VLA PAD DART velocity distillation matched teacher compute GPU seconds edge board December 2026"
    where: "Web search, arXiv methods and FastOPD author release"
    found: ["arXiv:2612.14407", "arXiv:2610.21522", "arXiv:2610.02832"]
    conclusion: "The cited velocity frontier includes student-driven environment collection. No retrieved result decides the four-recipe ordering at matched teacher compute on the deployed L10 head."
refs: []
papers: []
```