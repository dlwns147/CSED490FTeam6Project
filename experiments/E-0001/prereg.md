# Preregistration — E-0001: Q-Pi39: board BCall Spatial on 210 fresh LIBERO-Plus variants

> Retro-registered 2026-12-02 when the project adopted the ai-research-loop-template. The text below is the verbatim
> pre-registration from docs/QUEUE.md (its timestamp is the original registration time; QUEUE.md is in git history).
> Runs: g338 (sim), g339 (board).

[2026-12-01 15:57 UTC] **Q-Pi39 (pre-registered now; Codex round-12 card verbatim): does the Spatial board headline (84.8%, 178 / 210) survive a fresh sample of LIBERO-Plus variants?**
- **Panel (locked, docs/agents/q_pi39_panel.json):** all LIBERO-Plus Spatial variant ids used anywhere in this project (719 ids from every .jobs file and task list, plus ids 0-9) excluded; within each of the 7 families the remaining ids ranked by sha256("round12-spatial|<family>|<id>"), first 30 taken → **210 distinct unseen variants** (eligible per family: 85 / 265 / 334 / 237 / 330 / 294 / 139). Official init 0, one episode each, seed 5000.
- **Arms:** frozen float BCall Spatial in sim (g338, launched now); the deployed Pi 5 + Hailo-8L BCall head on the same 210 cells after Q-1STEP-PI (extended text table built from the sim run's exact instructions, verified per cell; a fallback to a base prompt invalidates the cell); both native async E8, NFE4; action age and delay recorded.
- **Decision (board):** fixed reference 178 / 210 → floor **79.76%**; family-stratified bootstrap (30 ids within each family, families equally weighted, 20k, seed 20261201) 95% interval for new-panel board success: **replicated** if the lower bound > 79.76%; **below tolerance** if the upper bound < 79.76%; otherwise inconclusive. Reported: paired board − float difference, discordant counts, all seven family scores. An incomplete panel gets no primary verdict.
