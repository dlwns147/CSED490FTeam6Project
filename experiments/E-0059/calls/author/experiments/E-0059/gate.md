# E-0059: what the prereg has to decide (PI, 2026-12-19 12:30)
Claim to test (goal D1, CHARTER.md; G-12, G-15): on the Raspberry Pi 5 + Hailo-8L, our policy (`t2_ours_para_t`, 9.5M int8 encoder on the chip + 12M flow head) has a higher overall success on LIBERO-Plus Spatial, equal weight per family, than TurboVLA further trained on pi0.5-labelled rollouts (`turbo_bcall.pth`), the strongest policy recorded on the same board, on cells not used for the choice. Contribution: none; a comparison of existing policies. No scout batch, no value gate: the user set the goal.
Agreed plan: `plan.md` (1219-0640-D1). This prereg is its S2; it covers S3 (simulation screen on development cells, go to the board only if the lead is above zero) and S4 (one board run on the sealed panel).
Shown, with files: E-0059 p2 to p4 and their readings; E-0058 p3 (the released TurboVLA's loss under MuJoCo 3.8.1 is one scene's bowl pose). p4's nine rules (R1 to R9) are candidates, each with its number.
Open objections that the body must answer:
1. The user has not yet confirmed the score: same fresh start for both, success within 280 executed actions, time reported apart, no claim on unseen wording. Write it as the score; the lock waits for the answer.
2. Panel size: 70, 140 or 210 pairs in 12 board-hours. A live timing check (E-0059 p5) runs now. State the rule that picks the size from its conservative hours and nothing else, before its numbers are known. The plan names 70 or 140; 210 became possible only with p4's drawing switch.
3. The switch that leaves out unread pictures: state after the last step's reset differs between runs, drawn or not; say which equality is required and where.
4. 21 of 210 panel cells have the bowl 3.5 cm off its place, one a can 4.9 cm off (both arms alike). The ranking did not change on used cells when the bowl was put right.
5. The replay is noisy: 6 of 36 outcomes changed under a neutral edit. One run per policy per cell.
6. The development cells: 23 of the first list sat on starts our head trained on; the rebuilt list does not. Which cells may the simulation screen use, and at which delays (cells without a record)?
7. Power: a true +10 clears both lower bounds with probability 0.40, 0.62, 0.76 at 70, 140, 210 pairs; a true +7 with 0.19, 0.34, 0.45. What is concluded when the lead is positive and not proven.
8. The two policies learned from the same 280 job units; ours has a smaller model and about 25 times shorter decisions. The result compares whole deployed systems.
9. The acceptance needs an audited board result with both 95% lower bounds (base task and family, one-stage paired bootstrap, 20,000 draws, seed 20261201) above zero.
