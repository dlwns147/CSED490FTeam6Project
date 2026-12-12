**K1 — REJECT, incremental.** The revision fixes the original comparator and leakage objections. The surviving question is whether adding conventional photometric augmentation to an existing calibration recipe improves one deployment. It also introduces a decision rule that can select an inferior artifact.

### Earlier objections

| Earlier objection | Revised clause and judgment |
|---|---|
| “Ordinary visitation mismatch can satisfy both localized replay error and a recalibration gain.” | **Resolved.** “WIN is D − B” directly compares augmented and representative student-visited calibration under the same compiler settings. |
| “The combined intervention cannot distinguish that account from photometric clipping.” | **Resolved for the method comparison.** The revision makes clipping a secondary measurement and explicitly drops causal attribution. |
| Calibration frames drawn from evaluated families introduce leakage. | **Resolved.** B uses “training-distribution frames (not LIBERO-Plus frames)” and D applies generic augmentation independently of the renderer. |
| The strongest vendor recipe could recover the same gain. | **Resolved in principle.** B now includes high-level optimization and fine-tuning. Actual execution of that recipe remains unverified. |
| “The proposed float-gap ceiling additionally assumes without evidence that float upper-bounds recalibrated success.” | **Still open.** The replacement rule stops when the “shortfall against π0.5 [is] below 8 pp.” The teacher is likewise an unestablished upper bound. |
| The simulation backend and family-level deficit were unknown. | **Partly resolved.** Direct board comparisons remove dependence on the simulation backend. The incumbent manifest and family-specific headroom remain missing in packet. |
| Replay should precede the expensive contest. | **Resolved as a screening procedure.** The revision appropriately limits a flat replay result to a feasibility finding. |
| Clustered precision was unverified. | **Still open.** The revision acknowledges the uncertainty without measuring it. This is not the basis of rejection. |

### Value of the replacement question

The closest prior operation is [arXiv:2508.19600, Tables I–II](https://arxiv.org/html/2508.19600v2), which already compares mixed degraded and clean calibration under INT8 deployment. It finds inconsistent robustness benefits.

A newly checked [Sensors paper, calibration ablation](https://www.mdpi.com/1424-8220/26/23/7472) likewise compares representative INT8 calibration with added degraded training copies. Real-occlusion accuracy decreased from 58.75% to 55.00%. Its endpoint is hazard recognition, and the augmented calibration set is larger. It does not settle this manipulation comparison.

[Quantizing in the Loop, calibration Hessian ablation](https://arxiv.org/html/2611.30178v1) already establishes the importance of representative policy visitation in another closed-loop setting.

These results leave the exact Hailo manipulation outcome open. However, the revision has dropped the original explanatory question, and its remaining intervention is conventional brightness, contrast and colour jitter applied to half the calibration rows. The mechanism imposes no additional requirement on WIN. A gain from ordinary augmentation-induced regularization during compiler fine-tuning would qualify equally.

**Created by this revision — incremental contribution.** The author explicitly calls this “a method contest between compile recipes at matched latency.” The surviving result selects an existing calibration configuration for this checkpoint. It neither establishes a new calibration principle nor determines whether compilation should replace retraining, which is absent from the contest. That distinction changes the allocation decision from a research-track contribution to a potentially useful project-track comparison.

### Decisive design defects

**Created by this revision — WIN can select an inferior artifact.**

The revised rule says “D − B ≥ +8 pp ... D becomes the compile recipe.” It imposes no corresponding superiority requirement against A.

Consider the following possible paired results, with the same pattern distributed across all ten tasks and identical outcomes on the remaining families.

| Recipe | Photometric successes | Success rate |
|---|---:|---:|
| A — incumbent | 160/180 | 88.9% |
| B — vendor | 130/180 | 72.2% |
| D — augmented | 150/180 | 83.3% |

D beats B by 11.1 points with a positive task-cluster lower bound when each task contributes the same difference. Yet D loses to A by 5.6 points. The proposed WIN ships D. The proposed KILL simultaneously retains A because both challenger effects against A are below five points with sufficiently narrow intervals.

This counterexample reverses the actual deployment decision. It is the **single design objection that independently blocks adoption**, even if the remaining feasibility issues are addressed.

**Still open — invalid teacher ceiling.** Suppose A achieves 85%, π0.5 achieves 90%, B achieves 84% and D achieves 94%. Step 0 stops despite a ten-point D−B improvement and a nine-point D−A improvement. Only the success ceiling of 100% supplies an assumption-free upper bound for a particular comparator.

**Created by this revision — inconsistent target population.** The hypothesis predicts gains on “lighting and background” and says noise “does not improve.” The primary comparison nevertheless uses “90 photometric cells.” Lighting and background supply 60 cells. With equal family weights and zero noise benefit, an eight-point pooled improvement requires twelve points on the two predicted families. At 15% projected discordance, 120 paired draws on those two families give an approximate independent half-width of 6.9 points, compared with 5.7 points on 180 draws. Neither projection establishes clustered precision.

The 1,260 board episodes project to 3.82 hours at E-0031 throughput, or approximately 4.82 hours including replay. [Hailo’s deployment guide](https://github.com/hailo-ai/hailo-apps/blob/main/doc/developer_guide/retraining_example.md) documents optimization fallback without a GPU, and [Hailo community compiler logs](https://community.hailo.ai/t/custom-yolo-model-missed-detections-on-hailo8/18411) distinguish calibration-set size from fine-tuning-set size. The effective settings and GPU cost of both builds remain unverified. I do not reject on resource grounds.

Because this is the last repair and the replacement question is incremental, `accept_if` remains empty.

```gate
gate:
- id: "K1"
  verdict: REJECT
  class: incremental
  pattern: "knob"
  parent: ""
  missing: ""
  searched: "Reused 2026-12-13 'Same Policy, Different Artifacts Hailo calibration policy success', 'int8 post-training quantization calibration data distribution shift corruption robustness lighting activation clipping 2026', 'quantization calibration states closed-loop policy compounding error on-policy calibration data robot int8 2026' and previously opened internal records. New 2026-12-13 searches 'Hailo 8L model optimization level 4 1024 2048 finetune GPU DFC calibration', 'hailo-ai optimization_level finetune 2048 hailo8 calibration', 'photometric jitter brightness contrast augmented calibration post training quantization robot policy Hailo INT8 manipulation closed loop LIBERO', 'calibration brightness post training quantization augmentation robustness INT8 photometric jitter calibration data vision models'."
  nearest: "arXiv:2508.19600v2 Tables I–II clean versus mixed degradation calibration; Sensors 26(23), 7472, calibration variants V1–V3; arXiv:2611.30178 calibration Hessian ablation; Hailo retraining_example.md GPU fallback and community thread 18411 calibration/finetune logs. NeurIPS2026-WS-170031 abstract in packet, primary methods inaccessible. C-0028 open, C-0044 hypothesized, E-0025 audited HOLD, E-0029 audited PROMOTE, E-0031 done. G-0007 and G-0004 concern different interventions."
  shown: "Mixed degraded calibration is already an established operation with inconsistent INT8 detector benefits. The Sensors calibration ablation reports representative versus added-degradation real-occlusion accuracy of 58.75% versus 55.00%. Representative on-policy calibration improves ultra-low-bit GR00T Plus success from 55.9% to 57.5%. These populations, compiler paths and endpoints differ from the proposed contest. No cited result establishes D minus B on this deployment."
  open: "Whether conventional photometric augmentation of representative calibration rows improves closed-loop Hailo-8L placement success over the matched vendor recipe and the deployed incumbent. The exact outcome remains open. The original causal attribution and the comparison against retraining have been dropped."
  reason: "The revision resolves visitation confounding, test-family leakage and the weak vendor comparator in principle. Created by this revision: the remaining contribution chooses among existing calibration configurations, with clipping secondary and no mechanism-specific requirement for WIN. Created by this revision, independently fatal design objection: 'D becomes the compile recipe' whenever D beats B by eight points, even when A is superior. A=160/180, B=130/180 and D=150/180 with identical task-level differences and unchanged other families satisfies WIN while D loses 5.6 points to A and KILL also retains A. Still open: replacing the float ceiling by the teacher ceiling preserves the unsupported upper-bound assumption. Created by this revision: the 90-cell endpoint includes noise despite the explicit no-gain prediction, requiring twelve points on lighting/background if noise is unchanged. Board time projects to 3.82 hours plus replay. Effective compiler settings, GPU cost and clustered precision remain missing in packet. Rejection rests on contribution and selection logic, not a precision extrapolation."
  contribution: "A win would select generic photometric augmentation for this checkpoint's compiler workflow. A valid loss would retire that augmentation recipe on this panel. Neither outcome establishes a new calibration principle or resolves the stated choice between compilation and retraining."
  repair: "A research-track replacement must derive a calibration intervention from a demonstrated failure that predicts when conventional representative calibration and generic augmentation fail, and test that prediction against the strongest matched alternative. For the existing project-track comparison, require the selected challenger to outperform the incumbent, make WIN and KILL mutually exclusive, remove the teacher ceiling, and align the primary population with the photometric prediction."
  accept_if: ""
```

```searches
searches:
- query: "Hailo 8L model optimization level 4 1024 2048 finetune GPU DFC calibration; hailo-ai optimization_level finetune 2048 hailo8 calibration"
  where: "Hailo Community and official Hailo GitHub"
  found: ["hailo:community-18411", "hailo:retraining-example"]
  conclusion: "Compiler logs distinguish effective calibration and fine-tuning rows. GPU availability can change effective optimization. The project graph's strongest supported recipe remains unverified."
  date: "2026-12-13"
- query: "photometric jitter brightness contrast augmented calibration post training quantization robot policy Hailo INT8 manipulation closed loop LIBERO; calibration brightness post training quantization augmentation robustness INT8 photometric jitter calibration data vision models"
  where: "Web, arXiv, MDPI"
  found: ["doi:10.3390/s26237472", "arXiv:2611.30178"]
  conclusion: "Degradation-augmented representative calibration has been compared in INT8 perception. No retrieved result settles the proposed fixed-row Hailo manipulation contest."
  date: "2026-12-13"
refs:
- id: "doi:10.3390/s26237472"
  title: "IoT-Based Hazard Detection Utilizing Degradation-Aware Learned Multimodal Fusion"
  url: "https://www.mdpi.com/1424-8220/26/23/7472"
  verified: true
  checked_at: "2026-12-13"
- id: "hailo:community-18411"
  title: "Custom Yolo model missed detections on Hailo8"
  url: "https://community.hailo.ai/t/custom-yolo-model-missed-detections-on-hailo8/18411"
  verified: true
  checked_at: "2026-12-13"
- id: "hailo:retraining-example"
  title: "Hailo Apps retraining example"
  url: "https://github.com/hailo-ai/hailo-apps/blob/main/doc/developer_guide/retraining_example.md"
  verified: true
  checked_at: "2026-12-13"
papers:
- id: "doi:10.3390/s26237472"
  title: "IoT-Based Hazard Detection Utilizing Degradation-Aware Learned Multimodal Fusion"
  date: "2026"
  result: "Real occlusion accuracy was 58.75% with 150 class-stratified calibration inputs and 55.00% with those inputs plus 150 degraded copies. Percentile calibration reached 57.50%."
  assumption: "Static ONNX Runtime INT8 MobileNetV2 embeddings and multimodal hazard recognition. Augmented calibration doubles the input count."
  endpoint: "Real-occlusion classification accuracy and validation embedding cosine"
  open: "Fixed-row generic photometric augmentation for a Hailo-8L closed-loop visuomotor policy."
```