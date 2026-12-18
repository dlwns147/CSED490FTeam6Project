# Known-answer tests of analyze.py and score.py on synthetic episodes. test_analyze.py TMP_DIR
import sys, os, json, shutil, subprocess, itertools, numpy as np
from pathlib import Path
C = os.path.dirname(os.path.abspath(__file__)); T = sys.argv[1]; N = json.load(open(C + '/panel.json')); FAM = {int(k): v for k, v in N['family'].items()}; ARMS = N['arms']; POS = {c: j for f in ('Background', 'Camera', 'Sensor') for j, c in enumerate([c for c in N['cells'] if FAM[c] == f])}
def episode(d, c, i, m, ok, n=40, **bad):
    t = np.arange(n); hand = np.c_[0.2 - 0.005 * t, 0 * t, 1 - 0 * t]; near = hand[:, 0] <= 0.08; fing = np.c_[np.full(n, .04), np.full(n, -.04)]; chg = np.r_[False, np.diff(near.astype(int)) != 0]; view = np.array(['PC'.index(m[int(x)]) for x in near]); Z = np.zeros
    if bad.get('nearbug'): near = near.copy(); near[5] = True
    if m != 'PP' and bad.get('start'): hand = hand + [0, 1e-4, 0]
    w = np.flatnonzero(chg); dt = sorted(set(range(0, n, 8)) | set(w.tolist()))
    np.savez(f'{d}/c{c}_i{i}_{m}.npz', near=near, view=view, hand=hand, fing=fing, opos=Z((n, 1, 3)), held=Z((n, 1), bool), touch=Z((n, 1), bool), pred=Z((n, 1), bool), dpos=np.full((n, 1, 3), 5.), dax=Z((n, 1, 2, 3)), dhalf=np.tile([.03, -1, -1], (n, 1, 1)), fpos=Z((n, 0)), fdone=Z((n, 0)), forced=chg, cause=np.where(hand[:, 0] <= 0.08, 'a0', ''), dec=np.array([(x, near[x], view[x], chg[x]) for x in dt], int))
    json.dump(dict(cell=c, init=i, arm=m, seed=N['seed'] + i, ok=bool(ok), force=1, noise='own', mode='region', base='TASK', objs=['mug'], dests=['plate_1'], n_forced=int(chg.sum()), n_dropped=0, n_dec=len(dt), near_steps=int(near.sum()), t=n, s=1.), open(f'{d}/c{c}_i{i}_{m}.json', 'w'))
def make(nm, y, drop=None, extra=None, boot=4000, **bad):
    """y(cell position 0..14 in its family, family, arm) -> 0, 1 or 2 successes of the 2 initial states."""
    d = f'{T}/{nm}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    for c, i, m in itertools.product(N['cells'], N['inits'], ARMS):
        if drop != (c, i, m): episode(d, c, i, m, i < y(POS[c], FAM[c], m), **(bad if (c, i) == (72, 0) else {}))
    if extra: [episode(d, extra, 0, m, 1) for m in ARMS]
    q = subprocess.run([sys.executable, C + '/analyze.py', d, d + '_out', '--boot', str(boot)], capture_output=True, text=True); return q, json.load(open(d + '_out/stage.json')) if q.returncode == 0 else None
# success counts of the 2 initial states; image(k): clean picture near the goal rescues the first k of 15 cells; state(k): clean picture before it does
# phase rule, step by step: (hand x cm, opening cm, object height cm, held, delivered) with the object at x = 0 and its destination at x = 40
sys.path.insert(0, C); from phases import Phase
def seq(steps, knob=False):
    ph = Phase(); return ''.join((ph((x / 100, 0), op / 100, [dict(pos=[0 if not knob else 9, 0, z / 100], held=bool(h), deliv=bool(d), c=[.4, 0], ax=np.zeros((2, 3)), half=[.03, -1, -1])], [dict(xy=[0, 0], done=bool(d))] if knob else [])[1] or '-')[0] for x, op, z, h, d in steps)
for nm, got, want in (('missed grasp stays near, leaves beyond 8 cm, closed hand does not re-enter', seq([(9, 8, 0, 0, 0), (5, 8, 0, 0, 0), (2, 6, 0, 0, 0), (2, 1, 0, 0, 0), (7, 0, 0, 0, 0), (9, 0, 0, 0, 0), (5, 0, 0, 0, 0), (5, 5, 0, 0, 0)]), '-aaaa--a'),
    ('closed hand never enters', seq([(5, 3, 0, 0, 0)] * 3), '---'), ('ends at 3 cm lift, then destination', seq([(0, 8, 0, 0, 0), (0, 5, 0, 1, 0), (0, 5, 2, 1, 0), (0, 5, 3.1, 1, 0), (20, 5, 9, 1, 0), (35, 5, 9, 1, 0), (40, 8, 0, 0, 1)]), 'aaa--b-'),
    ('ends after 10 held steps', seq([(0, 8, 0, 0, 0)] + [(0, 5, 0, 1, 0)] * 11), 'a' * 10 + '--'), ('knob turned with closed fingers, also once done', seq([(5, 8, 0, 0, 0), (1, 0, 0, 0, 0), (1, 0, 0, 0, 1), (9, 0, 0, 0, 1)], True), 'fff-')):
    assert got == want, (nm, got, want); print('ok phase:', nm, got)
base = lambda p: 2 if p >= 12 else 0
image = lambda k: lambda p, f, m: 2 if p >= 15 - k and m[1] == 'C' else base(p) if p < 15 - k else 0
state = lambda k: lambda p, f, m: image(k)(p, f, m[::-1])
def both(p, f, m): return min(2, (m[0] == 'C') + (m[1] == 'C')) if p < 12 else 0   # each clean phase rescues one of the two episodes
def none(p, f, m): return 2 if p % 2 else 0
def noisy(p, f, m): return 2 if (p + ARMS.index(m)) % 2 else 0                     # arms differ, no effect on average
def both_small_gap(p, f, m): return 2 if p < 3 and m[1] == 'C' else none(p, f, m)
def camera_image(p, f, m): return image(10)(p, f, m) if f == 'Camera' else none(p, f, m)
def case(nm, y, v30, v45, nogap, I30=None, S30=None, I45=None, boot=4000):
    q, r = make(nm, y, boot=boot); assert r, q.stdout + q.stderr; e = r['effects']; a, b = e['V30 (Background + Sensor)'], e['V45 (all)']; got = (r['V30'], r['V45'], r['nogap']); assert got == (v30, v45, nogap), (nm, got, a, b)
    for w, g in ((I30, a['I']['est']), (S30, a['S']['est']), (I45, b['I']['est'])): assert w is None or abs(w - g) < 1e-9, (nm, w, g)
    assert a['n'] == 30 and b['n'] == 45; print('ok', nm, got, 'I30 %.3f S30 %.3f I45 %.3f' % (a['I']['est'], a['S']['est'], b['I']['est']), '|', r['action']); return r
case('image', image(10), 'IMAGE', 'IMAGE', False, 10 / 15, 0, 10 / 15); case('state', state(10), 'STATE', 'STATE', False, 0, 10 / 15); r = case('both', both, 'BOTH', 'BOTH', False, .4, .4)
assert abs(r['effects']['V45 (all)']['gap']['est'] - .8) < 1e-9 and r['first_failure']['other']['units'] == 90
case('none', none, 'OPEN', 'OPEN', True, 0, 0); case('noisy', noisy, 'OPEN', 'OPEN', False)
r = case('camera_only', camera_image, 'OPEN', 'IMAGE', True, 0, 0, 10 / 45); assert r['action'].startswith('no common action')
r = case('appearance_only', lambda p, f, m: none(p, f, m) if f == 'Camera' else image(12)(p, f, m), 'IMAGE', 'IMAGE', False, 12 / 15, 0, 24 / 45)
# I has a lower bound > 0 but S is as large in the estimate and not resolved from it -> OPEN, not IMAGE
def mixed(p, f, m): return (2 if m[1] == 'C' else 0) if p < 5 else (2 if m[0] == 'C' else 0) if p < 8 else (0 if m[0] == 'C' else 2) if p == 8 else 0
q, r = make('mixed', mixed); a = r['effects']['V30 (Background + Sensor)']; assert a['I']['lo'] > 0 and a['S']['lo'] <= 0 and a['I_minus_S']['lo'] <= 0 and r['V30'] == 'OPEN', a; print('ok mixed OPEN', {k: [round(x, 3) for x in (a[k]['est'], a[k]['lo'], a[k]['hi'])] for k in ('I', 'S', 'I_minus_S')})
for nm, kw, msg in (('missing', dict(drop=(1907, 1, 'CP')), '1 episodes missing'), ('extra', dict(extra=2048), 'extra units'), ('phase', dict(nearbug=1), 'phase recomputed'), ('start', dict(start=1), 'same state')):
    q, r = make(nm, none, boot=50, **kw); assert r is None and msg in q.stderr, q.stderr; print('ok refused:', nm, '|', q.stderr.strip()[:130])
sys.path.insert(0, C + '/../../../scripts'); import score
for nm, want in (('image', ('met', 'not met')), ('state', ('met', 'not met')), ('both', ('met', 'not met')), ('none', ('not met', 'met')), ('noisy', ('not met', 'not met')), ('camera_only', ('not met', 'met'))):
    e = Path(T) / ('score_' + nm); shutil.rmtree(e, ignore_errors=True); (e / 'results').mkdir(parents=True); (e / 'code').mkdir(); shutil.copy(C + '/../prereg.md', e / 'prereg.md'); shutil.copy(C + '/analyze.py', e / 'code/analyze.py'); shutil.copy(f'{T}/{nm}_out/per_unit.jsonl', e / 'results/per_unit.jsonl')
    q = score.score(e, boot=20); assert tuple(x['status'] for x in q['checks']) == want, q; print('ok score.py', nm, [x['status'] for x in q['checks']], q.get('verdict'), q['problems'])
print('ALL PASS')
