# Re-gate of K2 after the split between the two gates

## The split
- **Codex gate:** PARK, moderate. Its open item is a restricted comparison: can one feasible motion reveal information that changes which of two frozen-student commitments succeeds, adding at least 5 pp on paired Plus-L10 worlds?
- **My round-1 verdict:** REJECT, incremental. My reason was: "The estimand averages over counterpart worlds the experimenter builds … a 5 pp panel mean says nothing about how much of C's 40% natural failure rate is information-limited, which is the D1 decision."
- There is no author revision, so the only question is whether the value judgement still holds.

## Is the deciding result a duplicate, or does a decision stay open?
- **Not a published duplicate.** I agree with Codex here. ActiveAlign (Tables IV–V), EgoPush (§IV-B) and LIBERO-Occ (§4) show that informative views help. None crosses two commitments across paired worlds on Plus-L10 with a frozen roughly 21M student. So `repair: settled` does not apply.
- **The restricted comparison changes no decision.** This follows from the estimand as written; I derived it rather than assumed it:
  - Write the natural benchmark world as 0 and the built counterpart as 1. A pair scores V_i = +0.5 exactly when Y(0,a0) = Y(1,a1) = 1 and both crossed branches fail.
  - Nothing in eligibility or in WIN requires C to fail in world 0. The poc says only "a prespecified first unresolved manipulation decision" and "Count ineligible starts as zero".
  - So take 11 starts that C already completes in world 0. Build a world 1 for each in which the blind commitment a0 fails. Each pair then scores +0.5, the panel gains 5.24 pp, and WIN fires.
  - Benchmark success on the natural starts is unchanged: 0 of C's 42 natural failures are touched.
  - Here the ambiguity was created by building the counterpart. That makes the contribution, "a measurable cost of imitating actions that depend on information unavailable to a small deployed student", an artefact of the panel.
- **Both outcomes lead to the same next step.**
  - After a WIN, the derived reveal-first method can only pay off on the benchmark if natural failures come from ambiguity. That is still unmeasured, so the next step is to measure it.
  - After a loss, only the built paired-world distribution is retired. Natural ambiguity is still unmeasured, so the next step is the same.
  - Codex concedes the same in its own contribution line: "Neither outcome alone chooses a deployment policy."
- **Codex's PARK census does not fix this.** It counts pairs that can be built ("valid pairs with different executable commitments"), not natural failures caused by hidden state. A census that clears the 11-pair, clustered-bound and time gates still leaves the derivation above intact.

## Status of each objection that decides the verdict
1. **WIN does not require that C fails in the natural world, so the benchmark gain can be zero.** *Present earlier, first raised now* in this exact form. The earlier clauses that already exposed it are the estimand's "Count ineligible starts as zero. Report separately the membership and outcomes of the natural benchmark starts and the constructed counterparts" and the poc's "first unresolved manipulation decision" (unresolved, not failed). This reverses Codex's value clearance and its PARK. **This is the objection that would still block if all the others were fixed.**
2. **The population is built by the experimenter, not drawn from the benchmark.** *Still open*; it is my round-1 reason and nothing has changed.
3. **Codex's own limits:** an untested third action that works in both worlds, a costly reveal that loses to direct execution, and an artificial counterpart carrying most of the benefit. *Still open.* The candidate already concedes the first. The third is objection 1 in another form. These limit any training decision and do not break the restricted estimand.
4. **Clustered attainability.** If the favourable pairs fall in only three tasks, the chance that a bootstrap draw contains none of them is (7/10)^10 = 2.825%, which forces the lower endpoint to zero. *Still open* as a feasibility fact. I agree with Codex's arithmetic, but it would only matter if the value held.
5. **Board contest.** It needs 431–538 cells, about 21–26 board-hours, against a 12-hour cap. *Still open*, and both gates agree. It does not decide this screen.

## What would make the question moderate
- Make eligible starts the natural Plus-L10 starts where C's natural continuation **fails**.
- Make the primary estimand the gain in natural-world completions: Y(0,a0) under the reveal, minus C's natural continuation and minus the equal-duration stationary control.
- Keep the built counterpart only as the control for the mechanical account. The candidate's crossed V_i would become a secondary reading, measured only on those failing starts.
- The cheap first step is a count from logged frames: among C's 42 failing starts, how many have the failure-relevant relation hidden in both camera streams at the failing decision? At least 11 are needed for 5 pp to be reachable. Fewer than that retires the route.

```gate
gate:
- {id: "K2", verdict: REJECT, class: incremental, pattern: "cannot-fail", parent: "", missing: "", searched: "reused from this conversation, 2026-12-13: batch searches on LIBERO active perception, ActiveAlign 2610.23378, EgoPush 2602.18071, LIBERO Plus self-occlusion reveal (searches.jsonl lines 267-273); Codex gate's 2026-12-13 queries (objections.md K2) accepted as cited; no new web search, since the split turns on a derivation from the estimand", nearest: "ActiveAlign arXiv:2610.23378 Tables IV-V (78.2 vs 54.6 Spatial; occluded-start Long 42.4 vs 7.8); EgoPush arXiv:2602.18071 §IV-B Table III; LIBERO-Occ arXiv:2606.10862 §4 (65.05 vs 74.00); internal E-0032 audited HOLD (C 60.0 on 105 Plus-L10 cells, no failure attributed to hidden state)", shown: "Informative views and observability-matched training help (published); no source crosses two frozen-student commitments over paired worlds, so the restricted estimand is not a duplicate", open: "How many of C's natural Plus-L10 failures are caused by a task-relevant relation hidden from both camera streams at the failing decision; neither the screen nor Codex's pair-construction census measures this", reason: "Decision-free by derivation. V_i = +0.5 needs Y(0,a0)=Y(1,a1)=1 with crossed failures; eligibility ('first unresolved manipulation decision', 'Count ineligible starts as zero') does not require C to fail in natural world 0. Eleven pairs on starts C already completes, each with a counterpart built so the blind a0 fails, give +5.24 pp and fire WIN while adding 0 of C's 42 natural failures on the benchmark. A WIN therefore does not license the reveal-first method, a loss retires only the built distribution, and both lead to the same next action (measure natural ambiguity). Codex's own contribution concedes 'Neither outcome alone chooses a deployment policy'. Codex's PARK census counts pairs that can be built, not natural ambiguity, so it cannot clear this.", contribution: "As posed, none beyond value of information on worlds the experimenter builds. Repaired: the share of a small distilled student's natural long-horizon failures that one information-revealing motion converts to successes, beyond a matched stationary control.", repair: "Eligible units = natural Plus-L10 starts where C's natural continuation fails. Primary estimand = natural-world completions gained with the reveal plus the observation-conditioned commitment vs C's direct continuation and vs an equal-duration stationary control, paired by start, task-cluster bootstrap. Keep the built counterpart only as a control for the mechanical account (V_i secondary, on those failing starts). First, from logged frames, count C's failing starts whose failure-relevant relation is hidden in both cameras at the failing decision; fewer than 11 retires the route, 11 or more justifies the screen within 12 GPU-h.", accept_if: "re-gate after eligibility is restricted to C's natural failures, the natural-world primary estimand is adopted, and the hidden-relation count is reported"}
```

```searches
searches: []
refs: []
papers: []
```
No new papers were read in this re-gate, so there is nothing new to file.
