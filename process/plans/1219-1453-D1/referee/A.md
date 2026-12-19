```plan
goal: "D1"
question: "Can 210 pairs be run on the Pi inside 12 hours without changing what either policy sees or how long it takes, and does our policy then beat the further-trained TurboVLA overall?"
theory: "the interval's width falls with cells, so 210 pairs need a lead of about +10.5 for 80% chance where 70 need +17.5; a skipped picture that nobody reads can act only through timing, so equal noise and equal delays must give equal actions"
method: "none"
baseline: "TurboVLA further trained on pi0.5's perturbed rollouts, original checkpoint: 166 of 210 on the board (E-0059 p2, p3)"
measures: "overall success, equal weight on seven families, same fresh start for both, success within 280 executed actions, speed apart (already put to the user)"
prediction: "+7 points [+1, +13]. Rival: +3"
steps:
- {id: S1, kind: "probe", does: "seed our server's noise per episode and check it gives the old chunks for the old noise. Then on used cells, three live runs of each policy: drawn, drawn again, undrawn; order rotated. Log noise, request gaps, Pi clock, delays, picture hashes, actions. Beside it, no simulator: both policies' stored requests at the gaps a real robot would have, to see which chain's delays are the real ones", advances: "test", branches: ["pictures equal, and undrawn differs from drawn no more than drawn from drawn again in delays and first differing action, for both policies, or for the rival alone with the 210-pair total at most 12 h -> S2", "more than that -> replan"], cost: "1 GPU-h / 2 board-h / 2 calls"}
- {id: S2, kind: "prereg", does: "register 210 pairs in balanced blocks of at most 4 h, size fixed in advance, per-episode noise, the chance to see +7 and +10 written down in place of the gap gate (it passes at any size), one drawing rule per policy stated; independent review", advances: "design", branches: ["review passes and the score is confirmed -> S3", "a validity objection stands -> replan"], cost: "0 GPU-h / 2 calls"}
- {id: S3, kind: "first_test", does: "70 development cells in simulation at measured delays, both policies, with trajectories read by family", advances: "test", branches: ["valid and ours ahead -> S4", "tie, loss or invalid -> replan"], cost: "8 GPU-h / 2 calls"}
- {id: S4, kind: "first_test", does: "the sealed 210 pairs on the Pi in blocks, both policies in each, audited once at the end", advances: "test", branches: ["both lower bounds above 0 -> stop", "not shown or incomplete -> replan"], cost: "12 board-h / 3 calls"}
caps: {scouts: 0, derivations: 0}
running: "none"
failed_before: ["leaving out unread pictures, live: ours' two-tick delays 29 of 79 -> 8 of 75, one rival outcome flipped (E-0059 p5); no drawn-again control, noise not matched"]
against: ["a shorter delay favours ours: the rule must follow the real request gap, not our score", "a policy-specific drawing rule needs a plain reason", "the lead comes from used cells and will shrink"]
alternative: "ask for 23 board hours and draw everything: no new qualification, only Pi time; or run 70 pairs and accept a 60% chance of no answer at +10"
answer: "none"
```
