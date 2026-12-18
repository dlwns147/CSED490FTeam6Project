## per execution
| cell | pair | arm | ok | t | cap | t_ok | decisions | holds | chunk lens (set; last) | req=8k, app=req+2 | wall s | E-0038 (ok,steps) | repro |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Objec_t1947 | 1 | hef | 0 | 282 | 1 | None | 35 | 2 | [8]; 8 | True | 20.8 | (0, 282) | True |
| Robot_t432 | 1 | hef | 1 | 260 | 0 | 260 | 33 | 2 | [8]; 2 | True | 21.9 | (1, 260) | True |
| Senso_t1463 | 1 | hef | 0 | 282 | 1 | None | 35 | 2 | [8]; 8 | True | 21.4 | (0, 282) | True |
| Objec_t1947 | 2 | hef | 1 | 151 | 0 | 151 | 19 | 2 | [8]; 5 | True | 17.3 | (1, 151) | True |
| Robot_t432 | 2 | hef | 0 | 282 | 1 | None | 35 | 2 | [8]; 8 | True | 20.6 | (0, 282) | True |
| Senso_t1463 | 2 | hef | 1 | 98 | 0 | 98 | 12 | 2 | [8]; 8 | True | 15.6 | (1, 97) | False |
| Objec_t1947 | 1 | float | 1 | 119 | 0 | 119 | 15 | 2 | [8]; 5 | True | 31.8 | (1, 119) | True |
| Robot_t432 | 1 | float | 0 | 282 | 1 | None | 35 | 2 | [8]; 8 | True | 43.7 | (0, 282) | True |
| Senso_t1463 | 1 | float | 1 | 100 | 0 | 100 | 13 | 2 | [8]; 2 | True | 30.2 | (1, 100) | True |
| Objec_t1947 | 2 | float | 1 | 152 | 0 | 152 | 19 | 2 | [8]; 6 | True | 35.1 | (1, 152) | True |
| Robot_t432 | 2 | float | 0 | 282 | 1 | None | 35 | 2 | [8]; 8 | True | 44.9 | (0, 282) | True |
| Senso_t1463 | 2 | float | 1 | 98 | 0 | 98 | 12 | 2 | [8]; 8 | True | 29.3 | (1, 98) | True |

## schedule identity across arms (same cell, pair)
| cell | pair | n common decisions | applied ticks identical on common prefix | request ticks identical | steps hef / float | ndec hef / float |
|---|---|---|---|---|---|---|
| Objec_t1947 | 1 | 15 | True | True | 282 / 119 | 35 / 15 |
| Objec_t1947 | 2 | 19 | True | True | 151 / 152 | 19 / 19 |
| Robot_t432 | 1 | 33 | True | True | 260 / 282 | 33 / 35 |
| Robot_t432 | 2 | 35 | True | True | 282 / 282 | 35 / 35 |
| Senso_t1463 | 1 | 13 | True | True | 282 / 100 | 35 / 13 |
| Senso_t1463 | 2 | 12 | True | True | 98 / 98 | 12 / 12 |

## end state (obj = target bowl, plate_1; offsets obj-plate in m; fingers = finger joint positions; hand-obj dist m)
| cell | pair | arm | ok | cap | obj-plate dx,dy,dz | xy dist | grip cmd (last) | held | fingers | hand-obj | first close tick |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Objec_t1947 | 1 | hef | 0 | 1 | [-0.014, -0.0284, 0.0074] | 0.0317 | -1.02 | 0 | [0.03945, -0.03935] | 0.0984 | 53 |
| Robot_t432 | 1 | hef | 1 | 0 | [-0.2715, -0.0572, 0.0403] | 0.2775 | 0.98 | 0 | [0.01003, -0.00971] | 0.062 | 40 |
| Senso_t1463 | 1 | hef | 0 | 1 | [-0.1053, -0.0441, 0.0171] | 0.1142 | 0.98 | 0 | [0.00452, -0.00435] | 0.0611 | 41 |
| Objec_t1947 | 2 | hef | 1 | 0 | [-0.2872, 0.0986, -0.0041] | 0.3037 | 1.0 | 0 | [0.00242, -0.003] | 0.0491 | 56 |
| Robot_t432 | 2 | hef | 0 | 1 | [-0.2855, -0.0196, 0.0379] | 0.2862 | -0.99 | 0 | [0.04, -0.03992] | 0.2317 | 46 |
| Senso_t1463 | 2 | hef | 1 | 0 | [-0.1273, -0.1983, -0.0041] | 0.2356 | 1.01 | 0 | [0.00529, -0.00551] | 0.0506 | 39 |
| Objec_t1947 | 1 | float | 1 | 0 | [-0.2872, 0.0986, -0.0041] | 0.3037 | -1.0 | 0 | [0.00552, -0.00836] | 0.0508 | 53 |
| Robot_t432 | 1 | float | 0 | 1 | [-0.3725, -0.016, -0.0041] | 0.3728 | -0.99 | 0 | [0.03997, -0.04] | 0.4059 | 41 |
| Senso_t1463 | 1 | float | 1 | 0 | [-0.1273, -0.1983, -0.0041] | 0.2356 | 1.03 | 0 | [0.00237, -0.00413] | 0.0685 | 41 |
| Objec_t1947 | 2 | float | 1 | 0 | [-0.2872, 0.0986, -0.0041] | 0.3037 | 0.99 | 0 | [0.00206, -0.0024] | 0.0496 | 56 |
| Robot_t432 | 2 | float | 0 | 1 | [-0.2828, -0.0201, 0.0379] | 0.2835 | -0.99 | 0 | [0.04, -0.03993] | 0.2297 | 44 |
| Senso_t1463 | 2 | float | 1 | 0 | [-0.1273, -0.1983, -0.0041] | 0.2356 | 1.01 | 0 | [0.00529, -0.0055] | 0.0506 | 39 |
