# Goal sources: the user's research directions, verbatim

> Every research direction the user gives (a goal, area, topic, priority or criterion), with date and id, in the
> user's own words; the PI folds each into CHARTER.md section 1 at once and cites the id there. Never edited; a later
> direction that changes an earlier one says so. Process rules go to process/directives.md instead.

- G-0 2026-12-01: the PI goal text of 2026-12-01 (re-set 16:50 UTC), restated in the charter of 2026-12-02 (archive/engine/) -> CHARTER 1.1
- G-1 2026-12-01 (was D-001): "suggest and test novel ideas for the Pi deployment; keep testing harder benchmarks on the board; primarily focus on board results." -> CHARTER 1.1, 1.3
- G-2 2026-12-01 (was D-002): "check recent research for novelty and proper baselines; compare against them; be constructively critical; no heuristic / easy / incremental proposals." -> CHARTER 1.4
- G-3 2026-12-11 (kit 099c50c, the user's words to the template session): no total GPU-hour or $ budget; the per-experiment cap stays -> CHARTER 4 (D-007 retired)
- G-4 2026-12-12: "codex 랑 함께 프로젝트와 최신 연구들을 분석해서 gap 이 뭔지 파악하고 뭘할지 제안해" -> RESEARCH.md Queue `R: G-4` (frontier refresh by Codex + Claude readers, then the next ordinary scout batch through both gates; scope: adds a request, suspends nothing)
- G-5 2026-12-12: "대학교 수업 프로젝트라서 살짝 느슨하게 봐도 됨 보드 단위에서 잘 돌아 가는 걸 목표로" (course project: novelty bar relaxed; the target is a policy that works well on the board) -> CHARTER 1.1, 1.3, 1.4; answers Q-006 (option C)
- G-6 2026-12-12: "연구 트랙과 프로젝트 트랙 따로 하든지 해" (run the research track and the project track separately) -> CHARTER 1.4
- G-7 2026-12-12: "해도되긴 하는데 phi의 이점을 살리는 어려운 task 에 집중하는게 낫지 않나?" (read: focus on hard tasks where the on-board policy's advantage counts — fast on-device decisions, real timing — rather than closing static-suite gaps; E-0032 may continue) -> CHARTER 1.2, 1.3
- G-8 2026-12-13: "아이디어 내는게 왜 실패하는거지? 프로세스를 밟아서 우리와 관련된 가장 최신, 최선의 연구를 가져와서 거기서 gap 과 hypotehsis를 제안해" (follow the process: bring the newest, best research relevant to us, and propose gaps and hypotheses from it) -> CHARTER 1.3; RESEARCH.md Queue `R: G-8` (frontier refresh through 2026-12-13 focused on the G-7 dynamic-task area plus the rest of our goals, then a larger scout batch from frontier rows, both gates; closes when every gap it produced is tested or finally not adopted)
- G-9 2026-12-13: "애초에 pi 정도의 환경의 최신, 최선 연구가 뭐고 거기에 대한 gap이 뭐였는지 확인해야 하지 않나? 프로세스를 좀 밟아봐" (start from the newest, best research for Pi-class (edge CPU / NPU, small-policy) deployment and its gaps, following the process) -> CHARTER 1.3; frontier refresh with a dedicated Pi-class goal section (two blind readers), then theses re-checked against it, then the next research batch from its rows; scope: refines G-8, suspends nothing
- G-10 2026-12-18: "움직이는 물체들 왜 한번 닿으면 안움직이지? 그래서 닿기만 하면 결국 성공하잖아" then "벤치마크를 바꾸든가해 그럼" (read: the dynamic families stop moving once the object is lifted / released or after a one-shot displacement, so most of an episode is a static retry and success follows contact; replace them with a benchmark whose motion continues to the end) -> CHARTER 1.2; E-0038
- G-11 2026-12-19: "우리가 잘할수 잇는 태스크를 중심으로 하면 되지 않나? 2도 마찬가지고" (answering two questions: whether an average over seven LIBERO-Plus families on LIBERO-10 is the measure, and whether "bowl at rest, only the plate moves" is the intended moving task. Read: centre D1 and D2 on tasks our policy can do well. Neither evaluation is confirmed as it stood) -> CHARTER 1.2; new plans for D1 and D2
