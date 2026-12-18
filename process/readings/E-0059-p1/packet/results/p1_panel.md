# panel (step 2): largest disjoint layouts (not frozen, not run)

## (a) unseen variants, one scene per variant, at most 3 per family x base cell
- scenes: **177** of 210. per family {'Backg': 27, 'Camer': 30, 'Langu': 0, 'Light': 30, 'Objec': 30, 'Robot': 30, 'Senso': 30}
- per base task {'between_the_plate_and_the_ramekin': 18, 'from_table_center': 18, 'in_the_top_drawer_of_the_wooden_cabinet': 18, 'next_to_the_cookie_box': 18, 'next_to_the_plate': 16, 'next_to_the_ramekin': 18, 'on_the_cookie_box': 18, 'on_the_ramekin': 18, 'on_the_stove': 18, 'on_the_wooden_cabinet': 17}

## (a) unseen variants, one scene per variant, flexible per cell (family 30, base 21)
- scenes: **180** of 210. per family {'Backg': 30, 'Camer': 30, 'Langu': 0, 'Light': 30, 'Objec': 30, 'Robot': 30, 'Senso': 30}
- per base task {'between_the_plate_and_the_ramekin': 21, 'from_table_center': 21, 'in_the_top_drawer_of_the_wooden_cabinet': 21, 'next_to_the_cookie_box': 21, 'next_to_the_plate': 21, 'next_to_the_ramekin': 3, 'on_the_cookie_box': 21, 'on_the_ramekin': 20, 'on_the_stove': 21, 'on_the_wooden_cabinet': 10}

## (a) unseen variants, two scenes per variant (different inits), flexible per cell
- scenes: **180** of 210. per family {'Backg': 30, 'Camer': 30, 'Langu': 0, 'Light': 30, 'Objec': 30, 'Robot': 30, 'Senso': 30}
- per base task {'between_the_plate_and_the_ramekin': 21, 'from_table_center': 21, 'in_the_top_drawer_of_the_wooden_cabinet': 21, 'next_to_the_cookie_box': 21, 'next_to_the_plate': 21, 'next_to_the_ramekin': 2, 'on_the_cookie_box': 21, 'on_the_ramekin': 10, 'on_the_stove': 21, 'on_the_wooden_cabinet': 21}

## (a) six families only (no Language), 30 per family, per base 18
- scenes: **180** of 210. per family {'Backg': 30, 'Camer': 30, 'Langu': 0, 'Light': 30, 'Objec': 30, 'Robot': 30, 'Senso': 30}
- per base task {'between_the_plate_and_the_ramekin': 18, 'from_table_center': 18, 'in_the_top_drawer_of_the_wooden_cabinet': 18, 'next_to_the_cookie_box': 18, 'next_to_the_plate': 18, 'next_to_the_ramekin': 18, 'on_the_cookie_box': 18, 'on_the_ramekin': 18, 'on_the_stove': 18, 'on_the_wooden_cabinet': 18}

## (b) seen variants with fresh init, 3 per cell, distinct variants
- scenes: **210** of 210. per family {'Backg': 30, 'Camer': 30, 'Langu': 30, 'Light': 30, 'Objec': 30, 'Robot': 30, 'Senso': 30}
- per base task {'between_the_plate_and_the_ramekin': 21, 'from_table_center': 21, 'in_the_top_drawer_of_the_wooden_cabinet': 21, 'next_to_the_cookie_box': 21, 'next_to_the_plate': 21, 'next_to_the_ramekin': 21, 'on_the_cookie_box': 21, 'on_the_ramekin': 21, 'on_the_stove': 21, 'on_the_wooden_cabinet': 21}

## Cells with fewer than 3 unseen variants (family, base task, count)
Backg/plate:1; Backg/cabinet:2; Langu/ramekin:0; Langu/center:0; Langu/cabinet:0; Langu/box:0; Langu/plate:0; Langu/ramekin:0; Langu/box:0; Langu/ramekin:0; Langu/stove:0; Langu/cabinet:0

(12 of 70 cells)

## Unseen variants left after the flexible (a) panel, by family
{'Backg': 24, 'Robot': 235, 'Camer': 204, 'Senso': 79, 'Objec': 269, 'Light': 177}

## Version (a) flexible layout, scenes per family x base task
| base | Backg | Camer | Langu | Light | Objec | Robot | Senso |
|---|---|---|---|---|---|---|---|
| between_the_plate_and_the_ramekin | 5 | 4 | 0 | 4 | 0 | 0 | 8 |
| from_table_center | 12 | 0 | 0 | 0 | 0 | 2 | 7 |
| in_the_top_drawer_of_the_wooden_cabinet | 0 | 9 | 0 | 12 | 0 | 0 | 0 |
| next_to_the_cookie_box | 0 | 0 | 0 | 0 | 0 | 12 | 9 |
| next_to_the_plate | 0 | 0 | 0 | 0 | 15 | 0 | 6 |
| next_to_the_ramekin | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| on_the_cookie_box | 5 | 2 | 0 | 14 | 0 | 0 | 0 |
| on_the_ramekin | 5 | 15 | 0 | 0 | 0 | 0 | 0 |
| on_the_stove | 0 | 0 | 0 | 0 | 15 | 6 | 0 |
| on_the_wooden_cabinet | 0 | 0 | 0 | 0 | 0 | 10 | 0 |
