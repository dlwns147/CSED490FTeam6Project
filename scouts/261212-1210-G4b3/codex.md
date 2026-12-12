```gaps
gaps: []
first_pass:
  - title: "Preserve the named object's identity from reset through approach"
    disposition: "Drop from this batch."
    reason: >-
      E-0004/E-0010 found only 32 named first lifts in 82 name-directed first
      windows, and zero recoveries from 162 starts toward the usual slot.
      Those counts establish that initial reach direction is a poor proxy for
      successful grounding. They do not tell us how often the deployed
      paraphrase head correctly identifies an object and subsequently loses
      its identity. In E-0020, even the expert reference failed to switch
      targets from the student's moving states. Approach geometry therefore
      remains a live explanation for the declining switch score.
    strongest_counterexample: >-
      A cached descriptor could improve placement simply by stabilizing the
      approach to whichever object was selected first, including a distractor.
      That would be a deployment win at matched cost, but it would leave the
      identity-loss explanation unresolved. The closest published intervention
      also shows why wrong picks alone are misleading. Locking the initial
      steering sign produced four fewer wrong picks than reading it afresh,
      but only three additional named picks in 120 episodes. The paired
      difference was +2.5 percentage points, with a 95% interval from
      −4.2 to +9.2. This was a steering-sign experiment, so the result still
      leaves visual descriptor tracking open.
    unverified: >-
      E-0021 measured 5/100 named first lifts for BCall and 22/100 for π0.5
      in simulation. All five BCall successes came from one task. E-0029
      measured the deployed paraphrase head on Plus Spatial. Neither record
      gives its crossed-Object board placement rate or the number of its
      failures recoverable by preserving an initial identification. The
      eligible count and precision for the proposed board contest are unknown.
leads:
  - "Goal B, rows 1–3. On crossed starts for the deployed head, verify target selection independently of hand direction, then fork the same pre-close state and test whether a reference can still lift and place either named object. The count of correct initial selections followed by a recoverable wrong pick would establish how much placement loss a persistence method could address."
```

```searches
searches:
  - query: '"instruction write-back" LIBERO groceries geometry proximity first reach mug picks closed loop target neutral replan failure v1 paired position prior first step'
    where: "Web search and targeted search of the arXiv v1 full text"
    hits: ["arXiv:2612.14234 Steering Frozen Vision-Language-Action Policies via Training-Free Instruction Write-Back"]
    open: "The exploratory locked-versus-fresh readout comparison measures named picks. It leaves the effect of tracking a visual descriptor on completed placement unresolved."
refs:
  - id: "arXiv:2612.14234"
    title: "Steering Frozen Vision-Language-Action Policies via Training-Free Instruction Write-Back"
    url: "https://arxiv.org/html/2612.14234v1"
    checked: "2026-12-12"
papers:
  - id: "arXiv:2612.14234"
    title: "Steering Frozen Vision-Language-Action Policies via Training-Free Instruction Write-Back"
    date: "2026-12"
    result: "In the exploratory steering comparison, fresh and locked readouts produced 47 and 50 named picks, 17 and 13 wrong picks, and 56 and 57 no-picks, respectively, over the same 120 episodes."
    assumption: "The sign of the calibrated steering readout can be fixed at the initial call and reused during approach."
    endpoint: "Paired named-object pick rate, with wrong picks and no-picks scored separately."
    open: "The interval permits both harm and a useful gain. The study does not measure named placement by a compact board policy."
    contradicts: ""
```