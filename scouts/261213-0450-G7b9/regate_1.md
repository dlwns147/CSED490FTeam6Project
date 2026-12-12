**K1 — REJECT, moderate value.** The revision introduces a genuinely different intervention and addresses the original arm-continuity objection. The decisive remaining problem is that the revised oracle comparison cannot determine whether velocity compensation alone would be preferable. The proposed WIN can select the wrong deployment recipe.

## 1. Resolution of the previous objections

| Earlier objection | Revised response | Judgment |
|---|---|---|
| “The operation is an existing published rule.” | “The contribution is the split-clock release (arm fresh, gripper event scheduled).” | **Resolved.** VREgo becomes a comparator. Independent gripper scheduling is a different intervention. |
| “A continuity-limited arm repeatedly replans before completing its descent.” | “2×2 interaction contrast” with committed-arm-only and whole-chunk execution. | **Substantially resolved.** The four cells can separate the two interventions if the release rule is otherwise identical. |
| “WIN never constrains the oracle result.” | “The oracle-feedforward arm adds <½ of SCR's gain.” | **Still open.** The revised arm measures velocity compensation conditional on SCR. |
| “Compare ... against the strongest cost-eligible adaptive-horizon alternative.” | “SCR vs DVAC as the next matched-cost contest.” | **Still open.** DVAC is incorrectly priced and deferred until after the shipping decision. |
| “Use E-0035's incumbent if it closes the deficit.” | “Run the same arms on that head instead.” | **Resolved in principle.** E-0035 remains running in the supplied records. |
| “50% on 100 cells and 54 failures need denominator reconciliation.” | “Step 0 ... reconcile the 50%/54-failure denominators.” | **Addressed as a preliminary measurement.** The underlying records are missing in packet. |
| “Task-cluster precision and contrast covariance are missing in packet.” | “400 cells ... cluster half-width ≈ 7–9 pp.” | **Still open.** The projection concerns the baseline contrast and does not establish precision for the decisive comparison or interaction. |
| “A straightforward VREgo transfer belongs on the project track.” | “The simpler VREgo rule ships to the project track.” | **Resolved.** The research and transfer decisions are distinguished. |

## 2. Novelty and value

The closest published intervention remains [VREgo, §5.4 and Table 6](https://arxiv.org/pdf/2611.07272). Its commitment rule executes the entire predicted trajectory through opening. On the rewritten-record policy, it improves static two-move completion from 18.0% to 24.8% across 100 development layouts and four noise seeds.

The revised question survives that comparison. VREgo does not establish whether replacing subsequent arm commands while retaining the scheduled opening improves moving-receptacle success.

[IGAC, §3 and Fig. 5](https://arxiv.org/pdf/2612.16123) uses gripper events and interaction evidence to select execution prefixes. The selected prefix remains fixed during execution. That also leaves independent release scheduling open.

The additional searches for separate arm and gripper execution, asynchronous gripper commands, latched opening events and decoupled gripper timing located no verified result settling this comparison.

**Value remains moderate.** A win could change how small dynamic manipulation policies execute discrete events. A valid loss could retire independent release scheduling for this head against a working joint-execution alternative. The proposed comparison supports a useful deployment decision within that scope.

## 3. Decisive objections

### A. Still open — the velocity rival is unidentified

Earlier objection:

> WIN never constrains the oracle result.

Revised clause:

> oracle feedforward added to SCR.

Let \(S\) denote SCR and \(V\) denote oracle velocity correction. The experiment measures

\[
Y(S+V)-Y(S).
\]

The deployment question also requires knowing

\[
Y(V)-Y(S).
\]

The former does not identify the latter without assuming that scheduling and velocity correction have no interaction. That assumption is particularly implausible here because a scheduled opening can prevent a velocity-corrected controller from choosing a better release time.

Consider these hypothetical paired success rates.

| Arm | Success |
|---|---:|
| E8 | 50% |
| Committed-arm-only | 44% |
| Whole-chunk commitment | 54% |
| SCR | 60% |
| SCR + oracle feedforward | 61% |
| E16 | 53% |
| Velocity feedforward alone, unobserved | 70% |

SCR gains 10 pp over E8, beats both commitment comparators by at least 6 pp, and adding oracle velocity gains only 1 pp. Given a sufficiently narrow baseline interval, WIN fires.

A velocity-corrected controller with freely replanned release nevertheless achieves 70%. The observed arms are equally compatible with velocity alone achieving 45%.

**Decision reversed:** the experiment ships SCR when independent velocity correction could be the preferred route.

The KILL branch has the same problem. A gain for SCR plus velocity over E8 cannot establish that velocity alone is effective.

**This is the single objection that would still block adoption if every other objection were fixed.**

### B. Created by this revision — the distance veto changes the intervention

Revised clause:

> the scheduled opening is cancelled only if the gripper-to-receptacle distance exceeds a bound.

The proposed factorial assigns SCR a geometric release safeguard. The other arms have no corresponding safeguard specified.

A policy could improve entirely because it suppresses off-target openings. Scheduled timing could be irrelevant or harmful. The proposed SCR arm could still beat all three factorial alternatives.

The deployed head's source of receptacle position is also missing in packet. A simulator-state distance check would invalidate the claimed zero-cost deployment comparison.

**Decision reversed:** the experiment attributes a geometrically gated release benefit to independent scheduling and selects a controller whose required observation may be unavailable on the board.

The same-arm correction would be to remove the veto and use a common, observable release eligibility convention across factorial arms.

### C. Still open — the strongest eligible comparator is deferred

Earlier objection:

> Compare the resulting deployable method against the strongest cost-eligible adaptive-horizon alternative.

Revised clause:

> DVAC: ≥1 extra sampled denoise per decision if variance-based.

This cost assumption is contradicted by [DVAC, Fig. 2, §3 and Algorithm 1](https://arxiv.org/html/2606.03847v1). DVAC computes variance across intermediate clean-action estimates from a **single inference**. It does not inherently require another sampled trajectory or an additional full head pass.

Whether the four-step Pi head exposes suitable intermediate estimates and whether the variance computation fits its latency remain unmeasured. The proposed extra 27–32 ms charge cannot exclude DVAC.

IGAC's published full text also contains numerical results, despite the revision's abstract-based characterization. Its multiple candidates and interaction-state machinery make matched-cost eligibility uncertain.

Moreover, even E16 is absent from the shipping inequality. An E16 result of 68% in the preceding example would leave WIN unchanged.

**Decision reversed:** SCR ships despite an existing adaptive or uniform execution method providing greater success at eligible cost.

### D. Created by this revision — the interaction is outside WIN

Revised clause:

> The 2×2 interaction contrast in F3 success at 60 s.

The registered interaction is

\[
I=(Y_{\mathrm{SCR}}-Y_{\mathrm{E8}})
 -(Y_{\mathrm{whole}}-Y_{\mathrm{arm}}).
\]

Using the hypothetical observed rates above,

\[
I=(60-50)-(54-44)=0.
\]

Every proposed WIN inequality can pass with zero interaction. Scheduling adds exactly ten points under either arm mode. Fresh arm execution independently adds six points.

This still supports selecting SCR among those four recipes. It provides no evidence that the benefit of scheduling specifically depends on fresh arm corrections.

**Decision reversed:** the experiment endorses a claim about the interaction between replanning clocks when the evidence supports additive effects. A narrower method claim could survive this objection.

### E. Created by this revision — staging exceeds the experiment cap

Revised clause:

> Cost: ~2600 episodes, ≈12-14 GPU-h ... staged.

The specified arms actually require:

| Component | Episodes |
|---|---:|
| F3, 400 cells × six arms | 2,400 |
| F2, 100 cells × three arms | 300 |
| Total | **2,700** |
| Optional preliminary relogging | 34 |

Scaling the author's 2,600-episode projection gives approximately **12.46–14.54 GPU-hours**, or **12.96–15.04 GPU-hours** including preliminary relogging. DVAC would add further work.

The charter imposes a 12 GPU-hour **per-experiment** cap. Staging addresses the four-hour turnaround requirement but does not increase the experiment budget. The proposed first stage omits the oracle arm required by WIN.

**Decision reversed:** a promising first-stage result triggers a decisive comparison that exceeds the authorized resource envelope.

## 4. Precision

At the assumed discordance of 0.30 and a paired gain of 0.08, the projected independent-cell standard error is

\[
\sqrt{(0.30-0.08^2)/400}=2.71\text{ pp}.
\]

For a four-point difference at the same assumed discordance, the corresponding standard error is 2.73 pp and the nominal 95% half-width is 5.35 pp. A four-point observed advantage would therefore include zero under this projection.

The actual contrast-specific discordances, interaction covariance and ten task-level paired differences are missing in packet. The repeated seeds also share initial states. I would not reject on precision alone from these projections.

The revision alternates between four- and six-point superiority requirements. This matters because the shipping and retirement decisions differ between those margins.

## 5. Last-repair determination

`accept_if` must remain empty. Preserving the revised field decision requires observing velocity feedforward without SCR, or replacing an existing arm with that comparison. The matched-cost adaptive comparator and resource accounting also remain unresolved. A same-arm correction cannot meet all objections.

```gate
gate:
- id: "K1"
  verdict: REJECT
  class: moderate
  pattern: "strawman-rival, association-as-mechanism"
  parent: ""
  missing: ""
  searched: "2026-12-13. Reused round-1 searches 'action chunking frequent replanning never commits gripper release postponed receding horizon indecision moving target placement policy', 'VLA dynamic manipulation moving target placement velocity history anticipation action chunking moving receptacle benchmark', and 'visuomotor policy moving target tracking lag error velocity unobservable single frame observation history frame stacking VLA dynamic manipulation 2026'. Revision-only searches: 'decoupled arm gripper asynchronous execution action chunk scheduling release timing gripper event independent horizon VLA', 'gripper action chunk latch gripper command independent arm replanning keep scheduled release', 'decoupling gripper timing arm motion prediction separate gripper actions temporal ensembling', and 'DVAC denoising variance adaptive chunking single pass github inference overhead'. Verified DVAC Fig. 2, §3 and Algorithm 1."
  nearest: "arXiv:2611.07272 §§5.3–5.4/Table 6, arXiv:2612.16123 §3/Fig. 5, arXiv:2606.03847 Fig. 2/§3/Algorithm 1, arXiv:2611.15491 Fig. 2b/RQ4. Internal E-0034 HOLD/inconclusive, E-0033 HOLD, E-0035 running, C-0045 and C-0047 hypothesized. No matching killed parent."
  shown: "VREgo's joint arm-gripper commitment improves static two-move completion 18.0→24.8 on 100 shared development layouts with four noise seeds. IGAC selects a shared interaction-aware prefix. DVAC obtains its variance from intermediate estimates within one inference, invalidating the assumed mandatory extra full head pass. E-0034 establishes an F3 deficit against pi0.5 but does not locate its cause. The revised independent scheduling operation survives the duplicate objection."
  open: "Whether scheduling release independently of fresh arm corrections beats joint commitment, freely replanned velocity compensation and eligible adaptive execution on F3 at matched Pi cost. No located result settles this deployment comparison."
  reason: "STILL OPEN and independently decisive: 'oracle feedforward added to SCR' estimates the conditional velocity gain, leaving velocity alone unidentified. E8 50%, committed arm 44%, whole commitment 54%, SCR 60%, SCR+velocity 61%, E16 53% satisfy WIN given a precise baseline difference, even if unobserved velocity alone achieves 70%. The deployment choice reverses. STILL OPEN: DVAC is incorrectly charged another head inference and deferred, and E16 can outperform SCR without affecting WIN. CREATED BY THIS REVISION: the SCR-only distance cancellation can explain the gain without any scheduling benefit and its board observation source is missing in packet. The proposed factorial interaction equals zero in the counterexample despite WIN. Six F3 arms and three F2 arms require 2700 episodes, projecting 12.46–14.54 GPU-h from the author's rate, or 12.96–15.04 with relogging, before DVAC. Staging does not relax the 12 GPU-h experiment cap. At assumed discordance 0.30 the projected 400-cell paired SE is 2.71 pp for an eight-point gain, while a four-point contrast has a nominal 5.35 pp half-width. Actual cluster precision is missing in packet. The original whole-chunk novelty objection and pure arm-continuity counterexample are substantially resolved. Denominator reconciliation, incumbent substitution and project-track transfer are appropriately acknowledged."
  contribution: "An independently scheduled release that improves moving placement while preserving fresh arm corrections would justify separate execution schedules for discrete gripper events in small dynamic policies. A valid loss would retire that separation for the deployed F3 head against joint commitment or an effective tracking remedy."
  repair: "Identify freely replanned velocity compensation directly, keep release eligibility and geometric information common across factorial arms, require the claimed interaction if retaining the interaction explanation, and include the strongest latency-eligible adaptive execution recipe before selection. Use one superiority margin and a complete within-cap comparison or an explicitly approved higher cap. The decisive velocity comparison requires a changed arm, so the last-repair same-arm exception cannot apply."
  accept_if: ""
```

```searches
searches:
- query: "decoupled arm gripper asynchronous execution action chunk scheduling release timing gripper event independent horizon VLA; gripper action chunk latch gripper command independent arm replanning keep scheduled release; decoupling gripper timing arm motion prediction separate gripper actions temporal ensembling"
  where: "Web and arXiv, revision-only novelty search"
  found: []
  conclusion: "No verified matching result located for scheduling a future gripper opening while replacing arm actions with subsequent chunks on moving-receptacle F3 cells."
  date: "2026-12-13"
- query: "DVAC denoising variance adaptive chunking single pass github inference overhead denoising steps robot"
  where: "arXiv:2606.03847 full text, Fig. 2, §3 and Algorithm 1"
  found: ["arXiv:2606.03847 Denoising Tells When to Replan"]
  conclusion: "DVAC monitors intermediate clean-action estimates from one denoising trajectory. An additional full policy inference is not intrinsic to the method. Pi overhead and four-step applicability remain unmeasured."
  date: "2026-12-13"
refs:
- id: "arXiv:2606.03847"
  title: "Denoising Tells When to Replan: Denoising-Variance Adaptive Chunking for Flow-Based Robot Policies"
  url: "https://arxiv.org/html/2606.03847v1"
  verified: true
  checked_at: "2026-12-13"
papers:
- id: "arXiv:2606.03847"
  title: "Denoising Tells When to Replan: Denoising-Variance Adaptive Chunking for Flow-Based Robot Policies"
  date: "2026-06"
  result: "Full-text implementation clarification. Algorithm 1 computes future-index variance across intermediate clean-action estimates from the final denoising steps of one inference and uses a rolling threshold to select execution length."
  assumption: "Intermediate clean-action estimates are accessible during flow inference."
  endpoint: "Closed-loop task success and replanning frequency."
  open: "Four-step Pi policy variance quality, measured CPU overhead, moving-receptacle performance and independent release scheduling."
  contradicts: "DVAC inherently requires another sampled trajectory or full head pass per decision."
```