# p2 part 2: ours (board, E-0029 g379) vs adapted TurboVLA (board, g359) on the same 210 cells

Totals: ours 187 adapted TV 166 BCall(board) 172 pi0.5 (sim) 193 ; panel sizes: families [('Objec', 31), ('Backg', 30), ('Robot', 30), ('Camer', 30), ('Langu', 30), ('Light', 30), ('Senso', 29)] 

## both / only ours / only TV / neither
| group | n | both | only ours | only TV | neither | ours % | TV % | diff (pts) |
|---|---|---|---|---|---|---|---|---|
| all | 210 | 158 | 29 | 8 | 15 | 89.0 | 79.0 | 10.0 |
| Backg | 30 | 23 | 1 | 3 | 3 | 80.0 | 86.7 | -6.7 |
| Camer | 30 | 16 | 11 | 1 | 2 | 90.0 | 56.7 | 33.3 |
| Langu | 30 | 28 | 1 | 1 | 0 | 96.7 | 96.7 | 0.0 |
| Light | 30 | 28 | 2 | 0 | 0 | 100.0 | 93.3 | 6.7 |
| Objec | 31 | 28 | 1 | 0 | 2 | 93.5 | 90.3 | 3.2 |
| Robot | 30 | 16 | 5 | 2 | 7 | 70.0 | 60.0 | 10.0 |
| Senso | 29 | 19 | 8 | 1 | 1 | 93.1 | 69.0 | 24.1 |

| base task | n | both | only ours | only TV | neither | ours % | TV % | diff (pts) |
|---|---|---|---|---|---|---|---|---|
| between_the_plate_and_the_ramekin | 16 | 16 | 0 | 0 | 0 | 100.0 | 100.0 | 0.0 |
| from_table_center | 19 | 16 | 3 | 0 | 0 | 100.0 | 84.2 | 15.8 |
| in_the_top_drawer_of_the_wooden_cabinet | 22 | 9 | 6 | 3 | 4 | 68.2 | 54.5 | 13.6 |
| next_to_the_cookie_box | 21 | 17 | 3 | 0 | 1 | 95.2 | 81.0 | 14.3 |
| next_to_the_plate | 17 | 14 | 0 | 2 | 1 | 82.4 | 94.1 | -11.8 |
| next_to_the_ramekin | 30 | 21 | 6 | 0 | 3 | 90.0 | 70.0 | 20.0 |
| on_the_cookie_box | 27 | 24 | 1 | 1 | 1 | 92.6 | 92.6 | 0.0 |
| on_the_ramekin | 18 | 11 | 3 | 0 | 4 | 77.8 | 61.1 | 16.7 |
| on_the_stove | 25 | 21 | 4 | 0 | 0 | 100.0 | 84.0 | 16.0 |
| on_the_wooden_cabinet | 15 | 9 | 3 | 2 | 1 | 80.0 | 73.3 | 6.7 |
| all without on_the_ramekin | 192 | 147 | 26 | 8 | 11 | 90.1 | 80.7 | 9.4 |

Disagreement share ours vs TV: 37 /210 = 0.1762 ; ours vs BCall board 25 ; TV vs BCall 42 ; TV vs pi0.5 39

## failure stage (no lift / after lift)
ours {'fail_after_lift': 15, 'fail_no_lift': 8}
TV {'fail_after_lift': 23, 'fail_no_lift': 21}
BCall {'fail_after_lift': 33, 'fail_no_lift': 5}
pi0.5 {'fail_after_lift': 10, 'fail_no_lift': 7}

by family: failures no-lift/after-lift (ours | TV)
| family | ours no lift | ours after lift | TV no lift | TV after lift |
|---|---|---|---|---|
| Backg | 3 | 3 | 3 | 1 |
| Camer | 0 | 3 | 5 | 8 |
| Langu | 0 | 1 | 0 | 1 |
| Light | 0 | 0 | 0 | 2 |
| Objec | 1 | 1 | 2 | 1 |
| Robot | 3 | 6 | 6 | 6 |
| Senso | 1 | 1 | 5 | 4 |

TV episode length (steps, mean): ok 349.4 fail 879.8 ; ours ok 107.6 ; decisions per episode TV mean 12.6

## base task on_the_ramekin apart (stored records)
| policy | n | success | % | rest-of-panel % |
|---|---|---|---|---|
| ours (board) | 18 | 14 | 77.8 | 90.1 |
| adapted TV (board) | 18 | 11 | 61.1 | 80.7 |
| BCall (board) | 18 | 8 | 44.4 | 85.4 |
| BCall (sim) | 18 | 11 | 61.1 | 84.9 |
| pi0.5 (sim) | 18 | 16 | 88.9 | 92.2 |
ramekin cells by family: {'Backg': 3, 'Robot': 2, 'Camer': 1, 'Langu': 3, 'Senso': 2, 'Objec': 4, 'Light': 3}

## difference ours - adapted TV (points), cluster bootstrap, clusters resampled once, 20000 draws, seed 20261201, ratio estimator (cells weighted)
| cells | clusters | point | 95% interval | SE |
|---|---|---|---|---|
| all 210 | base task 10 | 10.0 | [3.8, 15.3] | 2.97 |
| all 210 | family 7 | 10.0 | [0.9, 20.2] | 4.92 |
| without on_the_ramekin | base task 9 | 9.38 | [2.4, 15.0] | 3.23 |
| without on_the_ramekin | family 7 | 9.38 | [0.5, 19.7] | 4.93 |
Q-Pi40 rule (family-stratified, cells within family): point 10.0 interval [4.8, 15.4]

base-task mean differences (pts): {'between_the_plate_and_the_ramekin': np.float64(0.0), 'from_table_center': np.float64(15.8), 'in_the_top_drawer_of_the_wooden_cabinet': np.float64(13.6), 'next_to_the_cookie_box': np.float64(14.3), 'next_to_the_plate': np.float64(-11.8), 'next_to_the_ramekin': np.float64(20.0), 'on_the_cookie_box': np.float64(0.0), 'on_the_ramekin': np.float64(16.7), 'on_the_stove': np.float64(16.0), 'on_the_wooden_cabinet': np.float64(6.7)} n [16, 19, 22, 21, 17, 30, 27, 18, 25, 15] ; SD across base tasks 10.13
family mean differences (pts): {'Backg': np.float64(-6.7), 'Camer': np.float64(33.3), 'Langu': np.float64(0.0), 'Light': np.float64(6.7), 'Objec': np.float64(3.2), 'Robot': np.float64(10.0), 'Senso': np.float64(24.1)} SD 14.02