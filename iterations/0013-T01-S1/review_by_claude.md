I now have everything needed to write the Phase B review. Let me compose it.

---

## Phase B — Cross-Review of the Candidate's Stage S1 Answer (Thread T01, Robot-init weakness)

### Summary

The candidate proposes two well-structured diagnostic experiments targeting the focus claims (C-0027, C-0037, C-0038, C-0040, C-0042). The primary experiment — a within-scene paired nominal-vs-perturbed-start simulation with a command-vs-realized readout — is the correct highest-value diagnostic: it separates a pose effect from scene difficulty (C-0040) and variance (C-0042) using the same episodes that discriminate the opening-command error (C-0037) from the arm-posture limit (C-0038). The second experiment repeats the two relevant board families to test whether the Robot-init ranking is an artefact of single-run noise. Both are scientifically sound. No fatal flaws or fabricated citations are present. The main weaknesses are clarity and a few gaps in specification that the synthesis should close.

---

### 1. Fatal Flaws

None. The experimental logic is correct, the target claims are properly addressed, and the predicted outcomes under each competing hypothesis are discriminating (not all predictions are the same, so neither experiment is uninformative by design).

---

### 2. Evidence Problems

None suspected. The candidate uses three evidence tags:

- `[OBS:knowledge/claims.jsonl]` for the board score of 20/30 and sim score of 19/30 on Robot-init, and for the absence of a nominal-start run on the same scenes. Both are confirmed in C-0027's statement field. [OBS:knowledge/claims.jsonl]
- `[OBS:context/selection_line_queue.md]` for the centimetre-scale gripper differences between nominally matched runs. This observation is also cited in the previous synthesis (which was reviewed and approved) with the same reference; the harness-bug account in the queue log supports it. [OBS:context/selection_line_queue.md]
- `[OBS:context/latest_results.md]` for the Language family score of 22/30 (and the later 24/30 raw-instruction run). Both figures appear in `latest_results.md`. [OBS:context/latest_results.md]

No citations to external papers appear; nothing to verify. No `[FACT:]` tags that could be fabricated.

---

### 3. Fixable Weaknesses

**W1 — Missing opening summary.** The instructions require "2–4 plain sentences on what you looked at, what you concluded, and how sure you are" before any details. The candidate opens directly with the first experiment. A synthesis reader encountering this document cold will not get the framing they need. [INFER]

**W2 — Unexplained project-specific terms.** "BCall" (the deployed 12M action head + 9.5M vision encoder system), "NPU" (Neural Processing Unit, here the Hailo-8L accelerator), and "LIBERO-Plus Spatial" (the 210-cell perturbation benchmark for the Raspberry Pi evaluation) are not defined on first use. Per the writing rules, every project-specific term must be spelled out at first appearance so a reader without prior context can follow. [OBS:PROMPT.md]

**W3 — The 10-percentage-point threshold is asserted, not justified.** The candidate says "Preregister 10 percentage points as a proposed material placement penalty, equivalent to three net placements per 30 scenes" but gives no rationale. The original two-cell gap between Robot-init and Language (20 vs. 22) is itself only 7 points; 10 pp would be a larger effect than the observed deficit. The choice should be justified — e.g., from binomial variance: at n = 30 × 3 = 90 scene-draws per pose, a 10 pp difference has a 95%-interval lower bound above zero when the true effect is ~15 pp, which corresponds to roughly 4–5 rescued cells. The synthesis did not name a specific threshold either, so this is new and needs a rationale. [INFER]

**W4 — C-0028 overlap not acknowledged in Experiment 2.** The previous synthesis (and C-0042's falsified_by field) explicitly notes that "within-system repeats on Robot-init + ≥1 neighbour" overlaps C-0028 (whether board/sim disagreements recur), and suggests extending that framework rather than re-running independently. The candidate proposes repeating both families on the Pi without mentioning this overlap. At minimum the synthesis should note whether Experiment 2 extends or duplicates C-0028 work and how to coordinate, since C-0028 is a main-thread claim. [OBS:knowledge/claims.jsonl]

**W5 — The "later failure" row in Prediction Table 1 is unlabelled.** The table has a fourth row ("A later failure accounts for the pose penalty") that is not linked to any claim ID. It most closely matches the carry/release phase of C-0041 (episode-horizon exhaustion), but C-0041 is not in this thread's focus. The synthesis should label this row explicitly and note its relationship to C-0041 so readers understand its provenance. [OBS:knowledge/claims.jsonl]

**W6 — World-axis specification is underdetermined.** The candidate specifies projecting the endpoint difference "onto a fixed world axis chosen from reset geometry before viewing outcomes" but does not say how that axis is determined — by the direction from gripper to target? By the sign of the nominal-to-perturbed offset? A reproducible, pre-specified rule is needed for the signed-error test to be a clean test of C-0037's opposite-sides prediction, as the synthesis's warning about "fixing the signed-error axis before an absent signature is read as refutation" emphasised. [OBS:prev/synthesis.md]

**W7 — Third proposal slot is empty; cheapest alternative not ranked.** The stage asks for up to three proposals. The candidate offers two. A zero-GPU retrospective screening (cross-family base-task overlap check on the existing g338/g339 panels) is both free and directly relevant to C-0040. The candidate omits it and the "Why the top proposal beats the others" section only compares the two proposed experiments against each other, not against this obvious zero-cost alternative. Even a one-sentence dismissal (e.g., "the retrospective is screening only and cannot establish causation") would close the gap; without it the absence looks like an oversight. [INFER]

---

### 4. Unique Value

**UV1 — Scene-inventory gatekeeping before compute is committed.** The candidate explicitly structures the inventory of realized perturbed and nominal joint states, gripper poses, object poses, and base-task keys as a zero-GPU first step that determines the eligibility denominator and gates whether opposite-sided offsets and geometry-matched postures exist. The synthesis reached the same conclusion but framed it as a separate pre-step; the candidate integrates it cleanly into the experiment narrative and adds the specific items to verify. This should survive into the synthesis. [INFER]

**UV2 — R2 bound on the first-reach/no-lift account.** The candidate notes "The board log reports only five no-lift failures across the entire 210-cell panel, so at least five of the ten Robot-init failures followed some lift." This directly constrains a pure opening-command/no-lift explanation to at most ~half the Robot-init failures and motivates recording intended-object vs. other-object lift as a primary measurement. This bound is correct and was elevated to a synthesis-level finding in the previous iteration; it should be retained explicitly in this iteration's proposals. [OBS:context/selection_line_queue.md][INFER]

**UV3 — Language as the most specific C-0042 comparator.** The candidate correctly identifies that the most recent Language run scored 24/30 (vs. 22/30 original) while Robot-init was not re-run alongside it, making Language the most informative first comparator for a re-run. This distinguishes the design from a generic "repeat all families" approach and ensures the board time is spent on the pair that best tests the ranking hypothesis. [OBS:context/latest_results.md]

**UV4 — Two-synthetic-traces known-answer check.** The candidate's sanity check tests the scorer directly on two synthetic traces with identical realized endpoints but different error sides (command short vs. realised motion truncated), plus a mirrored-axis case. This is more specific than a simple replay check and directly targets the measurement's ability to discriminate C-0037 from C-0038 before any actual data are collected. [INFER]

**UV5 — The "longer valid approach" caveat on eight-action residuals.** The candidate warns that a residual starting offset after eight actions may reflect a longer valid approach rather than a deficient command, and says to interpret it alongside target progress, intended lift, and final placement. This guards against misclassifying a valid but slower nominal-approach trajectory as an error — an important interpretive safeguard for the signed-error test. [INFER]

---

### 5. Clarity Issues

**CL1 — No opening summary.** As noted in W1, the entry lacks the required framing paragraph. [OBS:PROMPT.md]

**CL2 — "BCall," "LIBERO-Plus Spatial," and "NPU" are undefined.** See W2. A reader without prior project knowledge cannot parse these terms. [OBS:PROMPT.md]

**CL3 — "g360" appears implicitly in the context but not in the proposals.** The g360 teacher run (pi0.5 on the same 210 Spatial cells at native timing, covering the 30 Robot-init cells) is relevant because it tests C-0043 (teacher-inherited behaviour) and was identified in the synthesis as a near-free check. The candidate does not mention it, which is consistent with C-0043 being T04's scope, but a brief note that g360 is handled by T04 would orient the reader. [OBS:prev/synthesis.md]

**CL4 — The fourth prediction-table row lacks a claim ID.** See W5. Without the ID, readers cannot look up the claim's formal falsified_by conditions. [OBS:knowledge/claims.jsonl]

**CL5 — The signed-error axis derivation is unspecified.** See W6. This is both a measurement gap and a clarity problem: a reader trying to implement the protocol cannot determine from the text alone how the axis is chosen. [OBS:prev/synthesis.md]

---

```verdict
fatal: []
fabrication_suspected: []
unique_value: [
  "scene-inventory gatekeeping: zero-GPU eligibility check gates the whole experiment before compute is committed",
  "R2 bound: 5/10 Robot-init board failures involved some lift, bounding the pure first-reach/no-lift account",
  "Language as the most informative C-0042 comparator (24/30 recent run vs 20/30 Robot-init, unaccompanied)",
  "two-synthetic-traces known-answer check that directly tests scorer's ability to separate C-0037 from C-0038",
  "longer-valid-approach caveat for eight-action residuals prevents misclassification of slower nominal trajectories"
]
```