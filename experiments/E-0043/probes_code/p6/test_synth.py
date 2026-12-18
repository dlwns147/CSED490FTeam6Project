"""Step 1: one synthetic trace per account, through the same functions (stay recompute -> attempts -> classify_failure), plus a regression known-answer.
 stale-only    : the hand aims at the plate position seen 10 steps before the let-go; plate keeps moving at 10 cm/s; the bowl is released on the plate, no hand contact afterwards, slides off at the next turn.
 recontact-only: the release is centred on the plate (aim = plate at the let-go, speed irrelevant); 8 steps later the hand lowers onto the bowl and closes again, holds to the end; bowl stays on the plate.
 release-state : the bowl is centred but let go with a relative speed of 0.1 m/s and a tilt of 25 deg, slides off.
"""
import sys
sys.path.insert(0, 'probes_code/p6')
import numpy as np, p6_lib as L
CI = L.CI; N = 400; V = 0.1; DT = 0.05

def base(kind):
    st = np.zeros((N, 34)); tr = np.zeros((N + 1, 15))
    u = np.full(N, V); u[200:204] = np.linspace(V, -V, 6)[1:5]; u[204:] = -V      # one full reversal at step ~200
    py = 0.2 + np.cumsum(u) * DT; st[:, CI['cmd_v']] = u; st[:, CI['py']] = py; st[:, CI['pz']] = 0.9025; st[:, CI['upz']] = 1.0
    st[:, CI['opening']] = 0.03; st[:, CI['grip']] = 1.0; st[:, CI['bz']] = 0.95
    return st, tr, py, u

def build(kind, age=8, free=3):
    st, tr, py, u = base(kind); r = 60; j = r + free; s = j - age   # plan sourced at s, bowl let go at j
    if kind == 'stale': e_rel = -(py[j] - py[s - 1])
    elif kind in ('recontact', 'state'): e_rel = 0.0
    # hand holds the bowl until j; bowl at plate + e_rel
    st[:j, CI['c_bg']] = 1; st[:j, CI['bz']] = 0.96; st[:j, CI['by']] = py[:j] + e_rel; st[:j, CI['bx']] = 0.0; st[:j, CI['px']] = 0.0
    tr[r:, 7] = -1.0; tr[:r, 7] = 1.0; st[r:, CI['grip']] = -1.0; st[r:j, CI['opening']] = np.linspace(0.03, 0.08, j - r)
    st[j:, CI['opening']] = 0.08; st[j:, CI['bz']] = 0.9075; st[j:, CI['by']] = py[j:] + e_rel + (0.0 if kind != 'stale' else 0.0)
    st[j:, CI['n_bp']] = 25; st[j:, CI['c_bp']] = 1
    st[j:j + 5, CI['vrel_step']] = 0.1 if kind == 'state' else 0.0; st[j:, CI['upz']] = np.cos(np.radians(25)) if kind == 'state' else 1.0
    st[:, CI['ez']] = 1.0; st[:, CI['ey']] = py
    if kind in ('stale', 'state'):          # slides off at the plate turn: table contact, off the plate
        st[200:, CI['n_bp']] = 0; st[200:, CI['c_bp']] = 0; st[200:, CI['c_bt']] = 1; st[200:, CI['bz']] = 0.90
    if kind == 'recontact':                 # hand comes back at j+8: lowers while the close command is given
        jc = j + 8; tr[jc - 2:, 7] = 1.0; st[jc:, CI['c_bg']] = 1; st[jc - 4:jc + 1, CI['ez']] = np.linspace(1.0, 0.985, 5); st[jc:, CI['grip']] = 1.0   # re-grasp that holds to the end; bowl stays on the plate
    for jj in range(N): tr[jj + 1, 1:4] = st[jj, [CI['bx'], CI['by'], CI['bz']]]
    tr[0, 3] = 0.90; tr[:, 3] = np.r_[0.90, st[:, CI['bz']]]
    z0 = 0.90
    br, acc = L.stay_recompute(st, tr, z0)
    steps = list(range(s + 2, N, 8))             # arrival steps, d=2 async: dispatch = arrival - 2; make sure one dispatch is at s
    steps = sorted(set([a for a in range(s + 2, N, 8)] + [a for a in range(s + 2 - 8 * 20, s + 2, 8) if a > 2]))
    row = dict(st=st.tolist(), tr=tr.tolist(), z0=z0, t_lift=5, m=dict(v=V * 100), ok=False, stay=dict(breaks=br, acc={}))
    return dict(arm='SYN', kind='mov', task=0, init=0, ep=0, row=row, steps=steps, cfg=dict(d=2, E=8, mode='async', dauto=0)), (br, acc), (s, j, r)

E_thr = 0.03; res = {}
for kind in ('stale', 'recontact', 'state'):
    u, (br, acc), (s, j, r) = build(kind)
    att = L.episode_attempts(u, breaks_override=(br, acc))
    c = L.classify_failure(att, E_thr, c0=0.0, k=1.0, thr_vrel=0.05, thr_tilt=12.0)
    pa = [a for a in att if a.get('stay_end') not in (None, 'none')]
    print(kind, 'breaks', br, 'acc', acc, '| attempts', [(a['r'], a['j_free'], round(a['e_ax'], 4), round(a.get('D', np.nan), 4), a['stay_end']) for a in att], '| src_f', att[0].get('src_f') and att[0]['src_f']['s'], 'expected s', s)
    print('   ->', {k: c[k] for k in ('stale', 'recontact', 'state', 'last_end')})
    res[kind] = c
ok = res['stale']['stale'] and not res['stale']['recontact'] and res['recontact']['recontact'] and not res['recontact']['stale'] and res['state']['state'] and not res['state']['stale'] and not res['state']['recontact']
print('SYNTHETIC attribution names the right account only:', ok)

# regression known-answer: e = c + k (-D) + noise; k = 1, 0.5, 0 (same fit and leave-one-task-out as run_p6.py; copied lines)
def fit(x, y): X = np.c_[np.ones_like(x), x]; return np.linalg.lstsq(X, y, rcond=None)[0]
def loto(x, y, task):
    s1 = s0 = 0.0
    for t in np.unique(task):
        tr_ = task != t; te = ~tr_; b = fit(x[tr_], y[tr_]); s1 += ((y[te] - (b[0] + b[1] * x[te])) ** 2).sum(); s0 += ((y[te] - y[tr_].mean()) ** 2).sum()
    return s1, s0
rng = np.random.default_rng(1); n = 300; task = np.repeat(np.arange(10), 30)
D = rng.choice([-1, 1], n) * V * DT * rng.integers(2, 12, n)
for k in (1.0, 0.5, 0.0):
    y = 0.005 + k * (-D) + rng.normal(0, 0.01, n); b = fit(-D, y); a, c = loto(-D, y, task)
    xp = -D[rng.permutation(n)]; a2, c2 = loto(xp, y, task)
    print('known k=%.1f: fitted slope %.3f, held-out R2 %.3f, placebo (shuffled D) slope %.3f R2 %.3f' % (k, b[1], 1 - a / c, fit(xp, y)[1], 1 - a2 / c2))
