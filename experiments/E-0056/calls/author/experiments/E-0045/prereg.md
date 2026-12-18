# Preregistration — E-0045: feasibility of the arm-gripper dependence contrast (C-0059)

**In plain words**: our flow head draws one noise sample and turns it into both arm motion and gripper open/close.
Some published heads predict the gripper separately. The question is whether keeping the two tied together matters a
lot (>= 15 pp of long-task success). Before testing that, this check counts how often a separately drawn gripper
command would even differ from the one actually executed in successful episodes. If that happens too rarely, a
15-pp loss is impossible and the question stops. It gives no answer to the question itself.

- Type: feasibility check (PARK from both gates; PROCESS "Continuations and PARK")
- Target claims: C-0059 (D3, G-P5)
- Source: scouts/261213-0930-G9b14 K2 (codex #1). Gates: Codex R1/R2 PARK strong; Claude R1/R2 REJECT superficial, R3 (kit b74ed7c rule re-gate) PARK moderate.
- Gates' open (quoted, Claude R3): "Whether replacing the joint arm-gripper law by the product of its conditional marginals costs >=15 pp completion for the frozen NFE-4 12M student on Plus L10 under identical dispatch."

## Missing fact, as the gates wrote it
Claude R3: "native-success exposure, i.e. how many of the 105 Plus L10 cells (and in how many task clusters) are native successes whose first executed gripper command changes when the gripper sequence is redrawn from an independent keyed noise stream. Cheapest measurement: replay native successful E8 prefixes with a second keyed stream, recording the first changed executed command, exact identity-recombination reproduction and timing, with no closed-loop product arm. If the one-sided upper bound is below 16 of 105 exposed successes (Δ cannot reach 15 pp), REJECT the large-effect hypothesis ... If at least 16 exposed successes across several task clusters, and the timed implementation fits 12 GPU-h, run the 210-episode paired intervention."
Codex R1: "exposure of native successes to an independent gripper redraw".

## Probe p1 (frozen t2_l10_dagger3bcall, the 105 Suite v1 Plus LIBERO-10 cells of E-0032; no new units)
Native runs (E8, keyed reset and noise seeds as E-0032) with per-replan logging. At each replan of a successful
episode, draw the action chunk with the native noise and again with a second keyed noise stream; recombine native arm
channels with the redrawn gripper channel(s), decoded exactly as deployed. Exposure of an episode: some executed tick
whose gripper command (after the deployed binarization) differs between native and recombined chunks. Report:
native successes; exposed successes E (count, by task cluster) and its one-sided 95% upper bound (Clopper-Pearson on
E/105, also the 10-task cluster bootstrap, 20k draws, seed 20261201); first-changed-tick distribution (phase: approach
/ grasp / transport / release); identity check (recombining native gripper with native arm reproduces the native chunk
bit-exactly, and a re-run with the same seed reproduces success); head ms per recombined call; projected GPU-h of the
210-episode paired intervention.

## Decision rule
| p1 outcome | Next |
|---|---|
| upper bound of exposed successes < 16 of 105 | stop: C-0059 refuted as a large effect on this contract (Δ <= exposure) |
| exposed successes in <= 3 task clusters | stop: parked (effect, if any, too narrow for this panel) |
| identity check fails | tooling fix |
| projected schedule > 12 GPU-h | stop: infeasible at this budget |
| all hold | write the paired-intervention prereg (author by rule: E odd -> Codex) -> review |

## Budget
<= 2 GPU-h on gs09; no board.
