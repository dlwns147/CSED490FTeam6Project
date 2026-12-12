- A known-answer: L0=100, L2=50, expected diff +0.50, sensitive=True -> PASS actual diff=0.500 CI=[0.200,0.800] L0-SAT=0.800 (expected 0.800: SAT succeeds on 2 of 10 tasks)
- B gap exactly 20 pp: diff +0.20; sensitive iff CI lower > 0 (bootstrap over 10 task clusters) -> PASS actual diff=0.200 lo=0.000 sensitive=False
- C L0 < 40%: L0=30, L2=0, gap +0.30 but L0 < 40% -> not sensitive -> PASS actual L0=0.3, sensitive=False
- D missing L2 arm: no L0-L2 entry and no speed_sensitive key; e0034 None -> PASS actual keys=['L0_minus_L1', 'family', 'n', 'pi05_ok', 'rate', 'setting'], e0034=None
- E1 pi0.5 reference excludes the larger gap: F1 gap .6 but pi0.5 95% vs L0 80% (+15 pp) -> E-0034 = F3 -> PASS actual e0034=['F3', 'v10']
- E2 pi0.5 within 10 pp: both kept -> larger gap F1 -> PASS actual e0034=['F1', 'v15']
- E3 no pi0.5 reference: pi05_ok None, larger gap F1 listed, reference_available False -> PASS actual e0034=['F1', 'v15']
- F none qualifies: F1 gap 0, F2 gap .10 -> e0034 None -> PASS actual e0034=None

failed expectations: 0
