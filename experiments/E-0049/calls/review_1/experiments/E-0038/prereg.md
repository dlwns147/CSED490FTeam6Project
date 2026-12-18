# Preregistration — E-0038: feasibility of the scene-level HEF-vs-float effect test (C-0055)

**In plain words**: our board and sim agree on average, but 28 of 210 scenes flip. This check asks whether a test
that separates "the int8 chip changes which scenes succeed" from ordinary run-to-run noise can be run on our board at
all, and how precise it would be. It produces no answer to the question itself.

- Type: feasibility check (PARK from the value gate; PROCESS "Continuations and PARK")
- Target claims: C-0055
- Source: scouts/261213-0640-G9b12 K2 (codex #1). Gates: Codex PARK moderate (regate_1.md), Claude PARK moderate (regate_1_claude.md).
- Gates' shown (quoted): Codex: "None of the cited comparisons establishes independently repeated scene-level HEF-minus-float placement probability variance on the current Pi manipulation policy. C-0028's discordance is compatible with both zero and substantial persistent heterogeneity." Claude: "No source estimates Var_i of persistent HEF-minus-float scene success effects. C-0028's 13.3% discordance cannot separate V = 0.04 from 0, because V adds only about V/2 = 2 pp to expected discordance."
- Gates' open (quoted): "Is V > 0.04 on fresh incumbent Spatial cells, and does it persist after representative calibration?"

## Missing fact (both gates) and its decisions, as the gates wrote them
Claude: "If replay error delta satisfies 0.4*delta_max*T < 0.2 (about delta < 0.003 action std at T about 150),
REJECT: V < 0.04 by the total-variation bound, so WIN is impossible. Otherwise, if the projected clustered interval
can exclude 0.04 under the null or clear it under a stated alternative within 12 board-h (about 31 s or less per
execution for 1,380 executions), run the 210-cell confirmation; if not, retire this board-only comparison at the
present cap." Codex: "Proceed if the interval can distinguish the 0.04 boundary under the specified null or
meaningful alternative within 12 board-hours. Otherwise retire this board-only comparison at the present budget."

## Steps
- p1 (probe, board <= 1.5 h, no question units): (a) can a float (pre-compilation, same weights, same preprocessing)
  encoder run on the Pi in the same loop as the HEF (installs allowed by D-019; log each change, remove at close);
  (b) identical-input replay: on >= 64 saved frames per Plus family x 7 families (development inits only, never the
  confirmation inits), HEF vs float encoder features (cosine) and first-chunk action error of the same head in
  action-std units: report max and median delta per family; (c) 10 paired episodes (HEF, float) at fixed dispatch
  clock: seconds per execution each, and whether separate noise streams reach every endpoint.
- p2 (only if p1 does not REJECT): 30 balanced development cells x 2 independent pairs: cluster-bootstrap the
  repeat-product mean, project the 210-cell clustered half-width and total board-h with representative-calibration
  confirmation charged; apply the decision above.

## Decision rule
| p1/p2 outcome | Next |
|---|---|
| float encoder cannot run in the loop on the Pi | record tooling need; redesign (PROCESS: failed tooling is not a park) |
| 0.4*delta_max*T < 0.2 | C-0055 refuted by bound (V < 0.04); close |
| projected interval decides within 12 board-h | write the confirmation prereg (210 fresh cells) -> review |
| not within 12 board-h | retire the board-only comparison at this cap; record |

## Budget
- Board: p1 <= 1.5 h, p2 <= 3 h. GPU: none required (sim on gs09 only if replay frames are rendered there).
