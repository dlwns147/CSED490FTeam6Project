I'm withdrawing my value veto on K2. It is now PARK with class moderate, on the same exposure fact the other gate named.

**Why my veto fails under the new rule**
- **My earlier reason:** "The product arm (A_z, G_w) is a policy no method deploys or proposes … a ≥15 pp WIN changes no compression practice, and a KILL retires no live option." I backed it with my three gripper searches this round and last.
- **The other gate's named decision:** "deciding whether compression acceptance must include arm–gripper dependence for this execution contract". Its evidence: "W-MoE separates binary gripper prediction from six-coordinate residual motion generation using the same policy context" (arXiv:2612.11015).
- **I checked that evidence and it holds.** W-MoE (arXiv:2612.11015, Dec 7 2026) says:
  - Appendix A.3: "Residuals correct motion only; the gripper target is predicted independently."
  - Appendix A.3 table: "Gripper decision | Threshold 0.5; independent binary head"
  - §3.3: "the independently predicted gripper output"
  
  So a published, recent architecture already predicts the gripper apart from motion generation. My claim of "no live option" was wrong.
- **It also counts as a decision for us.** Giving the distilled 12M student an independent gripper head is a real choice we face when compressing it. Under the new rule, a choice made in advance counts as a decision.
- **Both outcomes bear on that choice:**
  - A WIN (a loss of 15 pp or more) argues against independent gripper heads in noise-driven flow students under this execution contract.
  - A KILL removes the dependence objection to them.
- **My compute argument doesn't rescue the veto.** I argued that splitting the gripper saves almost no head compute. That is true, but W-MoE separates the gripper for accuracy, not cost, so the decision doesn't become moot.
- **What still separates K2 from W-MoE.** W-MoE's gripper is a thresholded output from the context. K2 instead swaps in a full gripper sequence drawn from the same policy, so the marginals stay intact. A KILL therefore licenses independence with correct marginals, not thresholding as such. That narrows the scope but doesn't remove the decision.

I can't show that either outcome leaves the choice unchanged, and no published result settles it. So the rule makes the class moderate, not strong: one checkpoint and one panel, and only large effects can be detected.

**Design objections that still decide the verdict**
- **Exposure (still open, and the single blocker):** the fraction of native successes whose executed gripper command changes under an independent redraw. Under coupled execution, Δ is at most P(native success and first command changed). At least 16 of the 105 cells must be exposed for a 15-pp effect to be possible. The packet only proposes measuring this.
- **Precision (still open, not blocking on its own):** a lower bound of 15 pp is reached only at observed effects around 25 pp. Effects near the threshold will come out inconclusive.

`design` is left empty because a cheap fact decides the verdict (PARK).

```gate
gate:
- {id: "K2", verdict: PARK, class: moderate, pattern: "", parent: "", missing: "Fact: native-success exposure, i.e. how many of the 105 Plus L10 cells (and in how many task clusters) are native successes whose first executed gripper command changes when the gripper sequence is redrawn from an independent keyed noise stream. Cheapest measurement: replay native successful E8 prefixes with a second keyed stream, recording the first changed executed command, exact identity-recombination reproduction and timing, with no closed-loop product arm. If the one-sided upper bound is below 16 of 105 exposed successes (Δ cannot reach 15 pp), REJECT the large-effect hypothesis, and the dependence objection to independent gripper heads is retired for this contract. If at least 16 exposed successes across several task clusters, and the timed implementation fits 12 GPU-h, run the 210-episode paired intervention.", searched: "2026-12-13 reused (this conversation): 'factorized gripper head independent arm action sampling joint dependence diffusion policy closed-loop success', 'VLA separate gripper head binary classification while arm actions from diffusion flow head decoupled gripper prediction 2026', and batch searches on dispersion/gripper timing and one-step distributional scoring; new 2026-12-13: fetched arXiv:2612.11015 abstract and HTML (first 100k characters)", nearest: "arXiv:2612.11015 W-MoE App. A.3 ('Residuals correct motion only; the gripper target is predicted independently'; 'Threshold 0.5; independent binary head') and §3.3; arXiv:2603.00926 DAM-VLA (per-step arm/gripper model routing); arXiv:2606.05737 §6.2/App. C; arXiv:2610.32102 Prop. 1/Table III; arXiv:2610.07696 ESP; internal G-0001 graveyard, E-0031 done, E-0032 hold", shown: "Gripper prediction independent of motion generation is a published architecture (W-MoE, Dec 2026), so the dependence question bears on a live design choice. No source measures the closed-loop cost of breaking within-chunk arm-gripper dependence while keeping both marginals.", open: "Whether replacing the joint arm-gripper law by the product of its conditional marginals costs >=15 pp completion for the frozen NFE-4 12M student on Plus L10 under identical dispatch.", reason: "Value veto withdrawn: my round-1/revise_1 reason ('no method deploys or proposes' independent gripper generation; 'a KILL retires no live option') is refuted by W-MoE App. A.3's independent binary gripper head. That makes the other gate's decision (whether compression acceptance must include arm-gripper dependence) a live, prospective choice for the Pi student. My compute argument does not restore the veto, because W-MoE separates the gripper for accuracy, not cost. I cannot show either outcome leaves that choice unchanged, so class is moderate (not strong: one checkpoint/panel, large effects only; W-MoE's thresholded marginal differs from K2's full-marginal product). Deciding design objection, still open (also the other gate's): exposure is unmeasured. Under coupled execution Δ <= P(native success and first changed command), so >=16 exposed successes of 105 are needed. Still open, not blocking alone: precision resolves a 15-pp lower bound only at observed ~25 pp. Single blocker if the others were fixed: the exposure fact.", contribution: "Shows whether a few-step flow student can drop arm-gripper dependence (as independent gripper heads do) at the cost of under 15 pp of long-horizon completion, or whether compression acceptance must test joint arm-gripper behaviour.", repair: "Run the exposure replay first and report it by task cluster. Keep the conclusion scoped to conditional dependence with marginals preserved, and say explicitly that a thresholded independent head (W-MoE) also changes the gripper marginal.", accept_if: "", design: ""}
```

```searches
searches:
- {query: "arXiv:2612.11015 W-MoE gripper head (abstract + HTML App. A.1/A.3, first 100k characters)", where: "arXiv", found: ["arXiv:2612.11015 W-MoE"], conclusion: "Residual flow experts correct the six motion coordinates only; the gripper comes from an independent binary head thresholded at 0.5 (App. A.3, §3.3). A published architecture that breaks noise-coupled arm-gripper dependence; it does not test that dependence's closed-loop value.", date: "2026-12-13", by: "claude"}
refs:
- {id: "arXiv:2612.11015", title: "W-MoE: Predictive World-Model-Grounded Routing for Residual Flow Skill Experts", date: "2026-12", url: "https://arxiv.org/abs/2612.11015"}
papers:
- {id: "arXiv:2612.11015", result: "LIBERO 98.0%, CALVIN ABC->D SR@5 82.1% (avg len 4.58), four real single-arm tasks 62.5% vs OpenVLA-OFT 43.8% (3 seeds); gripper from an independent binary head (threshold 0.5), residual flow on motion only", assumption: "gripper decision can be predicted independently of the sampled motion", endpoint: "closed-loop success", open: "no ablation of joint vs independent gripper; no edge cost", added: "2026-12-13", by: "claude"}
```

Sources:
- [arXiv:2612.11015 (abstract)](https://arxiv.org/abs/2612.11015)
- [arXiv:2612.11015 (HTML)](https://arxiv.org/html/2612.11015v1)
