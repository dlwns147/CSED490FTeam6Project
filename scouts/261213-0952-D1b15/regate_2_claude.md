# K1 re-gate (last repair): PARK, class moderate

The revision answers both gates' main objections: the missing teacher-sample arm (mine) and the missing PAD comparator (Codex's). What still blocks running it is one unmeasured cost, the seconds per teacher continuation, plus two budget and wording problems the revision creates. These two can be fixed without adding any arm or run.

## 1. Does the revision remove the earlier reasons?

**My round-1 reason.** I wrote: "The rival recipe T5 (AggreVaTe: 5 π0.5 samples per branch state scored by π0.5 continuation …) would tie V under that account and would be the recipe adopted."
- The revision answers it with: "WIN: V − max(C, PAD-lite, T5, Sc) ≥ +10 pp with a 95% lower bound > 0", with T5 drawn from the same shared pool of candidates.
- If T5 ties V, WIN fails and T5 is the recipe that ships. **Resolved.**

**Codex's round-1 objections:**
- **Mixed-rollout PAD missing.** PAD-lite is added at equal teacher GPU-seconds and sits inside the max. Codex's world (C 60, V 71, PAD 74) now fails WIN, which is the candidate's own gate world 1. **Resolved.**
- **Student-continuation selection could equal V.** The Sc arm is in the max, and Sc ships as the cheaper recipe. **Resolved.**
- **Feasibility statistic not tested against a null.** The new split-half lift does have a null of 0 when the candidates are exchangeable: the argmax on replicate 1 is scored on replicate 2.
  - My check of the SE: each state's lift has variance of roughly 0.3, so SE ≈ 0.055 at 100 states. The +0.10 threshold is about 2 SE. **Resolved.**
- **Budget.** The repricing is honest, but the result is over the cap. **Still open** (objection 1 below).
- **Precision borrowed from the board screen.** It is now labelled a projection, and the revision says the test is decisive only for effects of about 15 pp or more. This narrows when the test can decide; it does not break it. **Still open, not blocking.**
- **Mechanism needs a discriminating prediction.** The mechanism is now a secondary read from V − T5. Its decision rule is broken (objection 3 below).

## 2. What the revision adds
- The new comparator is PAD (arXiv:2612.14407). It is already in our records: Codex opened §§3.3–3.4 and 4.2–4.4, and it is in refs and map.
- AggreVaTe and OVI are reused from my round-1 searches dated 2026-12-13.
- None of these papers runs a continuation-ranked recipe against mixed action labels at matched teacher compute. So no new search was needed and none was run.

## 3. Objections that decide the verdict

**1. Budget over the cap, and the Stage B gate fails at the candidate's own projection.** *Created by this revision.*
- The changed clause says "About 14 GPU-h against the 12 GPU-h cap". It also says Stage B needs N ≥ 100 branch states, and "At t=15 s this gives N=80, so it fails".
- This reverses the run decision. As registered, Stage B does not run unless t ≤ 10 s. Even at t = 10 s, the plan comes to about 12.8 GPU-h because PAD-lite is charged the whole 9-candidate pool (3 GPU-h).
- The fix needs no new arm or run. The match rule is "equal teacher GPU-seconds" against V, and V consumes only 5 continuations per state. So charge PAD-lite V's share.
- At N = 100 and t = 10 s:
  - Pool: 9·100·10 s = 2.5 GPU-h.
  - PAD-lite: 5·100·10 s ≈ 1.39 GPU-h, about 42k queries at 0.12 s each.
  - Total: 0.7 + 2.5 + 1.39 + 1.6 + 5 ≈ 11.2 GPU-h, which fits under 12.
- This keeps the Sc arm. Dropping Sc, the revision's other option, would reopen Codex's selector objection.

**2. The rules for shipping a different recipe are not registered contrasts.** *Created by this revision.*
- The changed clauses are "If PAD-lite or T5 is best by that margin, ship it" and "If Sc is within the margin of V and both beat the action-label arms, ship Sc".
- The estimand defines only V − max(rivals). With a half-width of about ±9 pp, "within the margin" holds almost always. "Beat" has no interval attached.
- This reverses the deployment decision: a non-V recipe could ship on an unresolved difference.

**3. "If T5 ≈ V, retire the representability reading" is undefined.** *Created by this revision.*
- At ±9 pp, any V − T5 inside about ±9 would count as "≈". The mechanism reading would then be retired on noise.
- This reverses the cause conclusion.

**4. The max over four rival arms biases V − max downward.** *Created by this revision.*
- When the rivals are near-equal, the expected maximum of four arm estimates sits about one arm-SE (roughly 3–4 pp) above their mean.
- This makes WIN conservative, not invalid. The fix is to compute the max inside each bootstrap draw. A true effect of about 15–18 pp is needed for good power, which matches the candidate's own "about 15 pp or more".

**Single blocker if the others were fixed:** the unmeasured seconds per teacher continuation (t), together with the evaluation cost per 210 cells. Stage A measures t with 20 timed continuations. That measurement decides whether a decisive Stage B fits the cap.

## 4. Value
- The question is the same field decision as the original: should teacher compute for a capacity-limited flow student go to continuation ranking or to more action labels? Every decisive rival is now an arm.
- V (AggreVaTe with the student's own samples as candidates) is not a published configuration, and a win over PAD-lite at matched teacher compute would change practice. A resolved loss retires continuation ranking at this encoder and budget.
- This is more than a choice among existing configurations, so the class stays **moderate**.

```gate
gate:
- {id: "K1", verdict: PARK, class: moderate, pattern: "", parent: "", missing: "Fact: seconds per π0.5 continuation t (and evaluation GPU-h per 210 cells), unverified; the plan's own projection t=15 s fails its Stage B gate (N=80<100). Cheapest measurement: Stage A's 20 timed continuations plus one timed 210-cell evaluation, about 0.2-0.7 GPU-h, run together with the split-half lift. If t <= 10 s, evaluation <= 1 GPU-h per 210 cells and lift >= +0.10: run Stages B-C with the corrected charging (about 11.2 GPU-h). If t > 10 s or evaluation is slower: the contest cannot reach N=100 under the 12 GPU-h cap, so stop and report; revive only with user-approved extra GPU-h (lift < +0.10 retires continuation ranking as registered).", searched: "No new search. Reused 2026-12-13 (this conversation): 'AggreVaTe expert cost-to-go rollouts robot policy distillation VLA student 2026', 'arXiv 2607.29617 ...', 'on-policy distillation robot policy select student sample by teacher rollout success flow matching target 2026'; PAD arXiv:2612.14407 already filed (refs/map/searches) and opened by the Codex gate §§3.3-3.4, 4.2-4.4", nearest: "AggreVaTe (Ross & Bagnell arXiv:1406.5979, Alg. 1: learner roll-in, exploratory action, expert continuation for cost-to-go) = arm T5; PAD arXiv:2612.14407 (mixed β schedule: LIBERO-Long 91.9 vs teacher-only 87.8, Plus 56.4 vs 43.8, about 60k queries) = arm PAD-lite; OVI arXiv:2607.29617 (abstract: gains largest when the learner is much less expressive); internal E-0032 audited HOLD (C 60.0, base 58.1, π0.5 recovers 48/119)", shown: "Expert cost-to-go over teacher actions (AggreVaTe) and mixed-rollout action labels (PAD) are published recipes; neither tests ranking candidates that include the student's own samples, against mixed action labels at matched teacher compute, for a ~20M flow student on Plus-L10", open: "Whether V (teacher chunk + 4 student samples, ranked by π0.5 continuation) beats max(C, PAD-lite, T5, Sc) by >= 10 pp on 210 Plus-L10 cells at equal teacher GPU-seconds; secondary: V − T5 for the representability reading", reason: "Round-1 reasons resolved: T5, PAD-lite and Sc are all inside the WIN max, so no rival world satisfies WIN with the wrong recipe; the split-half lift has a true null of 0 (SE about 0.055 at 100 states). Remaining: the registered plan does not fit as written (14 GPU-h > 12; Stage B gate fails at the projected t=15 s), and it fits only if t <= 10 s with PAD-lite charged V's 5 continuations per state instead of the whole 9-candidate pool. That is one cheap timing fact. The ship rules for non-V recipes and the 'T5 ≈ V' mechanism rule are undefined at ±9 pp; correctable without new runs (accept_if). The max over four rivals biases V − max downward; compute it per bootstrap draw. The test is decisive only for true effects of about 15 pp or more (the candidate concedes this).", contribution: "For a ~20M flow student distilled from π0.5 on long-horizon LIBERO-Plus, at equal teacher GPU-seconds, spending teacher compute on ranking candidates that include the student's own samples beats mixed-rollout action labels (PAD), AggreVaTe over teacher samples, and student-continuation ranking; a resolved loss retires continuation-ranked targets at this encoder and budget.", repair: "Run Stage A's timing and lift first; adopt the accept_if corrections", accept_if: "Fix N=100 branch states. Charge PAD-lite exactly the teacher GPU-seconds V consumes (5 continuations x N x measured t), not the full 9-candidate pool, keeping all five arms (C, PAD-lite, T5, Sc, V) and 210 cells each; register total GPU-h from the measured t and stop before Stage B if it exceeds 12. Compute max(C, PAD-lite, T5, Sc) inside each of the 20k task-cluster bootstrap draws. Replace the secondary rules: a non-V recipe X ships only if X − C >= 10 pp with 95% lower bound > 0 and X is the best arm in point estimate; Sc ships over V only if Sc − max(C, PAD-lite, T5) >= 10 pp with lower bound > 0 and the upper bound of V − Sc < 10 pp; the representability reading is retired only if the upper bound of V − T5 < 5 pp, supported if the lower bound of V − T5 > 0, otherwise reported as unresolved. Stage B runs only if Stage A measures t <= 10 s, evaluation <= 1 GPU-h per 210 cells and split-half lift >= +0.10."}
```

```searches
searches: []
refs: []
papers: []
```
There was nothing new to file: PAD (arXiv:2612.14407) is already in refs, map and searches, and every other source was filed in round 1.
