| case | arm | pair | ok | t(steps) | cap(282) | decisions ninf | holds | acts | acts/decision | inferred request ticks (first 4 ... last) | inferred applied ticks (first 3) | grip close cmd first t | grip open after close (t) | t_lift | first_close t | t_ok | seeds client/reset |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Objec_t1947 | hef | 1 | False | 282 | True | 35 | 2 | 280 | 8.00 | [0, 8, 16, 24]..272 | [2, 10, 18] | 53 | 116 | 64 | 53 | None | 7101/5101 |
| Objec_t1947 | float | 1 | True | 119 | False | 15 | 2 | 117 | 7.80 | [0, 8, 16, 24]..112 | [2, 10, 18] | 53 | 116 | 66 | 53 | 119 | 7101/5101 |
| Objec_t1947 | hef | 2 | True | 151 | False | 19 | 2 | 149 | 7.84 | [0, 8, 16, 24]..144 | [2, 10, 18] | 56 | 58 | 103 | 56 | 151 | 7202/5202 |
| Objec_t1947 | float | 2 | True | 152 | False | 19 | 2 | 150 | 7.89 | [0, 8, 16, 24]..144 | [2, 10, 18] | 56 | 58 | 104 | 56 | 152 | 7202/5202 |
| Robot_t432 | hef | 1 | True | 260 | False | 33 | 2 | 258 | 7.82 | [0, 8, 16, 24]..256 | [2, 10, 18] | 40 | 42 | 178 | 40 | 260 | 7101/5101 |
| Robot_t432 | float | 1 | False | 282 | True | 35 | 2 | 280 | 8.00 | [0, 8, 16, 24]..272 | [2, 10, 18] | 41 | 42 | 77 | 41 | None | 7101/5101 |
| Robot_t432 | hef | 2 | False | 282 | True | 35 | 2 | 280 | 8.00 | [0, 8, 16, 24]..272 | [2, 10, 18] | 46 | 90 | None | 46 | None | 7202/5202 |
| Robot_t432 | float | 2 | False | 282 | True | 35 | 2 | 280 | 8.00 | [0, 8, 16, 24]..272 | [2, 10, 18] | 44 | 90 | None | 44 | None | 7202/5202 |
| Senso_t1463 | hef | 1 | False | 282 | True | 35 | 2 | 280 | 8.00 | [0, 8, 16, 24]..272 | [2, 10, 18] | 41 | 42 | 53 | 41 | None | 7101/5101 |
| Senso_t1463 | float | 1 | True | 100 | False | 13 | 2 | 98 | 7.54 | [0, 8, 16, 24]..96 | [2, 10, 18] | 41 | 42 | 54 | 41 | 100 | 7101/5101 |
| Senso_t1463 | hef | 2 | True | 97 | False | 12 | 2 | 95 | 7.92 | [0, 8, 16, 24]..88 | [2, 10, 18] | 39 | None | 50 | 39 | 97 | 7202/5202 |
| Senso_t1463 | float | 2 | True | 98 | False | 12 | 2 | 96 | 8.00 | [0, 8, 16, 24]..88 | [2, 10, 18] | 39 | None | 50 | 39 | 98 | 7202/5202 |
| Backg_t15 | hef | 1 | True | 72 | False | 9 | 2 | 70 | 7.78 | [0, 8, 16, 24]..64 | [2, 10, 18] | 36 | None | 49 | 36 | 72 | 7101/5101 |
| Backg_t15 | float | 1 | True | 72 | False | 9 | 2 | 70 | 7.78 | [0, 8, 16, 24]..64 | [2, 10, 18] | 36 | None | 49 | 36 | 72 | 7101/5101 |
| Backg_t15 | hef | 2 | True | 123 | False | 16 | 2 | 121 | 7.56 | [0, 8, 16, 24]..120 | [2, 10, 18] | 36 | 75 | 42 | 36 | 123 | 7202/5202 |
| Backg_t15 | float | 2 | True | 73 | False | 9 | 2 | 71 | 7.89 | [0, 8, 16, 24]..64 | [2, 10, 18] | 37 | None | 44 | 37 | 73 | 7202/5202 |
| Camer_t615 | hef | 1 | True | 108 | False | 14 | 2 | 106 | 7.57 | [0, 8, 16, 24]..104 | [2, 10, 18] | 52 | None | 66 | 52 | 108 | 7101/5101 |
| Camer_t615 | float | 1 | True | 109 | False | 14 | 2 | 107 | 7.64 | [0, 8, 16, 24]..104 | [2, 10, 18] | 52 | None | 66 | 52 | 109 | 7101/5101 |
| Camer_t615 | hef | 2 | True | 105 | False | 13 | 2 | 103 | 7.92 | [0, 8, 16, 24]..96 | [2, 10, 18] | 49 | 50 | 66 | 49 | 105 | 7202/5202 |
| Camer_t615 | float | 2 | True | 103 | False | 13 | 2 | 101 | 7.77 | [0, 8, 16, 24]..96 | [2, 10, 18] | 49 | 50 | 65 | 49 | 103 | 7202/5202 |

HEF vs float, same seed: first decision chunk (16x7 actions) and trace divergence
| case | pair | max abs diff first chunk (first 8 steps, 7 dims) | first step the action trace differs | steps hef/float | decisions hef/float |
|---|---|---|---|---|---|
| Objec_t1947 | 1 | 0.0163 | 2 | 282/119 | 35/15 |
| Objec_t1947 | 2 | 0.0273 | 2 | 151/152 | 19/19 |
| Robot_t432 | 1 | 0.0342 | 2 | 260/282 | 33/35 |
| Robot_t432 | 2 | 0.0266 | 2 | 282/282 | 35/35 |
| Senso_t1463 | 1 | 0.0181 | 2 | 282/100 | 35/13 |
| Senso_t1463 | 2 | 0.0168 | 2 | 97/98 | 12/12 |
| Backg_t15 | 1 | 0.0210 | 2 | 72/72 | 9/9 |
| Backg_t15 | 2 | 0.0415 | 2 | 123/73 | 16/9 |
| Camer_t615 | 1 | 0.0053 | 2 | 108/109 | 14/14 |
| Camer_t615 | 2 | 0.0122 | 2 | 105/103 | 13/13 |

schedule check: applied-action tick schedule (decisions, holds) HEF vs float, same case and pair
- Objec_t1947 pair 1: hef (t,ninf,holds,acts)=(282, 35, 2, 280), float=(119, 15, 2, 117); ninf==ceil((t-d)/E): hef True, float True; holds==2 both: True
- Objec_t1947 pair 2: hef (t,ninf,holds,acts)=(151, 19, 2, 149), float=(152, 19, 2, 150); ninf==ceil((t-d)/E): hef True, float True; holds==2 both: True
- Robot_t432 pair 1: hef (t,ninf,holds,acts)=(260, 33, 2, 258), float=(282, 35, 2, 280); ninf==ceil((t-d)/E): hef True, float True; holds==2 both: True
- Robot_t432 pair 2: hef (t,ninf,holds,acts)=(282, 35, 2, 280), float=(282, 35, 2, 280); ninf==ceil((t-d)/E): hef True, float True; holds==2 both: True
- Senso_t1463 pair 1: hef (t,ninf,holds,acts)=(282, 35, 2, 280), float=(100, 13, 2, 98); ninf==ceil((t-d)/E): hef True, float True; holds==2 both: True
- Senso_t1463 pair 2: hef (t,ninf,holds,acts)=(97, 12, 2, 95), float=(98, 12, 2, 96); ninf==ceil((t-d)/E): hef True, float True; holds==2 both: True
- Backg_t15 pair 1: hef (t,ninf,holds,acts)=(72, 9, 2, 70), float=(72, 9, 2, 70); ninf==ceil((t-d)/E): hef True, float True; holds==2 both: True
- Backg_t15 pair 2: hef (t,ninf,holds,acts)=(123, 16, 2, 121), float=(73, 9, 2, 71); ninf==ceil((t-d)/E): hef True, float True; holds==2 both: True
- Camer_t615 pair 1: hef (t,ninf,holds,acts)=(108, 14, 2, 106), float=(109, 14, 2, 107); ninf==ceil((t-d)/E): hef True, float True; holds==2 both: True
- Camer_t615 pair 2: hef (t,ninf,holds,acts)=(105, 13, 2, 103), float=(103, 13, 2, 101); ninf==ceil((t-d)/E): hef True, float True; holds==2 both: True
