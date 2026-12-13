# census

cells 105; C ok 63; failures 42; B ok 61
failures with a stable completed placement (any goal): 16; of them predicate stays true to end: 14

## f (any): 14  tasks [1, 3, 4, 7, 8] (5 of 10)
cells: p1047(t3,B=0), p118(t3,B=0), p119(t3,B=0), p1343(t8,B=0), p1707(t7,B=0), p211(t7,B=0), p2188(t8,B=1), p2374(t3,B=1), p2449(t7,B=0), p42(t1,B=0), p552(t8,B=0), p594(t4,B=0), p596(t4,B=0), p800(t1,B=1)
- optimistic V-H, V=1 on f, V=H elsewhere: mean +10.48 pp, 95% task-cluster bootstrap [+3.36, +20.43] (20k, seed 20261201)
- optimistic V-H, V=1 on f, V=C elsewhere (literal): mean +3.81 pp, 95% task-cluster bootstrap [-8.18, +17.98] (20k, seed 20261201)

## f (direct): 11  tasks [1, 3, 4, 7] (4 of 10)
cells: p1047(t3,B=0), p118(t3,B=0), p119(t3,B=0), p1707(t7,B=0), p211(t7,B=0), p2374(t3,B=1), p2449(t7,B=0), p42(t1,B=0), p594(t4,B=0), p596(t4,B=0), p800(t1,B=1)
- optimistic V-H, V=1 on f, V=H elsewhere: mean +8.57 pp, 95% task-cluster bootstrap [+1.71, +18.39] (20k, seed 20261201)
- optimistic V-H, V=1 on f, V=C elsewhere (literal): mean +0.95 pp, 95% task-cluster bootstrap [-10.34, +15.12] (20k, seed 20261201)

## f (strict): 8  tasks [3, 4, 7] (3 of 10)
cells: p1047(t3,B=0), p118(t3,B=0), p119(t3,B=0), p1707(t7,B=0), p211(t7,B=0), p2374(t3,B=1), p2449(t7,B=0), p594(t4,B=0)
- optimistic V-H, V=1 on f, V=H elsewhere: mean +6.67 pp, 95% task-cluster bootstrap [+0.00, +16.28] (20k, seed 20261201)
- optimistic V-H, V=1 on f, V=C elsewhere (literal): mean -1.90 pp, 95% task-cluster bootstrap [-12.07, +11.70] (20k, seed 20261201)

## failures by task (C), stable-placement status
- task 0: no stable placement 5  (cells 11, C ok 6)
- task 1: indirect contact only 2, placement not kept 1  (cells 13, C ok 10)
- task 2: no stable placement 3  (cells 14, C ok 11)
- task 3: ELIGIBLE (contact-free) 4, placement not kept 1, no stable placement 2  (cells 7, C ok 0)
- task 4: ELIGIBLE (contact-free) 1, indirect contact only 1, no stable placement 1  (cells 8, C ok 5)
- task 5: no stable placement 1  (cells 9, C ok 8)
- task 6: no stable placement 1  (cells 10, C ok 9)
- task 7: ELIGIBLE (contact-free) 3, no stable placement 1  (cells 7, C ok 3)
- task 8: direct contact 3, no stable placement 4  (cells 12, C ok 5)
- task 9: no stable placement 8  (cells 14, C ok 6)

## failures by family x status (family from E-0032 outputs)
- Background Textures: none 3, kept+elig 3, lost 1, kept 1
- Camera Viewpoints: kept+elig 1, none 6, kept 1, lost 1
- Language Instructions: none 4, kept 1
- Light Conditions: none 2, kept+elig 2
- Objects Layout: none 2, kept 1
- Robot Initial States: none 4, kept 2, kept+elig 1
- Sensor Noise: none 5, kept+elig 1

## stable-placement goal per task (first stable goal in failures)
- task 1: {'in akita_black_bowl_1': 3}
- task 3: {'on moka_pot_2': 5}
- task 4: {'in cream_cheese_1': 2}
- task 7: {'on porcelain_mug_1': 3}
- task 8: {'on chocolate_pudding_1': 3}