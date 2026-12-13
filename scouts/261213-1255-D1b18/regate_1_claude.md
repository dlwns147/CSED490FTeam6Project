# Re-gate of K1 after the value split: still REJECT, class superficial

The other gate's PARK does not change my verdict. The deciding paper both gates cite, arXiv:2612.03777, already shows that a downstream-controller-specific handoff selector is standard practice. K1's estimand compares teacher selection against uniform choice, not against that practice, so neither outcome changes how anyone selects handoff states. The candidate is unrevised, and the rival that blocked it in round 1 still satisfies WIN.

## 1. Was my earlier reason removed?

My round-1 reason was: "Candidate states are one teacher-approach and one student-approach per cell. Covariate shift (each policy finishes better from its own states; the C head was trained on student-state labels) gives D>0 and meets WIN."

No revision was made. The proof-of-concept still uses "two prespecified approach rollouts, one per policy". **Still open.**

The other gate's defence is: "Under shared within-pair ordering, every true product is nonnegative, hence D≤0." That is correct, but it rules out only the shared-ordering rival.
- Own-state familiarity is a different rival. It does not assume shared ordering: it predicts the reversal directly from where each state came from.
- The teacher is more likely to finish from its own approach state, and the student (t2_l10_**dagger3**bcall, trained on its own visited states) from its own.
- That gives T_A>T_B and S_B>S_A, so the product is negative and D>0. WIN fires on the textbook DAgger account.
- The candidate's hypothesis ("a teacher-favoured state places the student outside its own reliable continuation region") is that same account restated. With states tied to their source policy, the experiment cannot tell the two apart.

## 2. The value split, tested against the deciding result

I read arXiv:2612.03777 itself (§5.4, §6.1, Table 1):
- It "learns policy-specific scores from recorded grasp outcomes … for a fixed policy π".
- Its historical-best baselines were "chosen separately for each policy and task".
- Table 1, full-task success with each policy's own selector:

| Policy | Learned selector | Historical best | Pure VLA |
|---|---|---|---|
| π0.5 | 86.2 | 86.8 | 17.2 |
| OpenVLA-OFT | 55.0 | 56.2 | 5.0 |
| GR00T N1.7 | 37.0 | 33.2 | 0.0 |

- No experiment applies one policy's selector to another policy.

So the practice K1's WIN would recommend ("evaluate approach states with the intended downstream controller") is already the published practice. The one decision still open would be whether a teacher's selector can stand in for a selector built for the student. K1 does not test that:
- Its estimand is "the expected advantage of uniform selection over one-rollout-per-state teacher selection".
- A KILL (upper bound below +5 pp) means only that teacher selection is not much worse than a coin flip. It does not license reusing the teacher's selector, because a student-specific selector could still beat it by any margin.
- A WIN confirms what 2612.03777 already does.
- Inside this project, the board runs the student alone, with no handoff and no off-board model. E-0032 C uses student-state labels and selects nothing by teacher success, and teacher takeover is already graveyarded (G-0016).

Neither outcome changes a project or field decision, so the question is decision-free. This resolves the split as REJECT, not PARK.

## 3. Answers to each point in objections.md

| Other gate's point | My answer |
|---|---|
| "controller-dependent handoff quality is already established" | Agreed. The passages above make it stronger: selection specific to the downstream policy is the published method. |
| The product rules out differences in competence | True for shared ordering only. The provenance rival (§1) still meets WIN. |
| "This changes an offline supervision decision" | No such decision is named, and none exists in the records. Demo filtering by teacher success selects whole teacher trajectories for imitation; it is not a handoff selector for student continuation. The estimand's comparator (uniform) cannot decide between a teacher selector and a student-specific one either way. |
| Precision: "at least 97 independent cells at q=.25 before clustering" | Agreed, and it only gets worse. The population is at most 105 cells minus tasks whose first operation is not a placement, clustered on about 9–10 tasks. A KILL near D=0 cannot be resolved within the panel (projection, not a measurement). This would decide a PARK, but the value REJECT comes first. |

## 4. Status of each deciding objection

- **Provenance rival satisfies WIN: still open.** It reverses any WIN, from "policy-specific ordering" to "known covariate shift".
- **Wrong comparator for the decision, so the question is decision-free: present earlier, first raised now.** The earlier clauses already exposed it: the estimand ("advantage of uniform selection over … teacher selection") and the contribution ("evaluate approach states with the intended downstream controller before using teacher success"). Shown alongside 2612.03777's policy-specific selectors, it reverses the other gate's "moderate / PARK" to "decision-free / REJECT".
- **Precision for KILL: still open,** and both gates agree on it.

**Single blocking objection:** the decision-free comparator. Even with policy-independent candidate states and enough eligible cells, comparing teacher selection with uniform choice cannot change any choice of handoff selector.

`accept_if` is empty: this is not a last-repair round, and the class is below moderate.

```gate
gate:
- {id: "K1", verdict: REJECT, class: superficial, pattern: "peripheral; measurement-only; strawman-rival", parent: "G-0016 (E-0041 teacher takeover, killed); batch 15 K1 (teacher-value targets, not adopted)", missing: "", searched: "2026-12-13; reused round-1 searches (searches.jsonl 2026-12-12 'after:2026-12-12 LIBERO handoff distillation skill terminal state successor policy'; 2026-12-13 'after:2026-12-13 visuomotor distillation recovery teacher takeover handoff student robot') and the other gate's 2026-12-13 handoff queries; read arXiv:2612.03777v1 §5.4, §6.1, Table 1", nearest: "arXiv:2612.03777 §5.4/§6.1: 'learns policy-specific scores from recorded grasp outcomes ... for a fixed policy π'; historical-best points 'chosen separately for each policy and task'; Table 1 full-task 86.2/55.0/37.0 (learned) vs 86.8/56.2/33.2 (hist. best); no cross-policy selector transfer. Internal: G-0016 (+3.0 [-2.0,+8.5], killed), E-0032 C (student-state labels, no teacher-success selection)", shown: "Handoff quality depends on the downstream controller, and the published practice already selects handoff states per downstream policy from that policy's own outcomes.", open: "Whether a teacher's selector can replace a student-specific one. K1 does not estimate this: its comparator is uniform selection, not the student-specific selector.", reason: "Decision-free: a WIN recommends what 2612.03777 already does (selection specific to the downstream controller); a KILL (D < +5 pp vs uniform) does not license reusing the teacher's selector, since a student-specific selector can still beat it; no handoff or teacher-success selection exists in the deployed system or in E-0032. Separately, the candidate states are one teacher-approach and one student-approach per cell, so own-state familiarity (DAgger covariate shift; the student is dagger3-trained) gives T_A>T_B and S_B>S_A, so D>0 and WIN fires (still open from round 1). Precision for KILL is unattainable: about 97 independent cells needed at q=.25 before clustering vs at most 105 minus non-placement-first tasks, about 9-10 clusters (projection; both gates agree).", contribution: "A distilled student can prefer different approach states from its teacher; this is already implied by DAgger covariate shift and by per-policy handoff selectors (2612.03777), and changes no selector or supervision choice.", repair: "Name a live decision and test it with its real comparator: e.g. the teacher's handoff selector vs a student-specific selector (both scored on student continuation), with candidate states from a source independent of both policies (scripted, demonstration or perturbed common prefixes) so state provenance cannot produce the reversal; and show that the eligible clustered population resolves the margin.", accept_if: ""}
```

```searches
searches:
- {query: "arXiv:2612.03777v1 §5.4 Eq. 5, §6.1, Table 1 (fetch): per-policy scorer, historical-best selection, cross-policy transfer", where: "arXiv HTML", found: ["arXiv:2612.03777 Where Should VLA Policies Take Over?"], conclusion: "Scorer and historical-best handoff points are policy-specific (separate per policy and task); full-task 86.2/55.0/37.0 learned vs 86.8/56.2/33.2 hist. best (π0.5/OFT/GR00T); no cross-policy selector transfer evaluated; ablations on π0.5 only", date: "2026-12-13", by: "claude"}
refs: []
papers: []
```

Sources:
- [arXiv:2612.03777 (HTML v1)](https://arxiv.org/html/2612.03777v1)
