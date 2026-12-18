## (c) per arm and seed (10 cells each; fixed dispatch clock d=2, dauto 0)
| run | success | mean steps | mean decisions | chain wall s (5 clients) / 10 | in-process episode s (mean) | Pi busy s per episode (sum of server totals) | enc-now ms (median) | enc-prev ms | head ms | server queue wait ms (median) |
|---|---|---|---|---|---|---|---|---|---|---|
| hef_s6201 | 10/10 | 122.2 | 15.4 | 33.5 / 10 = 3.4 | 13.6 | 0.97 | 15.7 | 19.2 | 26.6 | 12.2 |
| flt_s6201 | 10/10 | 131.7 | 16.5 | 93.2 / 10 = 9.3 | 40.5 | 7.81 | 209.6 | 209.0 | 47.6 | 1612.7 |
| hef_s6302 | 9/10 | 126.8 | 16.0 | 34.2 / 10 = 3.4 | 13.9 | 1.00 | 15.8 | 19.2 | 27.0 | 11.4 |
| flt_s6302 | 8/10 | 142.0 | 18.0 | 98.9 / 10 = 9.9 | 41.0 | 8.52 | 209.4 | 209.1 | 47.4 | 1620.5 |

## per cell: success (steps, decisions) in each run
| cell | hef_s6201 | flt_s6201 | hef_s6302 | flt_s6302 |
|---|---|---|---|---|
| Backg_t37 | 1 (103, 13) | 1 (103, 13) | 1 (104, 13) | 1 (104, 13) |
| Camer_t620 | 1 (112, 14) | 1 (113, 14) | 1 (115, 15) | 1 (116, 15) |
| Camer_t706 | 1 (90, 11) | 1 (95, 12) | 1 (83, 11) | 1 (83, 11) |
| Langu_t1041 | 1 (113, 14) | 1 (112, 14) | 1 (112, 14) | 1 (111, 14) |
| Langu_t1079 | 1 (97, 12) | 1 (98, 12) | 1 (90, 11) | 1 (91, 12) |
| Light_t2224 | 1 (127, 16) | 1 (128, 16) | 1 (124, 16) | 1 (125, 16) |
| Objec_t1735 | 1 (171, 22) | 1 (183, 23) | 1 (121, 15) | 1 (116, 15) |
| Robot_t291 | 1 (107, 14) | 1 (108, 14) | 1 (111, 14) | 1 (110, 14) |
| Robot_t411 | 1 (126, 16) | 1 (128, 16) | 1 (126, 16) | 0 (282, 35) |
| Senso_t1419 | 1 (176, 22) | 1 (249, 31) | 0 (282, 35) | 0 (282, 35) |

## noise streams: first chunk (decision 0; same reset, same frames in every run) and all common-index chunks; error in action-std units (mean abs over 16x7), median over the 10 cells [max]
| comparison | what changes | chunk 0 median [max] | chunk 0 any exactly equal? | fraction of cells whose later chunks differ |
|---|---|---|---|---|
| hef_s6201 vs hef_s6302 | head noise + client seed (HEF) | 0.0635 [0.0866] | 0/10 | 10/10 |
| flt_s6201 vs flt_s6302 | head noise + client seed (float) | 0.0648 [0.0870] | 0/10 | 10/10 |
| hef_s6201 vs flt_s6201 | encoder only (same seed) | 0.0168 [0.0275] | 0/10 | 10/10 |
| hef_s6302 vs flt_s6302 | encoder only (same seed) | 0.0182 [0.0295] | 0/10 | 10/10 |
| hef_s6201 vs flt_s6302 | encoder and seed | 0.0634 [0.0866] | 0/10 | 10/10 |

## seed-to-seed outcome change (same arm), and arm-to-arm outcome change (same seed)
- hef_s6201 vs hef_s6302: outcome differs in 1/10 cells; step count differs in 9/10
- flt_s6201 vs flt_s6302: outcome differs in 2/10 cells; step count differs in 10/10
- hef_s6201 vs flt_s6201: outcome differs in 0/10 cells; step count differs in 9/10
- hef_s6302 vs flt_s6302: outcome differs in 1/10 cells; step count differs in 7/10
