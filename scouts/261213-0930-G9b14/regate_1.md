**K2 — PARK, strong value. The value objection is cleared.** The original feasibility objection remains open. There is no author revision, so the existing design verdict stands.

### Resolution of the value split

The other gate's central objection is that “The product arm (A_z, G_w) is a policy no method deploys or proposes.”

There is published evidence that separating gripper prediction from stochastic motion generation is a live architectural choice. [W-MoE, Appendix A.7](https://arxiv.org/pdf/2612.11015#page=15) explicitly uses an independent gripper head conditioned on the same policy context, with residual experts operating exclusively on motion coordinates. Its thresholded gripper differs from K2's stochastic product intervention. Consequently, it establishes the relevance of the architectural decision without settling K2's causal question.

The remaining objections resolve as follows.

| Objection | Assessment |
|---|---|
| ESP already establishes joint generation | [ESP, §IV-C and Table I](https://arxiv.org/html/2610.07696v1) compares one-step ESP, XM and ten-step flow on clean LIBERO with a frozen π0.5 backbone. Action-expert latency is 3.35 versus 28.39 ms on A100. It never isolates conditional dependence while preserving marginals. The cited success advantage cannot establish which distributional property matters. |
| The 15-point prediction exceeds the observed solver gap | G-0001 estimates a different intervention. Its interval permits a loss of 18.1 points. More importantly, an independence intervention can cause a larger loss than reducing solver depth when both solver depths retain dependence. |
| The result cannot explain the one-step gap | Correct. The candidate explicitly limits its conclusion accordingly. Its D3 contribution concerns whether marginal fidelity suffices for preserving closed-loop behavior. |
| Concentrated conditionals largely determine the answer | [Let It Be Simple, §6.2 and Appendix C](https://arxiv.org/pdf/2606.05737) establishes localized transition sensitivity. Rare decisions can occur in most long episodes. Exposure bounds the effect but cannot determine whether changed commands cause failure. |
| A training-objective contest would answer the useful question | That would answer a separate method question. A sum of marginal energy scores leaves dependence unidentified. Shared-noise students trained with that score can still retain dependence. Consequently, a null objective comparison could coexist with a large causal dependence effect. |

A WIN would establish that separately correct trajectory distributions can fail a deployment-relevant compression criterion. A KILL would remove the requirement to preserve this particular dependence against a 15-point loss on the specified checkpoint and execution contract. Neither outcome establishes a universally preferred training objective.

### Remaining decisive objection

**Still open — native-success exposure.** My earlier objection was “Exposure and task distribution are missing in packet.” The unchanged candidate proposes to “Measure the fraction of native episodes in which an independent gripper draw would first change an executed command.” That measurement remains outstanding.

The tighter bound is \(\Delta\le P(Y_J=1,D=1)\), where \(D\) indicates executed-command divergence under coupled execution. At least 16 of the 61 baseline successful episodes must be exposed to permit a 15-point empirical loss on 105 cells. This is the single objection that would still block advancement if the other feasibility concerns were resolved.

```gate
gate:
- id: "K2"
  verdict: PARK
  class: strong
  pattern: ""
  parent: ""
  missing: "Still open: sufficient task-distributed native-success exposure to independent gripper redraws. Replay native successful E8 prefixes with a second keyed noise stream and record first executed-command divergence. If the coupled upper bound is below 15 pp, retire the large-effect hypothesis. If exposed successes permit a resolvable 15 pp effect and the timed implementation fits the existing cap, advance to the paired intervention."
  searched: "Reused 2026-12-13 'VLA action denoising conditional dispersion, centroid displacement, independent action noise and gripper transition timing', 'Robot flow matching numerical solver truncation error, policy bias, convergence, execution horizon and closed-loop sampling depth', and prior conditional product sampling searches and internal records. Value-split check 2026-12-13 'robot imitation diffusion gripper head separate binary gripper prediction conditioned on observation arm diffusion policy LIBERO decoupled gripper'. Opened arXiv:2610.07696 §IV-C and Tables I–II and arXiv:2612.11015 Appendix A.7."
  nearest: "arXiv:2612.11015 Appendix A.7; arXiv:2610.07696 §IV-C Figure 4 and Table I; arXiv:2606.05737 §6.2 Appendix C; arXiv:2610.32102 Proposition 1 Table III. G-0001 graveyard; E-0032/C-0054 HOLD audited; E-0031 done; E-0038 feasibility done."
  shown: "W-MoE separates binary gripper prediction from six-coordinate residual motion generation using the same policy context. Its thresholded output differs from K2's stochastic product law. ESP compares joint one-step energy scoring with XM and multi-step flow on clean LIBERO using π0.5, with A100 expert latency 3.35 versus 28.39 ms. Neither tests marginal-preserving independence. Noise steering and redraw effects establish rivals. G-0001 compares solver depths, −8.6 [−18.1,+1.0], with the timing-matched delivery-benefit revival condition still unmet."
  open: "Whether destroying conditional arm–gripper dependence while retaining both complete trajectory marginals costs at least 15 pp of closed-loop completion on the four-step 12M Plus L10 student under common dispatch."
  reason: "Value objection cleared. Separately predicted gripper timing is a published architectural choice. The product intervention isolates a consequential property that neither the cited joint-training result nor the solver-depth comparison identifies. A marginal-score training contest could retain dependence through shared noise and therefore cannot substitute for this causal comparison. Still open: 'Exposure and task distribution are missing in packet.' The unchanged proposal to 'Measure the fraction of native episodes' provides no measurement. Under coupled execution at least 16 native successful cells must be exposed to permit a 15 pp empirical loss. This remains the independent blocker. Earlier timing and precision conditions carry forward unchanged."
  contribution: "Establish whether matching separate conditional trajectory distributions can sacrifice substantial long-horizon completion, thereby deciding whether compression acceptance must include arm–gripper dependence for this execution contract. A valid loss retires that large-effect requirement within the tested scope."
  repair: "Retain the original marginal-preserving intervention and complete the native-success exposure screen with the existing timing checks. Keep the conclusion scoped to conditional dependence. The value split requires no additional method arms."
  accept_if: ""
```

```searches
searches:
- query: "robot imitation diffusion gripper head separate binary gripper prediction conditioned on observation arm diffusion policy LIBERO decoupled gripper"
  where: "Web and arXiv primary paper, Appendix A.7"
  date: "2026-12-13"
  found: ["arXiv:2612.11015 W-MoE"]
  conclusion: "Independent gripper prediction alongside flow-based motion generation is a published design choice. The thresholded binary head does not implement the proposed stochastic product intervention."
refs:
- id: "arXiv:2612.11015"
  title: "W-MoE: Predictive World-Model-Grounded Routing for Residual Flow Skill Experts"
  url: "https://arxiv.org/pdf/2612.11015"
  verified: true
  checked_at: "2026-12-13"
papers:
- id: "arXiv:2612.11015"
  title: "W-MoE: Predictive World-Model-Grounded Routing for Residual Flow Skill Experts"
  date: "2026-12"
  result: "Independent gripper head predicts binary event timing from policy context. Residual experts modify only six motion coordinates."
  assumption: "Gripper prediction remains separate from residual routing and uses thresholded outputs."
  endpoint: "Architecture and manipulation policy design."
  open: "Whether conditional independence itself reduces completion when both stochastic trajectory marginals are preserved on the distilled Pi policy."
  passage: "Appendix A.7, Design Scope, Gripper outside the experts."
  url: "https://arxiv.org/pdf/2612.11015#page=15"
```