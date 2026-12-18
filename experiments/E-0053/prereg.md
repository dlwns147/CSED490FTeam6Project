# Preregistration — E-0043: is the image of the turned receptacle necessary for N's post-reversal release? (C-0057)

**In plain words**: on the moving-receptacle task our dynamic head N often opens the gripper a few ticks after the
receptacle reverses. We take the exact moments where the opening came from a plan made after the head had seen the
turn, rewind to that plan, and redo it with a picture in which the receptacle kept going straight. If the opening
disappears in a sizable share of cases, the picture of the turn triggers the release (fix: teach release against
counterfactual images); if it stays, the release is decided by something else (arm state, geometry, the stale plan).

- Type: discriminative (simulation diagnostic; no deployment claim)
- Target claims: C-0057 (D2; D3 if supported). Estimand changed from the gate's forward form; see "Premises" (why) and the C-0057 statement update below.
- Depends on: E-0042 (feasibility probes p0-p2, not audited; results/probes/)
- Source: scouts/261213-1100-G7b16 K2; gates Codex PARK strong, Claude PARK moderate (dispositions.md there).
- Gates' open (quoted): Codex "Among eligible F3 N cells, does truthful post-turn target imagery increase executed off-support first releases by more than 10 pp relative to continued-motion imagery through the gripper channel alone, under the truthful executed arm trajectory?" Claude "the paired risk difference in off-support first release, truthful vs continued-motion image, with the arm chunk fixed: >=+10 pp (visual trigger) vs <=0 (stale plan / fresh image helps)".

## Premises (E-0042, development cells, measured, not audited)
- p0: N's inputs are 2 time frames (request tick r and r-1) of 2-camera image features and 8-d state; no action-prefix input; a plan made at r executes from arrival (r+1 or r+2) for 8 ticks.
- p1 (E-0035 N, 200 F3 cells, reconstructed schedule matching stored offsets 200/200): 119 first lifted releases; 65 within 10 ticks after a reversal; 35 of them (17.5% of episodes) produced by a request whose frame is after the reversal, 24 (12%) with both history frames after it; per task 1-8 of 20.
- p2 (19 dev states at the gate's forward population = first post-turn request while held, object >= 7 cm off): no release in any arm within 10 ticks (0/19), gripper chunk values 0.96-0.99 in every chunk, image swap moves the gripper dims by <= 0.021. The forward population has almost no release events, so its +10 pp contrast is near 0 by construction; this prereg moves the contrast to the states where releases actually happen (the necessity of the image for an observed release). Restored replay exact 19/19; re-rendered frames are not pixel-equal to native frames (chunk effect <= 0.025), so the reference arm is a sham re-render, not the native frame. Cost 18.5 GPU-s per eligible pair incl. rejected starts.

## Machine-readable predictions
```predictions
- claim: C-0057
  metric: necessity
  group: sham_minus_continued
  direction: above
  threshold: 0.20
  role: win
  note: "inclusive: WIN iff the lower 95% bound >= 0.20; KILL iff the upper 95% bound < 0.20 (score43.py is the verdict of record)"
  why: "lower >= 0.20 = the turned-receptacle image is necessary for at least a fifth of post-reversal releases; upper < 0.20 = the visual trigger explains too few to be the mechanism or a training target"
```

## Design
- Setting: E-0035's release-stopped F3 v10 (flags exactly as E-0035 / E-0041 / E-0042: E=8, d=2, dauto, dd_mix 0.07, nfe 4, recbelt, rand belt tau 1, v 10, amp 10, rel 0.03), head t2_ours_E35_N.pt.
- Units: fresh F3 v10 episodes, LIBERO-Spatial tasks 0-9, inits from 50 upward (never used: E-0034 5-14, E-0035 0-19, E-0040 30-33, E-0041 20-29/34-43, E-0042 44-49), seed 8000+100*task+init. Per task, episodes run in init order until 15 eligible pairs or 150 episodes, whichever first.
- Eligibility (from the native run only, before any arm): first lifted release at tick t_rel (open command executed while the target is lifted); k* = the request whose chunk produced that open command (logged, not reconstructed); the latest receptacle reversal t_rev < t_rel with t_rel - t_rev in [1, 10]; both history frames of k* after the turn (r_k* - 1 >= t_rev). Snapshot at every request (in-process), kept only for k*.
- Arms, from the restored snapshot at k* (same flow noise for every plan at k*; later requests identical across arms by restored RNG):
  - S (reference): both history frames re-rendered truthfully (sham); execute S's chunk.
  - C (counterfactual): both history frames re-rendered with the receptacle on its straight-line continuation from t_rev (all cameras the policy reads; sim state restored after rendering); execute S's arm dims 0-5 with C's gripper dim 6.
  - Nat (fidelity): restored, no render, executes the native plan (must reproduce the native release).
  - V (secondary, descriptive, for the K1 question; no claim): native frames, state history with st[r-1] := st[r] (zero velocity); execute S's arm dims with V's gripper dim.
- Outcome per arm: Y = 1 if a lifted release (open command executed while lifted) occurs from arrival of k*'s plan until the next plan arrives (<= 10 ticks).
- Rival: release decided by arm/proprio state, geometry or the already-planned motion: Y_C = Y_S (necessity ~ 0).

## Metrics
- Primary: necessity = mean over tasks of the task mean of (Y_S - Y_C) over that task's eligible pairs (equal task weight); 95% percentile interval by task-cluster bootstrap (20,000 draws, seed 20261201), unrounded bounds.
- Analyzer of record: code/score43.py -> results/verdict_record.json. Order: (1) completeness: every eligible pair has S, C, Nat; at least 7 tasks with >= 5 pairs and >= 60 pairs in all -> else no verdict (low yield, reported); (2) validity: branch-state check (policy inputs, qpos, qvel, scheduler) passes for every arm; Nat reproduces the native release in >= 95% of pairs and S in >= 85% -> else no verdict; (3) decision: WIN iff lower >= 0.20 (inclusive), KILL iff upper < 0.20 (strict), else inconclusive. Fixtures in the smoke: planted 50% necessity spread over tasks -> WIN; 0 necessity -> KILL; S fidelity 80% -> no verdict; 6 tasks with >= 5 pairs -> no verdict; interval [0.15, 0.20] -> inconclusive.
- Secondary: Y_S - Y_C restricted to S-release pairs; release offset (object to receptacle) at release in S vs C; reversal direction (toward / away from the carried object) breakdown; gripper chunk values (min over executed ticks) per arm; V necessity (Y_S - Y_V); eligible yield per task and the aggregate share of episodes (exposure); first divergent command S vs C.
- Breakdown: task, reversal direction, wall bounce vs random reversal.

## Decision rule
| Outcome | Interpretation | C-0057 | Next |
|---|---|---|---|
| lower >= 0.20 | the turned-receptacle image is necessary for >= 1/5 of post-reversal releases | supported (necessity form) | value gate a release-supervision method with counterfactual images vs N at matched cost (D2); aggregate ceiling = exposure share x necessity, reported |
| upper < 0.20 | the image does not trigger these releases | refuted -> graveyard | D2 release work moves to arm/proprio state (K1 repair, V arm as its premise) or execution horizon |
| otherwise | inconclusive | open | report; no more units |
| incomplete, low yield, branch-state mismatch, or fidelity below the floors | not scorable | no verdict | rerun / fix tooling, or report low yield |

## Budget
- <= 6 GPU-h on gs09 (4 free GPUs, nvidia-smi checked); wall <= 2 h. No board.

## Pseudocode
```
for task, init in schedule: run N natively, snapshot each request; find t_rel, k*, t_rev; if eligible:
  for arm in S, C, Nat, V: restore(k*); plan with arm's frames/state; execute per arm; Y[arm] = release within window
necessity = mean_task(mean(Y_S - Y_C)); CI = task_cluster_bootstrap(20000, 20261201)   # code/score43.py
```

## Review dispositions
(none yet)
- review_1 (11:23, cxm) blocking D: WIN and KILL share the 20 pp boundary (0 pp gap); precision for release-conditioned units unmeasured; gate asked for off-support releases. Accepted. Action: E-0042 probe p3 (dev cells 300-319) measures off-support yield, fidelity, two-way discordance and cost; the prereg will then be rewritten: primary population = off-support post-reversal-request first releases (on-support as control population), WIN iff lower >= 0.10 and point >= 0.30, KILL iff upper < 0.30, sample size from p3.
