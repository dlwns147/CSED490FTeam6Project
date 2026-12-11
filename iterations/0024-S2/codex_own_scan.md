The cancelled E-0022 experiment (expert-versus-learner approach coverage) exposes two gaps in how we diagnose weak instruction following. Its coverage score measures proximity to held-out expert rollouts, and its student and expert queries use information from different points in the control cycle. Both discrepancies are visible in the supplied code. Their effects on measured steering remain unknown. [OBS:experiment/code/score_e22.py] [OBS:experiment/code/rt_eval_e22.py] [OBS:experiment/audit.json] [INFER]

## 1. C-0053 (validity of the expert coverage proxy)

**Question.** Does distance to a single object patch in held-out expert rollouts identify which learner approaches lack comparable examples in the data used to train the frozen Object policy? [INFER]

**Evidence.** The scorer builds its reference bank from eligible held-out expert captures. Within each task and layout, it measures Euclidean distance using a 64-dimensional feature from the third-person camera patch with the largest mask fraction for the canonical task object. On one of the two crossed layouts, the instruction requests the other object. The scorer also accepts a mask with zero visible pixels, for which the maximum-index operation returns the first patch. Its self-match check establishes that a stored feature has zero distance to itself. [OBS:experiment/code/run_capture.sh] [OBS:experiment/code/score_e22.py]

**Scientific significance.** C-0014 (weak instruction steering outside expert training coverage) depends on distinguishing a shortage of relevant supervision from weak prompt use on approaches already represented in training. The reference bank and visibility issues are engineering checks. The scientific question is whether visual similarity in one patch preserves distinctions that matter to the action, such as the gripper’s position and recent motion relative to both objects. A near–far gradient could reflect those distinctions, or miss them entirely. [OBS:knowledge/claims.jsonl] [INFER]

**Closest work.** *What Matters in Learning from Large-Scale Datasets for Robot Manipulation* (`arXiv:2506.13536`) found that camera pose and spatial arrangement matter for aligning demonstrations to a target task. That result motivates checking what visual proximity measures here. The paper’s dataset-composition and retrieval experiments leave open whether a single patch ranks training coverage for a particular moving decision under two competing instructions. [FACT:2506.13536] [INFER] [Saxena et al.](https://arxiv.org/abs/2506.13536)

**Cheapest test and non-problem criterion.** Verify the frozen checkpoint’s training manifest, then use the same learner decisions to compare the published scorer’s near–far assignments with distances to verified training examples at the policy’s observation time. Within task and layout, control reference-bank size, report invisible masks and which object was requested, and independently check agreement with gripper-to-object geometry and recent motion. Compute ranks before examining steering outcomes. The proxy concern would be minor if the qualified comparisons agree within a prespecified tolerance in both layouts and preserve the estimated steering contrast. The inventory and rank comparison cost **0 GPU-hours and 0 board-hours** if the necessary records exist. Feature extraction or recapture remains unpriced until the inventory establishes what is missing. [OBS:experiment/code/score_e22.py] [INFER]

## 2. C-0054 (observation age and measured name steering)

**Question.** With the same executed action prefix, does observing the scene at request time versus plan arrival materially change how strongly the frozen Object policy steers toward the requested object? [INFER]

**Evidence.** The capture queries the student using the images and robot history saved when the plan was requested. It queries the scripted expert using live simulator poses at plan arrival and computes both target bearings there. The configured gap is two 50-millisecond control steps, or 100 milliseconds. The expert query also starts a fresh controller phase for each name. These choices establish a difference in information and controller state within the assay. The supplied results contain no estimate of the effect of either difference. [OBS:experiment/code/capture.jobs] [OBS:experiment/code/rt_eval_e22.py] [OBS:experiment/poc.md]

**Scientific significance.** The timestamp discrepancy in the assay is an engineering issue. The underlying question concerns what the policy can infer about the state where its command will first execute. An expert with direct access to that state can establish that a target-directed command is feasible there. Whether the frozen student can produce that command using the observations available when inference began is an empirical question. This extends C-0025 (whether a name swap redirects the first moving command at the recorded timing) by varying observation age while holding execution timing fixed. [OBS:knowledge/claims.jsonl] [INFER]

**Closest work.** *VLASH: Real-Time VLAs via Future-State-Aware Asynchronous Inference* (`arXiv:2512.01031`) studies the mismatch between prediction and execution time and reports results using a projected execution-time state. *Robust Asymmetric Learning in POMDPs* (`arXiv:2012.15566`) shows why an expert with more information can give actions that are poorly suited to a partially observing learner. Together these papers motivate the comparison. They leave open whether 100 milliseconds of observation age materially changes paired name steering in the frozen Object checkpoint. [FACT:2512.01031] [FACT:2012.15566] [INFER] [Tang et al.](https://arxiv.org/abs/2512.01031), [Warrington et al.](https://arxiv.org/abs/2012.15566)

**Cheapest test and non-problem criterion.** Check for reusable records with both camera histories, robot state, executed prefix, and original policy noise at both timestamps. On a paired pilot, first reproduce the factual command from the request-time record. Then change only the observation timestamp while holding the checkpoint, both prompts, shared noise, execution index, and scoring pose fixed. Report the first executable action and the net executable pre-close command separately. Re-indexing the fresh-observation query from its first action is a sensitivity check, since the frozen head normally predicts a chunk starting at its input timestamp. A tightly bounded small paired effect across both layouts would make observation age a minor explanation on the sampled approaches. An effect would establish sensitivity in this checkpoint. Showing a fundamental information limit would additionally require cases with indistinguishable request-time inputs and executed prefixes but different appropriate commands at arrival. Estimate **0.3–0.5 GPU-hours and 0 board-hours** for a saved-state pilot, using the cancelled preregistration’s replay budget as a planning estimate. Input availability and recapture cost remain unknown. [OBS:experiment/prereg.md] [OBS:experiment/code/rt_eval_e22.py] [SPEC]

## Audit and ranking

The audit records a failure, and the later project state records the principal investigator’s cancellation. The scorer uses one action where the locked design requires a net executable chunk, and it matches bearing ranges without matching incoming direction. The capture also checks a first-close flag that the supplied jobs leave unpopulated by omitting trace mode. The reported synthetic checks do not exercise these conditions. The coverage hypothesis stays open. [OBS:experiment/audit.json] [OBS:STATE.yaml] [OBS:experiment/prereg.md] [OBS:experiment/code/score_e22.py] [OBS:experiment/code/rt_eval_e22.py] [OBS:experiment/code/capture.jobs] [OBS:experiment/exec_stdout.md]

1. **Expert coverage proxy first.** The reference-set and visibility issues are directly inspectable. A records-only check could establish whether the original coverage comparison was capable of answering its question. [INFER]
2. **Observation age second.** It has broader implications for interpreting board-timed grounding, with a higher check cost because it requires two observation histories and a reproduced factual command. [INFER]
3. **Existing work retains its scope.** C-0013 (recent-motion substitution) and C-0015 (usual-slot attraction) still need opposing histories at matched geometry. C-0028 (repeatability of board–simulation disagreements) and C-0050 through C-0052 (run variation, schedule effects, and inference implementation effects) still need independent repeats before attribution. The latest board note reserves the Pi for E-0029 (paraphrase-head evaluation). [OBS:prev/synthesis.md] [OBS:STATE.yaml] [INFER]

```claims-jsonl
{"op":"add","id":"C-0053","kind":"question","title":"Validity of the expert coverage proxy","statement":"Does proximity to a single canonical-object image patch in held-out expert rollouts identify which crossed Object approaches lack comparable decision states in the frozen student's actual expert training data?","status":"open","evidence":[{"type":"log","ref":"experiment/code/score_e22.py"},{"type":"log","ref":"experiment/code/run_capture.sh"},{"type":"citation","ref":"arXiv:2506.13536"}],"parents":["C-0014"],"predictions":["If the proxy misrepresents training coverage, some learner approaches assigned to a near or far group change groups when the reference bank is restricted to verified training examples or when visibility and matched gripper-to-object geometry are checked."],"falsified_by":"The proxy concern would be minor on the sampled panel if qualified held-out-bank assignments agree with verified training-bank comparisons and preserve the steering contrast within prospectively specified tolerances in both layouts.","source":"codex"}
{"op":"add","id":"C-0054","kind":"question","title":"Observation age and measured name steering","statement":"At a fixed execution schedule and executed prefix, does switching the frozen Object policy from request-time to arrival-time observations materially change the effect of the requested object name on its executable pre-close command?","status":"open","evidence":[{"type":"log","ref":"experiment/code/rt_eval_e22.py"},{"type":"log","ref":"experiment/code/capture.jobs"},{"type":"citation","ref":"arXiv:2512.01031"},{"type":"citation","ref":"arXiv:2012.15566"}],"parents":["C-0025","C-0014"],"predictions":["If observation age materially affects grounding, qualified replay on identical approach decisions shows a paired difference in prompt-directed steering when only the observation timestamp changes."],"falsified_by":"A paired interval that excludes a prospectively defined material effect in both layouts, after reproducing factual commands and checking action indexing, would make observation age a minor explanation on the sampled approaches.","source":"codex"}
```

```refs-jsonl
{"id":"arXiv:2506.13536","title":"What Matters in Learning from Large-Scale Datasets for Robot Manipulation","verified":true,"found_title":"What Matters in Learning from Large-Scale Datasets for Robot Manipulation","added_iter":24}
{"id":"arXiv:2512.01031","title":"VLASH: Real-Time VLAs via Future-State-Aware Asynchronous Inference","verified":true,"found_title":"VLASH: Real-Time VLAs via Future-State-Aware Asynchronous Inference","added_iter":24}
```

~~~brief
The audit failed for E-0022 (the expert-versus-learner approach comparison), and the experiment was cancelled. Code inspection found two issues. The coverage score used a single image patch from separate expert rollouts, and the scripted expert could see the simulator state 100 milliseconds after the student’s observations were taken.

We don’t know yet whether either difference changes the steering result. The cheapest check for C-0053 (validity of the coverage score) is to compare the recorded scores with verified training examples, which takes no new accelerator time if the records are available. For C-0054 (effect of observation age on name steering), first check whether both observation histories were saved. If they were, replay both timestamps with the same policy, actions already executed, and sampled noise.

Verified papers establish that demonstration alignment and observation age can matter in robot control. Their effects on this policy remain unmeasured. The Raspberry Pi is reserved for E-0029 (the paraphrase-head evaluation).
~~~

```vote
next: D
focus: [C-0053, C-0054]
reason: "Verify which training and replay records exist, then design the smallest comparisons that can establish whether the coverage score and observation age change the interpretation of weak name steering."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```