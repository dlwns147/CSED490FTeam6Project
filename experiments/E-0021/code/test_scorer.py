# Known-answer test for the E-0021 scorer (prereg "Known-answer scorer test").
# Builds synthetic xinst rows whose ground truth is known, then checks that:
#   (1) a trajectory that lifts & places only A gets named credit only when the instruction names A;
#   (2) likewise for B;
#   (3) rescoring the IDENTICAL trajectory under the other name moves the credit to the placed identity;
#   (4) a no-lift trajectory yields no named lift and no named placement;
#   (5) all of the above hold under both layouts (swap 0 and 1), checked against physical object identities;
#   (6) first_lift_class labels named / slot / other / none correctly.
# Exit code 0 = PASS. Any failure prints the mismatch and exits 1.
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from score import hit, inbasket, named, named_placed, first_lift_class

A_NAME, B_NAME = 'alphabet_soup_1', 'butter_1'
BASKET = [0.015, 0.259, -0.005]
IN = lambda base: [base[0] + 0.02, base[1] - 0.03, base[2] + 0.12]   # 3.6 cm xy, 12 cm above base -> in basket
OUT = [-0.21, -0.09, 0.009]                                          # far on the table -> not in basket


def row(swap, instr, first_lift, placed):
    """placed in {'A','B',None}: which object physically ends in the basket."""
    fin = {A_NAME: IN(BASKET) if placed == 'A' else OUT,
           B_NAME: IN(BASKET) if placed == 'B' else OUT,
           'basket_1': BASKET}
    fl = {'A': A_NAME, 'B': B_NAME, None: None}[first_lift]
    return {'xinst': {'A': A_NAME, 'B': B_NAME, 'swap': swap, 'instr': instr, 'first_lift': fl, 'fin': fin},
            'ok': 1.0 if (first_lift == placed and placed is not None) else 0.0}


fails = []
def check(label, got, exp):
    if got != exp:
        fails.append(f'{label}: got {got}, expected {exp}')
        print(f'  FAIL {label}: got {got}, expected {exp}')
    else:
        print(f'  ok   {label}: {got}')


# (1)-(5): three trajectories x two instruction names x two layouts
# trajectory is (first_lift, placed); naming is the instr; credit must follow the placed identity + the name
for swap in ('0', '1'):
    print(f'--- layout swap={swap} ---')
    # trajectory A: lift and place only A
    rA = {instr: row(swap, instr, 'A', 'A') for instr in ('A', 'B')}
    check(f's{swap} lift+place A, instr=A -> named first lift', hit(rA['A']), 1.0)
    check(f's{swap} lift+place A, instr=A -> named placement', named_placed(rA['A']), 1.0)
    check(f's{swap} lift+place A, instr=B -> named first lift', hit(rA['B']), 0.0)
    check(f's{swap} lift+place A, instr=B -> named placement', named_placed(rA['B']), 0.0)
    # trajectory B: lift and place only B (identical scoring machinery, other identity)
    rB = {instr: row(swap, instr, 'B', 'B') for instr in ('A', 'B')}
    check(f's{swap} lift+place B, instr=B -> named first lift', hit(rB['B']), 1.0)
    check(f's{swap} lift+place B, instr=B -> named placement', named_placed(rB['B']), 1.0)
    check(f's{swap} lift+place B, instr=A -> named first lift', hit(rB['A']), 0.0)
    check(f's{swap} lift+place B, instr=A -> named placement', named_placed(rB['A']), 0.0)
    # trajectory NEITHER: no lift, nothing placed
    for instr in ('A', 'B'):
        rN = row(swap, instr, None, None)
        check(f's{swap} no-lift, instr={instr} -> named first lift', hit(rN), 0.0)
        check(f's{swap} no-lift, instr={instr} -> named placement', named_placed(rN), 0.0)
    # named() must track the instruction, not the layout
    check(f's{swap} named(instr=A)', named(rA['A']), A_NAME)
    check(f's{swap} named(instr=B)', named(rA['B']), B_NAME)

# (6): first-lift class. slot occupant is A in layout 0, B in layout 1.
print('--- first_lift_class ---')
check('s0 instr=B first_lift=A -> slot occupant', first_lift_class('s0B', row('0', 'B', 'A', 'A')), 'slot')
check('s0 instr=A first_lift=A -> named', first_lift_class('s0A', row('0', 'A', 'A', 'A')), 'named')
check('s1 instr=A first_lift=B -> slot occupant', first_lift_class('s1A', row('1', 'A', 'B', 'B')), 'slot')
check('s1 instr=B first_lift=B -> named', first_lift_class('s1B', row('1', 'B', 'B', 'B')), 'named')
check('s0 instr=A first_lift=None -> none', first_lift_class('s0A', row('0', 'A', None, None)), 'none')

# placement must distinguish the two physical identities: placing A must NOT credit B and vice versa
print('--- identity separation ---')
rApl = row('0', 'A', 'A', 'A')
check('place A: inbasket(A)=1', inbasket(rApl, A_NAME), 1.0)
check('place A: inbasket(B)=0', inbasket(rApl, B_NAME), 0.0)

if fails:
    print(f'\nKNOWN-ANSWER TEST FAILED: {len(fails)} mismatch(es)')
    sys.exit(1)
print('\nKNOWN-ANSWER TEST PASSED')
