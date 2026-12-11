# Methods from findings (PI; PROCESS.md step 8 "what method does it enable")
<!-- One entry per supported claim / audited mechanism, newest first. A design goes to the next value gate as a
candidate (scripts/candidates.py <batch> --add); the gate's verdict and the experiment id are added here. -->

## C-0026 (observed, closed by E-0021, audit_2 pass)
- evidence and limits: sim LIBERO-Object crossed layouts, 10 tasks x 5 resets x 2 layouts, one seed: pi0.5 named first lift +17 pp [+4,+33] and placement +10 [+2,+19] over frozen BCall; BCall's 5/100 all from one task; BC-TurboVLA (216M) shows no advantage; 5 tasks 0 for all; retention gate unmet, so grounding attribution is open; not measured on the board.
- method: candidate for the next batch (row B): distil the teacher's crossed-layout behaviour, i.e. supervise the student on teacher rollouts from crossed scenes (name decoupled from slot) so the name, not the slot, predicts the first lift. Needs the value gate (method contest: beat the strongest recipe at matched cost, e.g. slot-decorrelated data augmentation already in the graveyard / E-0013..E-0014 aux loss).
- should win / fail: win on crossed cells where the teacher lifts the named object (tasks 1, 8, 9); cannot help on the 5 tasks where the teacher also fails.
- strongest existing method at matched cost: pending the gate's search (ECT arXiv:2609.39971 pairing ablation; our E-0014 aux target loss NO-GO).
- gate: not yet (batch 3 waits for E-0029).
