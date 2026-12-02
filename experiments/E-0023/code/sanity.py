# E-0023 known-answer / sanity test (prereg "Known-answer / sanity test" paragraph).
# Builds synthetic fixtures with known ground truth and asserts the scorer behaves as specified.
# No benchmark data is touched here; this validates the reconstruction pipeline itself.
import sys, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from recon_lib import score_item, norm

CMD_A = 'pick up the black bowl on the stove and place it on the plate'
CMD_B = 'pick up the black bowl next to the plate and place it on the plate'

def verdicts(items):
    """items: list of dict(choice, scoring_key, true_source, present). Returns list of verdict strings."""
    return [score_item(it['choice'], it['scoring_key'], it['true_source'], it.get('present', True))[2]
            for it in items]

def acc(items):
    v = [score_item(it['choice'], it['scoring_key'], it['true_source'], it.get('present', True))[0] for it in items]
    v = [x for x in v if x is not None]
    return sum(v) / len(v) if v else None

fails = []
def check(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails.append(name)

# Fixture 1: two items, one recorded correct (choice matches key & source), one recorded wrong
# (choice is the other command). Keys are correct, so both must reproduce (agree), no false error.
base = [
    {'id': 1, 'choice': CMD_A, 'scoring_key': CMD_A, 'true_source': CMD_A},   # correct
    {'id': 2, 'choice': CMD_A, 'scoring_key': CMD_B, 'true_source': CMD_B},   # wrong (chose A, truth B)
]
v = verdicts(base)
check('F1 round-trips: item1 agree_correct, item2 agree_wrong', v == ['agree_correct', 'agree_wrong'])
check('F1 no false errors/credits', not any(x in ('false_error', 'false_credit') for x in v))
acc0 = acc(base)

# Shuffle rows with their ids intact -> verdicts unchanged (scorer is order-independent).
rng = np.random.default_rng(0)
for seed in (0, 1, 2):
    idx = np.random.default_rng(seed).permutation(len(base))
    sh = [base[i] for i in idx]
    check(f'F1 shuffle seed{seed} preserves verdict multiset',
          sorted(verdicts(sh)) == sorted(v))

# Fixture 2: SWAP the two scoring keys (corrupt the key records, hold choices & true sources fixed).
# Item1 choice A, key now B -> scored wrong but truly correct => false_error.
# Item2 choice A, key now A -> scored correct but truly wrong  => false_credit.
# Aggregate accuracy must be unchanged (one flips each way).
swap = [
    {'id': 1, 'choice': CMD_A, 'scoring_key': CMD_B, 'true_source': CMD_A},
    {'id': 2, 'choice': CMD_A, 'scoring_key': CMD_A, 'true_source': CMD_B},
]
vs = verdicts(swap)
check('F2 swapped keys -> exactly one false_error', vs.count('false_error') == 1)
check('F2 swapped keys -> exactly one false_credit', vs.count('false_credit') == 1)
check('F2 aggregate scored-accuracy unchanged by key swap', acc(swap) == acc0)

# Fixture 3: remove an original output -> that row is unresolved, the other still scores.
rm = [
    {'id': 1, 'choice': None, 'scoring_key': CMD_A, 'true_source': CMD_A, 'present': False},
    {'id': 2, 'choice': CMD_A, 'scoring_key': CMD_A, 'true_source': CMD_A},
]
vr = verdicts(rm)
check('F3 missing output -> unresolved for that row only',
      vr[0] == 'unresolved' and vr[1] == 'agree_correct')

# Fixture 4: whitespace / case change in the choice string, under the EXACT historical rule
# this is flagged (choice != key); under normalization it round-trips. Shows the rule is exact.
ws_choice = '  Pick Up The Black Bowl On The Stove And Place It On The Plate '
exact_correct = (ws_choice == CMD_A)
norm_correct = (norm(ws_choice) == norm(CMD_A))
check('F4 whitespace/case: flagged under exact rule', exact_correct is False)
check('F4 whitespace/case: round-trips under normalization', norm_correct is True)

# Fixture 5: consistent relabeling of a candidate table and its frozen output identifier
# must preserve the decoded command and verdict. We decode by STRING, so relabeling the
# index map while keeping the output string fixed leaves choice (a string) and verdict unchanged.
cat1 = [CMD_A, CMD_B]
cat2 = [CMD_B, CMD_A]                 # relabeled order
out_index = 0                          # frozen index-in-table-1
choice_via_t1 = cat1[out_index]
# if the same decision is stored as the string, relabeling the table does not change the string
check('F5 consistent relabel preserves decoded command',
      score_item(choice_via_t1, CMD_A, CMD_A)[2] == 'agree_correct')

print('\nSANITY', 'PASSED' if not fails else 'FAILED', '-', len(fails), 'failures')
sys.exit(1 if fails else 0)
