```plan
goal: "D1"
question: "Can one more round of pi0.5 rollouts under all seven LIBERO-Plus families and paraphrased instructions raise the overall success of the Object head on the board?"
theory: "perturbed-teacher rollouts gave the largest gains on every suite (docs/PI_RESULTS.md, BCall: +15 to +31), and paraphrases gave Spatial +7.1 points overall on the board (E-0029). The Object head has had the first and not the second. The gap left to the teacher bounds what copying it can give: 7.6 points on Object, about 3 on Spatial"
method: "none"
baseline: "the Object head in use, 81.0% on the board and 79.0% in simulation on 105 cells; a copy of it trained for equal updates on its old data; pi0.5 88.6% and released TurboVLA 60.0% in simulation on the same cells"
measures: "overall success, equal weight on the seven LIBERO-Plus families, is the only success criterion; families, tasks, clean success and latency are reported beside it; confirmed: the user, 2026-12-19, overall success is what matters"
prediction: "+4 to +6 points overall, mostly Language. Rival: the added data only reshuffles failures, 0 +/- 2 points"
steps:
- {id: S1, kind: "probe", does: "from stored results only: for Object and Spatial, paired cells pi0.5 solves and our head in use does not, by family, task and stage, as the largest overall gain copying can give; the Language share; unused variants for training and for a fresh panel; panel size at which a 5-point overall gain is seen with tasks resampled once", advances: "theory", branches: ["Object offers at least 5 points and a feasible panel sees them -> S2", "only Spatial does, neither does, or no panel sees it -> replan"], cost: "0 GPU-h / 1 call"}
- {id: S2, kind: "prereg", does: "register overall success as primary against the head in use and the equal-update copy; uniform rollouts and rollouts weighted to the head's current failures as the two candidates; fresh cells, clean success within 3 points, p95 within 100 ms, board rules", advances: "design", branches: ["review passes -> S3", "a validity or inventory objection stands -> replan"], cost: "0 GPU-h / 2 calls"}
- {id: S3, kind: "first_test", does: "collect, train, and screen in simulation at board-measured delays; freeze one winner", advances: "test", branches: ["the winner's overall gain has a lower bound above 0 against the head in use and beats the copy -> S4", "otherwise -> replan"], cost: "12 GPU-h / 3 calls"}
- {id: S4, kind: "first_test", does: "run winner and head in use on the Pi on the locked paired panel", advances: "test", branches: ["overall gain confirmed -> stop", "otherwise -> replan"], cost: "12 board-h / 2 calls"}
caps: {scouts: 0, derivations: 0}
running: "E-0058 p1 goes on; gs09 GPUs 4-7 are free"
failed_before: ["paired camera views on LIBERO-10: overall level, E-0057 p2", "recovery data on LIBERO-10: no gain, E-0032"]
against: ["the layout fix did not carry over to LIBERO-Plus layouts with distractors: Object -10.0 [-23, +3], docs/PI_RESULTS.md", "the Object figures are old and rest on 105 cells"]
alternative: "Spatial robot starts (plan 1219-0452-D1): all nine failures repaired would be 4.3 points overall, and pi0.5's own overall level is about 3 points above ours"
answer: "Yes: overall success decides. The robot-start figure becomes a breakdown line. The suite is chosen by how much overall success can still rise"
```
