K1 (revised) is **REJECT**, class **moderate**, and `accept_if` is empty. The revision fixes what I flagged in round 1, but your own probes now show the remaining design cannot decide the question.

## 1. Did the revision answer my round-1 reason?

- **"Velocity may not be observable to this head at all."** Answered. The revision says the head sees velocity "via 2-frame state; no prefix input". p0 confirms it: `SpPolicy.forward` takes two frames of 8-d state and of image features, and N's eval has `inpaint 0`. Dropping R2, B4 and B5 is correct. The REMAC id is fixed (arXiv:2601.20130).
- **The stale plan as a rival.** Answered. The revision keeps only "release chunks that occurred from post-reversal requests" (35 units, 24 under the 2-frame rule). It also scores the open command inside the chunk rather than a rollout, so a plan made before the reversal cannot count.
- **Codex's terminal-position counterexample.** Mostly answered. The current pose and images are held fixed, only frame r−1 is edited, and there is an image-swap arm, D. Under G the outcome B = 5/35, D = 22/35 fails WIN.

## 2. What the revision adds, and the search

The only new operation is a counterfactual edit of the earlier state frame, run forward on one chunk. I reused this conversation's searches from 2026-12-13: searches.jsonl rows 284–290, plus the web query on arm-deceleration release cues and proprioceptive shortcuts. Neither found any published necessity test of proprioceptive velocity for a gripper decision. GAP (arXiv:2602.12032) and the proprioceptive-anchor paper (arXiv:2611.17658) stay the nearest. No new search was needed.

## 3. Objections that decide the verdict

**(a) The units mix correct and incorrect releases.** Status: still open (Codex: "Counting all releases also permits suppression of correct openings to win"); p1 now makes it decisive.
- The changed clause says: "Main: N's 35 post-reversal-request releases". p1 shows 15 of those 35 come from successful episodes, and only 14 of the 31 releases inside the window were off support.
- Static demos release when the arm stops over the target. So velocity being necessary for opening is what H predicts, and it is also what a policy that releases correctly predicts.
- WIN would then show that velocity is *a* release cue. It would not show that velocity causes the *off-target* release. Yet the WIN action ("queue the matched-cost contest … GAP-style and state-free") assumes the second.
- This reverses the post-WIN decision: a head that relies less on velocity could lose correct releases as easily as it gains anything.

**(b) Restricting to off-support units cannot be resolved.** Status: present earlier, first raised now; (a) forces it.
- Restricting to the off-support releases leaves at most 14 units, fewer under the 2-frame rule.
- At 50% and n = 14, the exact 95% interval is about [23%, 77%], roughly ±27 pp.
- WIN needs "B−C ≥ 25 pp with … interval excluding 10 pp". That needs a paired effect of about 40 pp or more. Any smaller true effect is inconclusive at the attainable size.
- The revision's own arithmetic, at 35 units (±16 pp), already says it is "resolvable only for large effects".

**(c) Velocity also reaches the head through the image pair.** Status: created by this revision.
- The changed clause says: "setting only the earlier state frame r−1 … (current pose held) … images" held fixed. But p0 says the head takes "2 time frames … of 2-camera image features".
- If the head reads the slowdown from the two images, B leaves that cue intact. Then B removes ≤ 15% even though H is true, and KILL "retire[s] self-motion for this head" wrongly.
- That makes KILL invalid for the stated claim. It only covers the state channel.
- B also pairs a state history moving at carry speed with images of an arm that is not moving. That is an off-manifold input, and C, which keeps the velocity unchanged, does not match it.

**(d) The reversal link barely marks failure on N.** Status: created by the new evidence (p1).
- Reversals come about once per second, so a release at a random time falls within 0.5 s after one with probability about 1 − e^(−0.5) ≈ 39%, before counting wall bounces. Observed: 65/119 = 54.6%. That is about 15 pp above chance, or about 3 binomial SE.
- The within-window share is higher in successes (25/42 = 60%) than in failures (40/77 = 52%).
- So the cluster that motivated K1 (E-0037: 38/49, base head) is not a failure marker for N, the head this revision tests. Even a valid WIN would explain release *timing*, not the D2 deficit.
- Step 0's permutation test cannot repair this, because it pools successes and failures.

**The one that would still block if the others were fixed: (a)+(b) together.** The units cannot separate a velocity cue that causes off-target releases from the normal release cue. The off-support subset that could separate them is too small to resolve the 25 pp margin.

## 4. Last repair: is there an accept_if?

No. Any fix has to change the units or add work:
- For (a)/(b): restrict to off-support releases, or contrast the velocity effect between off- and on-support releases, with more cells. That means more units.
- For (c): edit the r−1 image frame consistently with the edited velocity. That is a new rendering operation, i.e. a new arm.

Without those, what survives is "the head uses velocity to release", which leaves the D2 decision unchanged. So `accept_if` stays empty.

```gate
gate:
- {id: "K1", verdict: REJECT, class: moderate, pattern: "association-as-mechanism", parent: "", missing: "", searched: "2026-12-13 reused: searches.jsonl rows 284-290; web 'imitation policy gripper release triggered by arm deceleration proprioception shortcut copycat counterfactual state intervention 2026' (this conversation); no new search: the revision adds only a frame r-1 state edit on our head", nearest: "arXiv:2602.12032 GAP (proprioception dominates in motion-transition sub-phases; gradient down-scaling remedy); arXiv:2611.17658 proprioceptive anchor (object-position noise only); internal E-0042 p0/p1/p2 (unaudited), E-0037 done, E-0043 prereg (image necessity on the same units), G-0016", shown: "p0: 2-frame state and image features, no prefix; p1: 119 first lifted releases, 65 within 10 ticks after a reversal (about 39% expected by chance at ~1 reversal/s), within-window share 60% in successes vs 52% in failures, 35 from post-reversal requests (15 in successful episodes), 14 of 31 within-window off-support releases from post-reversal requests; p2: 0/19 open commands at the first post-turn request", open: "on off-support post-reversal-request releases only: does removing the slowdown from both the state and image r-1 frames remove the open command more than it does on correct releases", reason: "(a) still open: the 35 units include 15 releases from successful episodes; necessity of velocity for opening is predicted by a correct static-demo release rule too, so WIN does not imply the off-target cause that the WIN action (GAP / state-free contest) assumes. (b) restricting to off-support units leaves <=14, exact 95% half-width ~+/-27 pp at 50%, so 'B-C >= 25 pp, interval excludes 10' needs a paired effect of about 40 pp or more. (c) created by this revision: images are 2-frame (p0), so a state-only edit leaves a visual slowdown cue, and KILL would wrongly 'retire self-motion for this head'. (d) p1: the reversal link is ~15 pp above chance and higher in successes than failures on N, so it does not mark the D2 failure. Blocking: (a)+(b)", contribution: "On a static-trained small head, the open command after a target reversal depends on the arm-velocity signal, so dynamic placement should be trained to rely less on self-motion.", repair: "Score only off-support releases against on-support releases as the control population (interaction: velocity-edit effect off-support minus on-support), with enough cells for >=30 off-support units under the 2-frame rule (~400 F3 cells at p1's yield); edit velocity in both state and image r-1 frames (re-render r-1 with the arm displaced by carry velocity), or limit the claim and KILL to the state channel; show a failure-specific reversal excess on the head tested before attributing", accept_if: ""}
```

```searches
searches: []
refs: []
papers: []
```
