# E-0023 known-answer / sanity test (corrected after audit round 1, blocking issue 1).
# Exercises the FULL reconstruction path reconstruct_item() = decode (index->command) + grade +
# link localisation, on synthetic fixtures with known ground truth. A VERIFIED verdict now needs
# BOTH the documented historical record AND the independently decoded original choice; when the
# independent choice is withheld the verdict must be 'unresolved'. Every check asserts the decoded
# command, the first broken link, and the verdict PER IDENTIFIER (never a sorted multiset that
# would hide a swap between two ids, and never a direct string compare that bypasses the grader).
# Shuffle / relabel checks run under fixed seeds 0, 1, 2. No benchmark data is touched.
import sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from recon_lib import reconstruct_item, norm

# Candidate table: index == catalog id. Commands are distinct strings.
TABLE = [f'cmd-{i}: pick up bowl {i} and place it on the plate' for i in range(4)]
C = {i: TABLE[i] for i in range(4)}

fails = []
def check(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails.append(name)

def RI(out_id, key, src, orig=None, present=True):
    # `orig` is the independently decoded ORIGINAL CHOICE (None = withheld -> unverifiable).
    return reconstruct_item(TABLE, out_id, key, src, original_choice=orig,
                            recorded_output_present=present)

# --- Fixture 1: untouched control, three items stored as INDICES, keys correct ---------------
# Each item has a faithful independent original choice (orig == the command the index decodes to).
# A: idx0, key/src cmd0 -> agree_correct ; B: idx1, key/src cmd0 -> agree_wrong (chose cmd1) ;
# C: idx2, key/src cmd2 -> agree_correct.
CTRL = {'A': dict(out_id=0, key=C[0], src=C[0], orig=C[0]),
        'B': dict(out_id=1, key=C[0], src=C[0], orig=C[1]),
        'C': dict(out_id=2, key=C[2], src=C[2], orig=C[2])}
def run_world(world, table=TABLE):
    return {k: reconstruct_item(table, it['out_id'], it['key'], it['src'],
                                original_choice=it.get('orig'),
                                recorded_output_present=it.get('present', True))
            for k, it in world.items()}
base = run_world(CTRL)
check('F1 control: A decodes cmd0 & agree_correct',
      base['A']['decoded'] == C[0] and base['A']['verdict'] == 'agree_correct')
check('F1 control: B decodes cmd1 & agree_wrong',
      base['B']['decoded'] == C[1] and base['B']['verdict'] == 'agree_wrong')
check('F1 control: C decodes cmd2 & agree_correct',
      base['C']['decoded'] == C[2] and base['C']['verdict'] == 'agree_correct')
def hist_acc(res):
    xs = [r['historical_correct'] for r in res.values() if r['historical_correct'] is not None]
    return sum(xs) / len(xs)

# Row-shuffle with ids intact: per-identifier verdict & decoded command unchanged (seeds 0,1,2).
for seed in (0, 1, 2):
    keys = list(CTRL)
    order = [keys[i] for i in np.random.default_rng(seed).permutation(len(keys))]
    res = run_world({k: CTRL[k] for k in order})
    check(f'F1 seed{seed}: per-identifier verdict preserved under row shuffle',
          all(res[k]['verdict'] == base[k]['verdict'] and res[k]['decoded'] == base[k]['decoded']
              for k in CTRL))

# --- Fixture 2: planted WRONG candidate index (a decode defect) -------------------------------
# A was faithfully chosen as cmd0 (independent original choice), key/src both cmd0, but the stored
# index is corrupted to 3. With the independent choice present the reconstruction must decode cmd3,
# localise the break at the 'decode' link, and count ONE VERIFIED FALSE ERROR (historical grade
# wrong on the corrupt record, corrected grade right on the independent choice). With the
# independent choice WITHHELD it must be 'unresolved' -> ZERO verified cases. This is the exact
# case a saved-string-only re-grade cannot see (the saved string would not even exist here).
for seed in (0, 1, 2):
    r = RI(out_id=3, key=C[0], src=C[0], orig=C[0])
    check(f'F2 seed{seed}: corrupt index decodes to the corrupt table entry (cmd3)',
          r['decoded'] == C[3])
    check(f'F2 seed{seed}: corrupt index localised at the decode link',
          r['first_broken_link'] == 'decode')
    check(f'F2 seed{seed}: with independent choice -> ONE verified false error',
          r['verdict'] == 'false_error' and r['historical_correct'] is False
          and r['corrected_correct'] is True)
    rw = RI(out_id=3, key=C[0], src=C[0], orig=None)
    check(f'F2 seed{seed}: independent choice withheld -> unresolved (0 verified cases)',
          rw['verdict'] == 'unresolved' and rw['corrected_correct'] is None)

# --- Fixture 3: consistent relabel of table AND output identifier preserves command & verdict --
# Relabel the candidate table by a permutation and remap the frozen index so the decoded command
# is unchanged; the decoded command and verdict must be invariant (seeds 0,1,2).
for seed in (0, 1, 2):
    perm = np.random.default_rng(seed).permutation(4)          # new position i holds TABLE[perm[i]]
    table2 = [TABLE[int(perm[i])] for i in range(4)]
    inv = {int(perm[i]): i for i in range(4)}                  # old index -> new index
    new_idx = inv[0]                                           # A originally pointed at index 0
    r = reconstruct_item(table2, new_idx, C[0], C[0], original_choice=C[0])
    check(f'F3 seed{seed}: consistent relabel preserves decoded command (cmd0)', r['decoded'] == C[0])
    check(f'F3 seed{seed}: consistent relabel preserves verdict & no broken link',
          r['verdict'] == 'agree_correct' and r['first_broken_link'] is None)

# --- Fixture 4: SWAP two scoring keys -> one false_error + one false_credit, acc unchanged -----
# X: idx0 (cmd0), src cmd0 ; Y: idx0 (cmd0), src cmd1. Independent original choice for both is cmd0.
# Correct keys: X agree_correct, Y agree_wrong. A verified verdict needs the independent choice;
# WITHOUT it the swap must read 'unresolved' (it cannot be counted as a verified false error).
pre = {'X': RI(0, C[0], C[0], orig=C[0]), 'Y': RI(0, C[1], C[1], orig=C[0])}
post = {'X': RI(0, C[1], C[0], orig=C[0]),   # chose cmd0, key now cmd1 -> scored wrong, truly cmd0 -> false_error
        'Y': RI(0, C[0], C[1], orig=C[0])}   # chose cmd0, key now cmd0 -> scored right, truly cmd1 -> false_credit
check('F4 swap: X is a verified false_error, localised at the source link',
      post['X']['verdict'] == 'false_error' and post['X']['first_broken_link'] == 'source')
check('F4 swap: Y is a false_credit', post['Y']['verdict'] == 'false_credit')
check('F4 swap: exactly one false_error and one false_credit across the two ids',
      [post['X']['verdict'], post['Y']['verdict']].count('false_error') == 1 and
      [post['X']['verdict'], post['Y']['verdict']].count('false_credit') == 1)
check('F4 swap: aggregate historical accuracy unchanged (opposite flips cancel)',
      hist_acc(post) == hist_acc(pre))
noev = {'X': RI(0, C[1], C[0], orig=None), 'Y': RI(0, C[0], C[1], orig=None)}
check('F4 swap: with independent choice withheld, both ids are unresolved (0 verified)',
      noev['X']['verdict'] == 'unresolved' and noev['Y']['verdict'] == 'unresolved')

# --- Fixture 5: removed output -> unresolved for that row only ---------------------------------
rm = {'A': RI(None, C[0], C[0], present=False), 'B': RI(0, C[0], C[0], orig=C[0])}
check('F5 missing output: unresolved for that row only, other row still scores',
      rm['A']['verdict'] == 'unresolved' and rm['A']['first_broken_link'] == 'missing_output'
      and rm['B']['verdict'] == 'agree_correct')

# --- Fixture 6: whitespace/case change in a stored STRING choice ------------------------------
# Under the exact historical rule the saved string is flagged at the 'score' link (historical
# grade wrong); under normalisation it matches. No independent choice is supplied here, so this
# fixture checks only the historical-grade link localisation, not a verified verdict.
ws = '  ' + C[0].upper() + '  '
r = RI(out_id=ws, key=C[0], src=C[0])
check('F6 formatting change: historical grade wrong, flagged at the score link under the exact rule',
      r['historical_correct'] is False and r['first_broken_link'] == 'score')
check('F6 formatting change round-trips under normalisation', norm(ws) == norm(C[0]))

print('\nSANITY', 'PASSED' if not fails else 'FAILED', '-', len(fails), 'failures')
sys.exit(1 if fails else 0)
