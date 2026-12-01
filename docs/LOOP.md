# How the loop works

Every tick reads this file first, then [QUEUE.md](QUEUE.md). The loop may edit this file. Each change goes in the change log at the bottom, with the reason.

Start: `/loop` (no prompt; self-paced). The loop **never stops on its own** (user, 2026-11-17). A NO-GO closes a direction, not the loop. When it is blocked on the user, it pings once and keeps working on the next item.

## 0. Research standards, scope and reporting (adapted 2026-11-22 17:54 UTC from the user's prompt guide; these override older wording below)

**Research standards**
- Every number reported must come from a named run (batch ID + path, e.g. `g121/ours_grel_rand_v10_s0`) or analysis script output. If there is no log for it, say "unmeasured".
- Compare against the baseline under the same seeds (scene and belt), belt rule, exclusion rule and episode budget. Report variance across seeds or clusters (cluster-bootstrap CI) whenever there is more than one.
- Never tune or select on the evaluation seeds (1000-8000, init states 0-19). Training / collection uses init states 20-49 and belt seeds ≥ 11000. A choice made by looking at evaluation results is labelled post hoc.
- Before any batch > 2 GPU-hours or > 100 jobs: state the hypothesis, the expected result, and what would falsify it (in the launch note). A rule fixed at launch is binding (§4c.3).

**Scope**
- Deliver what the user asked for, at the scope they intended. Make routine judgement calls myself. Check in only when different readings would lead to materially different work.
- If I conclude the ask is mistaken or a better approach exists, say so in one sentence and keep going with the task as asked; don't quietly narrow, widen or transform it.
- Finish the whole task, not the easy part. If something can't be completed, do the rest and state plainly what is missing and why.

**Reporting**
- Lead with the result: what changed, by how much, how confident. Then the details.
- Write for a collaborator who wasn't watching: no private shorthand or invented labels. Batch IDs only as references, not as the explanation.

**Reviews (replaces "verify / double-check" style rules)**
- Independent reviews stay, but as an evidence standard, not a request to re-check. The reviewer is asked to list *every* issue with a confidence (high / medium / low) and a severity (H / M / L); filtering happens afterwards.
- Never "only report serious issues".
- At most 1 review subagent per ~6 h plus one before any headline rewrite, and at most 2 subagents running at once.

**Project state lives in files:**
- hypotheses and runs: QUEUE.md;
- critiques: CRITIQUE.md;
- decisions and ticks: REVIEW.md;
- claims: the README claims table.

Each tick reads them; conversation memory is not relied on.

## 1. Scoreboard: what the loop is trying to move

The headline numbers for the presentation. A tick that changes none of them, and cannot lead to a change, is housekeeping, not progress.

| Cell (recipe `x4dn3` + `si3v` head, 3 seeds, delay 2, scene seeds 1000-4000) | Now | Since |
|---|---:|---|
| still | 92.5 | g69 (si3v; 4 scene seeds) |
| back-and-forth 5 cm/s | **75.4** (was 70.4) | g69 (si3v) |
| random 10 cm/s | 55.2 (si2 56.0) | g69 / g60 |
| Pi, whole policy per decision | ~34 ms | pi_loop |
| Student encoder on chip | 9.6 ms/frame | final |

Open threats to the headline: real-camera blur (Q1, teammate); it now also decides between the `si3v` and `si2` heads (Q20: si3v loses 6 points under 1.5 px blur on still objects). The belt model is harsh (Q15): moving numbers are a lower bound, and switching the benchmark awaits the user (Q18: the ranking holds under both rules, so the decision only changes absolute numbers). The new head runs on the Pi (Q25: 35 ms, same success). SmolVLA in the current setup: done (Q12).

## 2. Picking the next item (in this order)

0. **Two tracks, one item each in flight.** *Improve*: moves a scoreboard cell. *Deliver*: makes the presentation true and current (results page, figures, Pi check, deck). The deliverable is the presentation, so the deliver track is never empty.

1. **Expected value first.** Each item states its ceiling (most points it could add to a scoreboard cell), a probability of success, and a cost in GPU hours; value = ceiling × probability / cost. The probability comes from the ledger (§8), not from hope: the hit rate so far is 1 adopted fix in 9 improvement attempts. Items that can add at most ~5 points wait unless they are nearly free.
2. **Presentation path.** Prefer items whose answer changes a headline claim or figure.
3. **One probe per mechanism.** After one diagnostic, the next item on that mechanism is a fix, or the mechanism is closed. No third probe.
4. **Bold over incremental.** At least one item in the queue attacks a root cause (data, objective, architecture), not a symptom.
5. **Demonstrators:** a new demonstrator (scripted expert, replay) that doesn't beat the student on its first moving-belt run gets one fix attempt, then is parked.
6. **Blocked on the user: prepare both branches** so the decision costs no time when it comes (Q18 did this for the belt rule). Never pick the branch for the user.
7. **Keep both resources busy.**
8. **Never idle (replaces the idle rule, which left the GPUs empty for 11 h on 2026-11-18/19; the user called it "no important progress").** A user decision blocks only the items that need it. Reversible choices take a stated default with a deadline ("if no answer by X, I do Y"). The improve track always has a running item.
9. **Method diversity.** The queue must hold items from at least two different method families. If the last 3 improve items came from one family (2026-11-18: four self-imitation variants in a row), the next one must come from another (RL with the true reward, a new action representation, new data). A family is closed when 2 of its variants fail, not 4. While a batch runs on the GPUs and CPUs, the loop builds the next item (code, scripted expert, analysis). It does not idle on a heartbeat.

## 3. Before launch

**Launch only through `rt_gate/launch.py NAME [--base B.jobs] [--smoke N] [--after X.done]`.** It refuses to launch unless the job list is clean, then writes `NAME.preflight`, `NAME.sh` and a `date` stamp. It checks:
- `--out` is last;
- every scene seed matches its `--init0`;
- outputs are unique;
- the first job differs from its baseline only where intended (printed);
- N smoke jobs run at once through the batch wrapper with no Traceback, and their JSON `args` match.

Use `--smoke 8` for a new model type. (GPU memory: g65 lost 95 of 120 SmolVLA jobs at 48-way. Rule since 2026-11-18 11:42: g73 was launched without a smoke; writing the rule down didn't stop me skipping it, a script that refuses does.)

Still checked by hand (launch.py can't):

- [ ] Rule written with a `date` timestamp: metric, comparison, threshold, and what each outcome leads to.
- [ ] **Power:** any effect of 10 points or less needs about 400 episodes per arm. Never decide from about 70.
- [ ] **Held-out split** by distinct initial placements (scene seeds 3000/4000 vs. 1000/2000), never only by checkpoint seed. Q10 passed falsely this way.
- [ ] Jobs from `rt_gate/gen_jobs.py`, which holds the scene table (1000/2000/3000/4000 → `--init0` 0/5/10/15). Extra arguments go after the defaults, because argparse keeps the last value.
- [ ] Baselines run at **their own published settings** (read the model's config: chunk length, action steps, image size) before calling a setting "native" (g65 ran SmolVLA open-loop for 50 steps when its config says 1).
- [ ] **New delay / chunk combinations:** if delay ≥ chunk length in asynchronous mode, nothing executes (g90). Check one finished episode's `acts` / `holds` before leaving a batch alone.
- [ ] **Pi runs:** NPU server limit > policy server limit > batch length, and a socket timeout on the client (g79 hung for 1.5 h when the NPU server hit its limit mid-session).
- [ ] **Learning runs log a fixed held-out probe** (same episodes every few iterations), not only batch success (Q23's batch peak was noise).
- [ ] **Learning runs (ES / RL):** check the first 2-3 iterations for collapse before leaving a multi-hour run alone. Every learning run needs a stop-file guard and a pre-registered collapse rule (Q21 diverged for 1.5 h because its step size wasn't checked).
- [ ] Never edit `rt_eval.py` while a batch runs. Work on a copy and install it between batches.
- [ ] **GPU memory across batches:** before running two batches at once, count the GPU jobs per device (`nvidia-smi`). GPU 0 also holds other users' processes. g97 and g99 together (60 jobs) OOM-killed 24 jobs on GPU 0 (2026-11-20 20:2x UTC).
- [ ] **Device spread by policy type:** when assigning GPUs, count jobs per device *per policy type*. Round-robin over a list that interleaves policies (`i % 3` with 3 policies per scene) puts one policy on one GPU (g97r, 2026-11-21 01:2x UTC).
- [ ] **Baseline-server lifetimes:** before queuing a chain (`--after`), check that every server it needs outlives the whole chain (`timeout` in the server scripts), or arm a respawn watcher. MINERVA servers expired mid-chain twice (2026-11-20 20:5x and 2026-11-21 ~03:00 UTC); TurboVLA nearly did.
- [ ] **New infra scripts** (supervisors, watchers, respawners): watch them for 5 minutes (their log *and* their effect on running jobs) before leaving them alone. Never health-check a single-client server by connecting to it: probes fill its listen backlog (supervisor v1, 2026-11-21 22:16 UTC).
- [ ] **Harness edits:** comments go on their own line, never inside a code line. After the edit, replay the g69 reference episode (`--eps 1`, expect t 282 / acts 280) before the file goes live; `launch.py` also fails any smoke with acts = 0 (2026-11-22 04:41 incident: a comment swallowed `plan = P.plan(...)` for 38 min).
- [ ] **New experimental flags:** before a batch, a 2-episode check that the flag reproduces the baseline at its trivial setting (e.g. `--fresh` at d1 ≈ stale d1). A flag that changes behaviour where it should not is confounded (g122, 2026-11-22 08:25 UTC).
- [ ] **Atomic writes on the NAS:** never rewrite a harness file in place. Write the new version locally, check it (`ast.parse`), copy it to `NAME.new` next to the target, `cmp`, then `mv`. Keep a copy on /SSD before editing (2026-11-20 19:37 UTC: a NAS write error emptied `rt_eval_exp.py` mid-batch).

## 4. After `.done`

1. Check for logs with `Traceback` and count the files.
2. Apply the rule exactly as written. Then, **before acting on a GO or a NO-GO, look for confounds:** scene leakage, base rates per cell, a wrong baseline, a threshold that doesn't fit the geometry. A surprising result gets one sanity analysis.
3. Update QUEUE.md (result), PART2 (probe), the ledger row (§8), and the scoreboard **and its threats line** (§1). Update README / RELATED / results page when a headline changed. Stale text there counts as a mistake.
4. Start the next item on each track in the same tick.

## 4b. Critic step (every tick; user request 2026-11-20 12:22 UTC)

Before writing the tick report, review the tick as a skeptical reviewer would. Write the answers into the report (2-4 lines) and update [CRITIQUE.md](CRITIQUE.md):
1. **Was this tick on the critical path?** Did it move an open H critique, a scoreboard cell or the deliverable? If not, say what it moved, and whether the next tick should do something else.
2. **Weakest point of what was just concluded:**
   - confounds;
   - fairness to baselines (same training, same deployment effort, their published settings);
   - sample size;
   - whether the benchmark itself could produce the result.
3. **New critique?** Add it to CRITIQUE.md with a severity and what would settle it. Close a critique only when its settling test is done, and cite it.
4. **One change:** the single most useful adjustment to the plan or the loop. If it is a loop change, apply it here and log it.

**Independent review:** after any headline change, and at least once a day, a fresh agent with no conversation context reads README.md, CRITIQUE.md and the latest QUEUE results and lists the strongest objections. It reviews the claims, not my reasoning, so the review isn't anchored on my conclusions. Its new points go into CRITIQUE.md.

## 4c. Self-assessment rules (user question 2026-11-21 07:24 UTC: "is the loop dealing with / testing / suggesting important problems?")

Retro behind these rules: in the last 24 h the decisive corrections came from the user's question (C21) and from the independent review (C22-C28), not from the loop's own critic step. That step had marked C1 "largely settled" on reused seeds, and pooled post hoc when a pre-registered rule failed. Meanwhile ~40% of ticks went to infrastructure fires. A ~3 h Hailo compile hunt (4 failures) chased a number (delay 7 vs. 8) smaller than the seed-to-seed swing it was meant to settle.

1. **Kill question every tick.** The critic step must name *the single most likely way the current headline is wrong* and the test queued for it. "On the critical path: yes" is not an answer.
2. **Baseline reproduction gate.** Before a baseline enters any comparison, reproduce its published number at its own protocol (official evaluator code, stats and settings), read from its repo. A gap of more than 3 points blocks claims until explained. Found late twice: SmolVLA's chunk length (g65) and TurboVLA's stats (C28). TurboVLA's 89.5-91.5 vs. 97.6 is still open (g105).
3. **Rules are binding.** When a pre-registered rule fails, the claim narrows as the rule says. A pooled or re-cut analysis can be added but is labelled post hoc, and it never replaces the verdict.
4. **Replicate before "settled".** Nothing headline-level is "settled" until it has passed on fresh belt seeds with the nested-cluster bootstrap (`analysis/c1_review.py`). Comparisons at ~200 episodes per arm with effects under 10 points are labelled exploratory (power rule).
5. **Value gate for tool rabbit holes.** Before a third attempt at any toolchain or infrastructure problem, write down which decision its result could change. If it can't change one (e.g. its effect is below the seed variance), stop.
6. **Independent review every ~6 h of loop time,** plus after any headline change. Act on H items before running more confirmation batches.
7. **Automate recurring failures, don't add checklist lines.** Server lifetimes, GPU spread per policy and atomic writes recurred 2-4 times each despite checklist lines. They belong in `launch.py` checks.
8. **Ask the reframing question daily.** Given the results so far, what is the project's real contribution, and is the queue testing *that*? It is not "fast beats big" vs. TurboVLA: that failed at delay 7 and needs self-imitation. The candidates now:
   - (a) a latency law: success vs. object displacement during one decision, across all policies;
   - (b) moving-belt self-imitation as a recipe that transfers to other policies (C23);
   - (c) the language-scope result (C21).

## 4d. Throughput, decisions and deliverable (user request 2026-11-21 14:28 UTC: "suggest and update loop")

Problems seen since §4c:
- the box runs 90 jobs on 64 cores (load ~130), so every batch takes twice as long and decisions wait;
- partial numbers were reported and then reversed (TurboVLA 100% on the first 35 episodes → 88.8%), a lesson already in memory that recurred;
- the 6 h independent review was overdue;
- the README / deck drifted from the verdicts again;
- waiting ticks did little.

1. **CPU budget.** Running simulation jobs plus a new batch's `-P` must stay ≤ cores − 4 (60). `launch.py` refuses otherwise unless `--after` chains the batch. Order the queue by the decision each batch feeds, not by launch time.
2. **Every batch names its decision.** The launch note says which claim (C-number / README finding) it can change and how. A batch that can't change one doesn't launch.
3. **Partial results.** Report partials only over complete scene × task clusters that both arms share, and say "k of 40 clusters". Never quote a rate from the first finished jobs: early jobs are early tasks, and tasks differ by up to 80 points.
4. **Claims table first.** README starts with a claims table (claim / status: supported, not supported, pending / evidence). Every verdict updates it in the same tick, so the deliverable can't drift from QUEUE.
5. **Waiting ticks do one no-GPU item** from this backlog, in order: (a) analysis scripts for the batches in flight, written before they finish; (b) README / figure updates for landed verdicts; (c) the multiplicity correction (C27); (d) a literature check for the current question. "Nothing to do" is not allowed while the backlog is non-empty.
6. **One bold hypothesis per day,** with a cheap probe, aimed at the mechanism behind the latest surprise, not at rescuing the headline. Today's surprise: TurboVLA tolerates pausing far better than ours (64.7 vs. 51.5 at equal latency). Candidates:
   - train ours on stop-and-think execution;
   - a velocity / motion input;
   - why chunked L1 regression (TurboVLA) pauses better than flow matching (ours).
7. **Supervise servers, don't babysit them.** One script keeps each needed server set alive (respawn on exit) for the life of the queued chain. Expiry handling by hand happened four times.
8. **Tick log line** in QUEUE: category (experiment / analysis / infra / report) and minutes. Review the infra share at each retrospective; target < 20%.

## 4e. Tick review and progress review: mandatory, written to [REVIEW.md](REVIEW.md) (user request 2026-11-21 15:30 UTC, the third time this was asked)

Why a fixed format: §4b's critic lines had become ritual ("on the critical path: yes"). The real criticism came from the user and from independent agents. A review counts only if it can say this tick was wrong or wasted.

**Every tick:** append a 4-line entry to REVIEW.md and put the same 4 lines in the tick report.

Before proposing a new probe or method, grep the write-ups (PART*.md, QUEUE.md, CRITIQUE.md) and `rt_gate/` for it (added 2026-11-23 04:24 UTC: the tracking-gain probe of Nov 12 was nearly rebuilt).
1. **Belief change.** Which claims-table row moved, and by how much? If none: what did this tick buy, and was a cheaper tick possible?
2. **Kill question.** The single most likely way the current headline is wrong, and the test queued for it (C-number / batch). If no test is queued, queue one or say why not.
3. **Rule check.** Did this tick break any rule?
   - partial numbers outside complete clusters;
   - a rule amended after seeing data without a post-hoc label;
   - a launch over the CPU budget;
   - a batch with cells its own decision rule ignores;
   - a timestamp not taken from `date`;
   - an unverified edit.

   Name it, or write "none".
4. **Next change.** One concrete adjustment for the next tick. Not "keep going".

**Headline rewrites:** a rewrite quotes only the pre-registered arm of each verdict, and an independent review reads the draft *before* it replaces the README lead (2026-11-22: the 03:40 lead had 8 review findings after publication).

**Every 3 hours (or 6 ticks), a progress review in REVIEW.md:**
- Due check (added 2026-11-23 01:03 UTC, after review 3 ran 26 h late): each tick's first command prints `date -u` together with the stamp of the last `## Progress review` in REVIEW.md. If it is ≥ 3 h old, that tick writes the review before launching anything.
- claims-table changes since the last review;
- batches finished, and how many changed a claim (hit rate);
- rough time split: experiment / analysis / infra / report;
- the biggest risk to the deliverable;
- the most important problem *not* being worked on;
- one process change, applied in the same tick and logged here.

**Before every launch, a pre-mortem (one line in the launch note):**
- "If the result is X we do A; if Y we do B."
- Every cell in the batch is used by that decision.
- The rule was checked for "can it fail?" and "what confound would fake a pass?".

The independent review (§4b, §4c.6) still runs every ~6 h. Its findings are logged in REVIEW.md next to my own, so it shows which reviewer catches what.

## 4f. Solutions, not only audits (user question 2026-11-21 16:01 UTC: "do we keep suggesting solutions over important problems?")

Retro: since 2026-11-20 ~12:00, almost all work was measurement and audit (re-running baselines, fixing rules, narrowing claims). That was necessary, but no new method was tried against the problems it exposed. The last solution attempts (self-imitation variants, ES, RL, gripper co-design) were closed by 2026-11-20 morning. The project became a referee of its own claims.

1. **Problem → solution table.** In every progress review, list the top 3 open problems, each with a *solution* experiment that is running or queued (a method that could fix it, not a diagnostic). A problem with none is flagged.
2. **GPU / CPU share.** At least a third of compute goes to solution experiments while any H problem has no fix running. Audits that can't change a claim lose to solutions.
3. **Each solution states its mechanism and kill criterion:** why it should work, the cheapest first test, and the result that kills it. This is not tuning: no hyper-parameter sweeps without a mechanism.
4. **Diagnosis feeds solutions.** When a diagnostic lands (e.g. "TurboVLA pauses better", "MINERVA up-weights LIBERO-10"), the same tick names the solution it suggests, or says why none follows.

## 5. Reporting to the user

- **Timestamps only from tool output** (launch.py prints one; doc edits that carry a time insert it from `date` in code). Typing a time by hand produced 5 wrong stamps in two days.

- Routine tick: 2-4 lines (what ran, what's next, ETA) **plus the critic step's 2-4 lines**. No tables.
- When a rule is applied: a decisions table (direction, purpose, GO/NO-GO, criterion) plus one line on what changed on the scoreboard.
- Mistakes are reported in the same message they are found, with what they affected.
- Push notification only when blocked on the user, or when a scoreboard number moves.

## 6. Improving the loop itself

**Retrospective every 4 completed items, or once a day.** It is written here (section 7) and answers:
- Did any scoreboard number move? If not after 4 items, the selection rule is failing: change section 2.
- Which mistakes happened, and which checklist line would have caught them? Add the line.
- Which items had low value in hindsight, and what signal predicted that?

Then apply the change to sections 2-5 and log it below.

**Loop health numbers, recomputed at each retrospective from the ledger:**
- improvement hit rate (adopted ÷ tried);
- GPU hours per adopted scoreboard point;
- mistakes caught before launch vs. after;
- share of ticks that changed nothing.

If the hit rate stays below 1 in 5 over two retrospectives, the improve track switches to the most root-cause item even if it is expensive, or the loop asks the user whether to stop the improve track and put everything on deliver.

## 7. Retrospectives

**2026-11-17 (7 items: Q2, Q3, Q5, Q6, Q8, Q9, Q10).**
- **Scoreboard moved:** no. Every result was NO-GO or descriptive.
- **Why:** the queue was ordered by what could run next, not by value. It chased drops, with a 6-15% ceiling, through three probes. Every fix patched a policy at run time instead of asking whether the motion gap is a data problem.
- **Mistakes:**
  - wrong init states in three batches → generator rule;
  - a "+8" claimed from about 70 episodes → power rule;
  - a 2 cm threshold that didn't fit a rim grasp → confound check;
  - a launch whose log redirect broke → smoke through the wrapper;
  - scene leakage in the Q10 folds → held-out-split rule;
  - estimated timestamps → `date`;
  - an unchecked claim about the self-imitation data → read PART2 before writing a "why".
- **Changes:** sections 2-4 as written above. Long tick reports cut to 2-4 lines.

**2026-11-18 02:24 UTC (4 items: Q10, Q11, Q12, Q13).**
- **Scoreboard moved:** no. Q13 traded +6 at 5 cm/s for −6 at 10 cm/s. But a headline claim got stronger: the recipe beats zero-latency SmolVLA by 18-26 points (Q12). And the main open question is answered: the 10 cm/s gap is skill, not latency (Q11).
- **Mistakes:**
  - scene leakage in the Q10 folds → held-out-split line (already added);
  - SmolVLA run at the wrong chunk setting → baseline-config line;
  - SmolVLA OOM at 48-way → parallel-smoke line;
  - a watcher whose last command errored (harmless) → keep watcher commands to `ls` / `cat`.
- **Low value in hindsight:** about 2 hours hand-tuning a scripted expert (5 variants, all below the policy). Signal: the first moving-belt run already sat below the policy's own success rate. Rule added to §2: a demonstrator that doesn't beat the student on its first moving-belt run gets one fix attempt, then is parked.

**2026-11-18 11:42 UTC (user asked: is the loop good overall, and keep improving it).**
- **Overall:** good at *not fooling ourselves*. Pre-registered rules, power and confound checks caught 6 errors before they became claims, and the zero-latency SmolVLA test protected the headline. Weak at *making progress*: 1 scoreboard gain in about 17 items. Many ticks only wait.
- **Problems found:**
  1. Ceilings are claimed but never compared with what items delivered, so selection never learns. Fixed: probability and cost per item, plus the ledger (§8).
  2. A written checklist gets skipped under momentum (g73). Fixed: `launch.py` refuses to launch.
  3. Hand-typed timestamps keep being wrong. Fixed: §5 rule.
  4. The loop has no deliverable track; the results page was updated only as a side effect. Fixed: §2.0.
  5. Waiting on user decisions stalls the most valuable work. Fixed: prepare both branches (§2.6).
  6. Stale text (the scoreboard threats line still said SmolVLA needed a rerun). Fixed: §4 updates the threats line too.
- **Next retrospective:** after 4 more items, with the health numbers.

**2026-11-18 19:24 UTC (3 items: Q18, Q19, Q20).**
- **Scoreboard moved:** no. Q18 protected the headline under both belt rules. Q19 closed the 10 cm/s data route (−2.1). Q20 found a blur caveat for the new head.
- **Health:**
  - improvement hit rate 1 / 10, below 1 in 5 for the second retrospective in a row, so §6 triggers: asked the user (push, 15:59) whether to move everything to the deliver track;
  - GPU hours per adopted point ≈ 7 (Q14's +5 cost ~1.5 h of training on Q13's data), ≈ 36 h counting the whole improve track;
  - mistakes caught before launch 1 (Q20's job count in the queue text, by reading it back); after launch 0, since `launch.py`;
  - ticks with no change about 45%.
- **What worked:** `launch.py` (3 launches, 0 launch errors). Preparing both branches (Q18) made the belt decision cheap. The deliver track found a real caveat (Q20) that the improve track would have missed.
- **Change:** a new **idle rule** (§2.8). When the improve track is closed and every deliver item needs the user, don't start low-value GPU work to keep machines busy. Slow the heartbeat to 1 h, ping once per new blocking state, and do CPU-only deliver work (figures, text) meanwhile.

**2026-11-19 16:00 UTC (5 items: Q21-Q25; user: "no important progress", "easy / heuristic / incremental?").**
- **Scoreboard moved:** no. Q25 verified the adopted head on the Pi (35 ms, same success), so the deliverable is now real hardware, not only simulation.
- **What changed in kind:** two new method families tried, as the diversity rule demands: learning from the true reward (Q21 ES, Q23 RL) and a design lever (Q24 faster gripper, Q26 co-design). Plus a falsifiable theory (Q22), whose prediction was tested and failed (Q24). That is real knowledge, not a tweak: the close timing is learned, not only physical.
- **Health:**
  - improvement hit rate 1 / 13;
  - mistakes caught before launch 3 (the zero-residual clamp bug, a missing stop guard, a wrong job count), after launch 1 (Q21's step size: diverged 1.5 h);
  - launch errors since `launch.py`: 0 in 8 launches;
  - idle ticks since the never-idle rule: 0.
- **What worked:**
  - stop-file guards (two runs stopped cleanly without `kill`);
  - collapse rules fixed before launch (both RL collapses caught within 1-2 iterations of the trigger);
  - common random numbers across RL runs (run 1 vs. run 2 comparable per iteration);
  - stating a default with a deadline (Q25 ran on time).
- **What didn't:**
  - Q21 launched with an unchecked step size;
  - Q23's batch success was a misleading progress signal (rise then fall, and the peak was noise on held-out).
- **Change:** learning runs must log a **fixed held-out probe** (the same 40 episodes every N iterations) next to batch success, so progress is measured, not inferred from shifting batches.

## 8. Ledger (every item, for calibrating §2)

| Item | Track | Ceiling claimed | GPU h | Outcome | Scoreboard Δ |
|---|---|---|---:|---|---|
| Q3 mild-blur student | improve | camera robustness | 1.4 | not adopted | 0 |
| Q2 aim ahead (oracle) | improve | +10 at 10 cm/s | 1.1 | NO-GO | 0 |
| Q5 why grasps fail | diagnose | n/a | 0.8 | descriptive | 0 |
| Q6 half co-motion, powered | improve | +8 at 10 cm/s | 2 | NO-GO | 0 |
| Q8 drop mechanism | diagnose | n/a | 0 | slide-out found | 0 |
| Q9 feel a bad grip | improve | drops (6-15) | 0.8 | NO-GO | 0 |
| Q10 see a bad grip | improve | drops (6-15) | 0.8 | confounded, NO-GO | 0 |
| Q11 latency vs. skill | diagnose | whole gap | 2.5 | skill, not latency | 0 (claim) |
| Q12 SmolVLA zero latency | protect | headline | 5 | claim holds (+18 to +26) | 0 (claim) |
| Q13 self-imitation r3 | improve | motion gap | 4 | trade, not adopted | 0 |
| Q14 r3 ≤ 7.5 cm/s | improve | +6 at 5 cm/s | 1.5 | **adopted** | **+5.0 at 5 cm/s** |
| Q15 belt realism | protect | interpretation | 1.5 | belt harsh (+18) | 0 (claim) |
| Q16 LIBERO-Object check | protect | Pi recommendation | 1.5 | passes | 0 |
| Q17 self-imitation r4 | improve | +5 at 10 cm/s | 5 | not adopted | 0 |
| Q18 ranking under release belt | protect | headline | 4 | ranking holds (+25 / +28) | 0 (claim) |
| Q19 grip-filtered self-imitation | improve | +5 at 10 cm/s (P ≈ 0.2) | ~6 | not adopted (−2.1) | 0 |
| Q20 camera robustness of si3v | deliver | Pi recommendation | ~2 | noise OK, blur −5.8 → caveat | 0 |
| Q21 true-reward residual (ES) | improve (new family: RL) | +10 at 10 cm/s (P ≈ 0.3) | 1.5 | stopped: diverged (lr too large) | 0 |
| Q22 grasp theory | understand | explains the speed limit | 0 | draft: open-loop T ≈ 0.26-0.38 s | 0 (insight) |
| Q23 full RL of the flow head | improve (RL) | +10 at 10 cm/s (P ≈ 0.3) | ~10 | both runs collapsed → RL closed | 0 |
| Q24 faster gripper (theory test) | understand / design | +8 at 10 cm/s if Q22 is right (P ≈ 0.4) | ~3 | prediction failed (−6.3): timing is learned | 0 (insight) |
| Q25 new head on the Pi | deliver | Pi recommendation | Pi 2.5 h | passes (35 ms, ±3 points) | 0 (verified) |
| Q26 co-design: retrain for a 4x gripper | improve / design | +6 at 10 cm/s (P ≈ 0.3) | ~7 | NO-GO (−6.3); Q22 rejected | 0 |
| Q27 release-belt speed curve | protect / measure | headline under both belt rules | ~5 | holds at every speed (+23-28) | 0 (claim) |
| Q28 PPO + value + shaping | improve (RL, proper form) | +6 at 10 cm/s (P ≈ 0.25) | ~11 | null (+4.0 held-out, −6.0 on replication) | 0 |
| Q28b PPO at 10x lr | improve (RL) | same | ~9 | null (+3.7 held-out, +0.2 on replication) → RL closed | 0 |

Health (2026-11-18 11:42 UTC): improvement hit rate 1 / 9 (adopted ÷ improvement attempts); about 21 GPU h per adopted point overall (≈ 30 h of improve-track GPU on +5); mistakes caught before launch 4, after launch 6 (all before a claim); ticks with no change about 40%.

## Change log
- 2026-11-22 17:54 UTC: §0 research standards / scope / reporting / review format, adapted from the user's prompt guide (named runs for every number, same-seed baselines, no selection on evaluation seeds, hypotheses before big runs, report-every-issue reviews, subagent cap).
- 2026-11-21 16:01 UTC: section 4f solutions quota (problem-to-solution table, compute share, mechanism + kill criterion, diagnosis feeds solutions), from the user question on solutions.
- 2026-11-21 15:30 UTC: §4e fixed-format tick review + 3-hourly progress review + launch pre-mortem, all written to REVIEW.md (user: "loop should review ticks and progress with constructive criticism, write it").
- 2026-11-21 14:28 UTC: §4d (CPU budget, decision per batch, partial-result rule, claims table, waiting-tick backlog, daily bold hypothesis, server supervisor, tick log), from the user's "suggest and update loop".
- 2026-11-21 07:24 UTC: §4c self-assessment rules (kill question, baseline reproduction gate, binding rules, replicate-before-settled, value gate, 6 h review, automate recurring failures, daily reframing), from the user's question on whether the loop works on important problems.

- 2026-11-20 12:22 UTC: critic step every tick (§4b) and CRITIQUE.md (user request: review each tick and the progress with constructive criticism); independent review by a fresh agent after headline changes or daily.

- 2026-11-19 16:00 UTC: fifth retrospective; held-out probe for learning runs.

- 2026-11-19 05:12 UTC: idle rule removed (user: no important progress after an 11 h idle); never-idle, default-with-deadline and method-diversity rules (§2.8-9).

- 2026-11-18 19:24 UTC: fourth retrospective; idle rule (§2.8).

- 2026-11-18 11:42 UTC: third retrospective (overall assessment); `launch.py` made the launch gate; two tracks; expected-value selection with the ledger; prepare-both-branches rule; timestamp rule; loop health numbers.

- 2026-11-18 02:24 UTC: second retrospective; demonstrator rule added to §2.

- 2026-11-17 22:07 UTC: checklist line for baseline settings from the model's own config (g65).

- 2026-11-17 20:36 UTC: checklist line for parallel smoke of new model types (g65 OOM).

- 2026-11-17 18:34 UTC: file created at the user's request ("change the loop, keep improving it, write it in loop"). Rules moved here from QUEUE.md; added the scoreboard, ceiling-first selection, checklist, confound check, reporting limits and retrospectives.

## Two-agent gate (added 2026-12-01)
New experiments are proposed as idea cards in `docs/agents/` and run only when Claude and Codex both ACCEPT. Codex audits each verdict.
Claude remains the only agent that writes code, runs jobs and commits. See [agents/README.md](agents/README.md).
