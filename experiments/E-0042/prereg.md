# Preregistration — E-0042: feasibility of the controlled post-reversal imagery contrast (C-0057)

**In plain words**: on the moving-receptacle task our head often lets go of the object right after the receptacle
turns around. One idea is that *seeing* the receptacle turn back makes the head think it is lined up and open the
gripper. Before testing that, this check measures (1) whether the head can even sense its own arm speed (needed to
judge a rival idea), (2) whether those early openings were generated after the head saw the turn at all, and how
often eligible moments occur, and (3) whether we can replay one moment with two different images exactly and cheaply.
It gives no answer to the question itself.

- Type: feasibility check (PARK from both gates; PROCESS "Continuations and PARK")
- Target claims: C-0057 (D2; D3 if supported). p0 also serves the repair of batch-16 K1 (rejected by Codex, PARK by Claude).
- Source: scouts/261213-1100-G7b16 K2 (codex #1). Gates: Codex R1 PARK strong; Claude R1 PARK moderate.
- Gates' open (quoted): Codex "Among eligible F3 N cells, does truthful post-turn target imagery increase executed off-support first releases by more than 10 pp relative to continued-motion imagery through the gripper channel alone, under the truthful executed arm trajectory?" Claude "the paired risk difference in off-support first release, truthful vs continued-motion image, with the arm chunk fixed: >=+10 pp (visual trigger) vs <=0 (stale plan / fresh image helps)".

## Missing facts and decisions, as the gates wrote them
Codex: "Use the E-0035 N timestamp and queue census plus the reserved <=1 GPU-h paired replay pilot to measure task-specific eligible yield, executable post-turn commands, replay fidelity, discordance, task variation and collection time including rejected starts. Proceed if these support a projected task-cluster half-width below 10 pp within 11 remaining GPU-h and four hours total, with meaningful episode coverage. Retire the D2 explanation if informative updates arrive too late or coverage precludes the claimed aggregate impact. Hold the screen if measured precision or throughput fails the cap."
Claude: "the share of first lifted releases within 0.5 s after a reversal whose open command came from a query whose observation was taken after the reversal ... If that share is high and eligible states are >=10% of F3 episodes: run the paired screen ... If almost all opening commands were queued before the first informative post-reversal image: REJECT; the stale plan wins". Claude also: WIN/KILL must be resolvable with 10 task clusters (pilot's measured discordance shows a 15-20 pp effect resolvable, or use 'lower bound > 0 and point estimate >= 10').
Claude (K1): "does the deployed head get any input that carries arm velocity (state history, or conditioning on a prefix of earlier actions under async E8)?"

## Probe p0 (code reading, no GPU)
Inputs of the deployed E-0035 N head and the async E8 loop: which inputs could carry arm velocity (proprio history length, action-prefix conditioning / inpainting, image history), and which observation timestamp each request uses.

## Probe p1 (existing traces, no new episodes)
On the E-0035 N 200-cell F3 v10 cohort (successes and failures) — re-run with the logging needed only if the stored traces cannot give it, as development cells: for every episode, the first lifted release, the query (request index, source-frame tick) that generated its open command, reversal ticks, and queue state. Report: (a) share of first releases within 0.5 s after a reversal; (b) of those, share whose open command came from a query with a post-reversal source frame; (c) eligible exposure: episodes with a reversal toward the carried object, object held, no earlier lifted release, object outside support at the first informative post-turn query whose output can execute within 10 ticks, as a fraction of all episodes, per task.

## Probe p2 (<= 1 GPU-h, development cells only: fresh keyed inits not in E-0034/E-0035/E-0040/E-0041 panels)
At up to 20 eligible states (2 per task where possible): restore state; render (i) the true frame, (ii) a sham re-render of the true frame, (iii) the continued-motion frame (receptacle moved to its straight-line continuation; all affected cameras); generate chunks with the same flow noise; branch A executes the truthful chunk, branch B the truthful arm coordinates with the gripper sequence from (iii); run to the first release or 10 ticks. Record: sham vs native agreement (chunk max diff, outcome), restored-vs-native replay agreement, discordance between A and B, first divergent command, GPU-s per eligible pair including rejected starts.
Project: task-cluster half-width for 200 pairs from measured discordance and task spread; total GPU-h and wall.

## Decision rule
| outcome | Next |
|---|---|
| p1(b) almost all (>= 90%) openings from pre-reversal frames | stop: C-0057 retired at feasibility (stale plan); D2 moves to execution horizon |
| p1(c) eligible exposure < 10% of F3 episodes | stop: aggregate impact below 10 pp; C-0057 parked as low impact |
| p2 sham or replay not faithful | tooling fix (not a park) |
| projected half-width cannot resolve +10 vs 0 within 11 GPU-h / 4 h | hold; record feasibility hold |
| all hold | write the paired-screen prereg (WIN/KILL set to what 10 clusters resolve) -> review |

## Budget
p0, p1: CPU / logs (a re-run with added logging, if needed, counts inside p2's cap). p2 <= 1 GPU-h on gs09 GPUs; no board.

## Probe p3 (added 11:30 after E-0043 review_1 blocking issue; <= 1.5 GPU-h, development cells only)
Review_1 of E-0043 (quoted): "Replay the native, truthful-render and continued-motion arms on existing development episodes selected by the two-frame rule. Log support at release, executed gripper values and both directions of paired discordance by task. Measure fresh-cell yield and GPU time including rejected starts at the intended native rollout cap, then project decision precision under the registered episode and GPU caps."
Cells: tasks 0-9 x inits 300-319 (200 dev episodes; never used elsewhere), N head, F3 v10 flags as E-0042. Native run with logged request ticks and the request k* that produced the first lifted open command; stop the native run 10 ticks after the first lifted release (or success / 1200 ticks).
Eligible: k*'s two history frames after the latest reversal before the release, release within 10 ticks of that reversal. Split: off-support (object xy >= 0.07 m from the receptacle at release) vs on-support.
Arms at the restored k* snapshot (same flow noise): Nat (no render, native plan), S (truthful re-render, both frames), C (continued-motion re-render, both frames; arm dims from S, gripper dim from C), V (native frames, state frame r-1 := r; arm dims from S, gripper from V).
Record per unit: support class, Y per arm (lifted open executed in the plan window), min executed gripper value per arm, task. Report: eligible yield per task and by support class per episode started; Nat and S reproduction of the native release; S-C and S-V discordance in both directions by support class and task; GPU-s per episode incl. rejected; projected task-cluster half-width for necessity among off-support units at 1500 episodes / 6 GPU-h.
