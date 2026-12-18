# PI's own reading of E-0059 p2 (written 2026-12-19 06:38, before Codex's reading)
- The setting is the right one for the goal. On the 210 used cells, both on the Pi, ours solves 187 and the further-trained TurboVLA 166: 29 cells only ours, 8 only theirs; +10.0 points, base tasks [+3.8, +15.3], families [+0.9, +20.2]. Camera (+33) and Sensor (+24) carry it; Background goes the other way (-7); Language is level.
- It is not the goal's result: separate runs, and cells our head was developed on.
- A fresh panel exists: 210 variants neither policy was trained on, so it can also claim unseen variants, more than the plan asked. Language strings of the panel need checking: p1 found no never-used Language variant; here "not trained on" is the weaker claim.
- Chance to show a lead of that size: 0.76 on 210 cells, 0.63 on 140. The size is taken from used cells, so the true one is probably smaller and the chance lower.
- Two blockers, both repairable:
  1. the further-trained checkpoint with its own text encoder is lost; the exported graph remains. Putting the released text encoder in changes the rival: 8 of 10 outcomes agree, 3 of those cells were chosen from the hardest task. The fix must not weaken the rival: retraining it from the stored job list is the cleaner baseline (it trains the rival, not us), and the 166 of 210 gives the level it must reach again.
  2. board time: 18.7 h for 210, 12.4 for 140, against a cap of 12. Simulation cannot replace the board for this goal. 210 cells need the user to raise the cap.
- Retraining the rival costs GPU hours only, and gs09 has four free cards.
- Branch: replan as written (the adapted path does not verify, the cap does not fit). My proposal there: rebuild the rival to its recorded level, 210 cells on the board in five stages if the user allows 19 h; else 140.
