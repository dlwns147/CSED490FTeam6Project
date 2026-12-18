"""E-0043 probe p6: read-only analysis of logged episodes. No policy, no simulator.
Column definitions (from code/recv.py Stay.check and code/rt_eval_e43.py):
  st[j]  (cols recv.COLS) = state after env action j  (log index j = len(log) before append; check() runs once per env step)
  tr[t]  = state BEFORE action t (= the observation at loop top t) and the grip command of action t in col 7:
           [t, bowl xyz, eef xyz, grip_cmd, vcur, held, finger q(2), act xyz(3)]   =>  st[j] ~ tr[j+1] (checked in p6 hand check)
  stay.breaks [ws, k_end, cause]: k = j+1.  The on-interval covers log indices j in [ws-1, k_end-2]; length (k_end-ws) steps of 0.05 s.
  stay.acc['3'] = [ws, k_pass], pass when run = k-ws+1 >= 60 and a full plate reversal lies inside the window.
Plate axis = y (axis=1).  Plate commanded velocity cmd_v in m/s (+-0.1 at cruise).
"""
import gzip, json, glob, re, os
import numpy as np

COLS = 't,cmd_off,cmd_v,act_off,px,py,pz,bx,by,bz,upz,ex,ey,ez,grip,opening,err,err_lat,pen,vb_max,vrel_max,vrel_step,f_handplate,f_bowlplate,n_bp,c_bp,c_bg,c_bt,c_pg,c_po,only,rest,run,goal'.split(',')
CI = {c: i for i, c in enumerate(COLS)}
V = 0.1          # cruise speed m/s
DT = 0.05
# arm configuration (read from args in each file): d = fixed delay (steps), mode, E
RAW = 'results/raw'


def load_arm(arm, kind='mov'):
    out = []
    for f in sorted(glob.glob(f'{RAW}/{arm}_{kind}_t*_i*.json.gz')):
        m = re.search(r'_t(\d+)_i(\d+)', f); task, init = int(m.group(1)), int(m.group(2))
        d = json.load(gzip.open(f))
        A = d['args']; pd = d['prof_dec'] or []
        for ei, row in enumerate(d['rows']):
            steps = sorted(p['step'] for p in pd if p['ep'] == row['ep'])  # prof_dec 'ep' = the row's own episode id (ids skip excluded units)
            out.append(dict(arm=arm, kind=kind, task=task, init=init, ep=ei, row=row, steps=steps,
                            cfg=dict(d=A['d'], E=A['E'], mode=A['mode'], dauto=A['dauto'], file=os.path.basename(f))))
    return out


def reversals(u, v=V):
    """Full reversals from the commanded velocity per step: (a, b) = last cruise step of one sign, first cruise step of the other."""
    c = np.abs(u) >= v - 1e-4; idx = np.where(c)[0]; out = []
    for p, q in zip(idx[:-1], idx[1:]):
        if np.sign(u[p]) != np.sign(u[q]): out.append((int(p), int(q)))
    return out


def stay_recompute(st, tr, z0, lift=0.03, v0=True):
    """Re-implementation of recv.Stay's interval logic from logged columns (hand-check and synthetic traces). Returns breaks, acc3 (k units)."""
    n = len(st); on_ = ((st[:, CI['n_bp']] > 0) | (st[:, CI['c_bp']] > 0)) & (st[:, CI['c_bt']] == 0)
    hand = st[:, CI['c_bg']] > 0; table = st[:, CI['c_bt']] > 0
    opened = (st[:, CI['grip']] <= 0) & (st[:, CI['opening']] > 0.02)
    lifted = False; ws = None; breaks = []; acc = None; u = st[:, CI['cmd_v']]; rev = reversals(u)
    for j in range(n):
        k = j + 1
        if not lifted and tr[min(j + 1, len(tr) - 1), 3] - z0 >= lift: lifted = True
        if ws is not None and (hand[j] or not on_[j]): breaks.append([ws, k, 'hand' if hand[j] else 'table' if table[j] else 'air']); ws = None
        if ws is None and on_[j] and not hand[j] and opened[j] and lifted: ws = k; ws_j = j
        if ws is not None:
            run = k - ws + 1
            hasrev = (not v0) or any(a >= ws_j and b <= j for a, b in rev)
            if run >= 60 and hasrev and acc is None: acc = [ws, k]; break
    return breaks, acc


def release_steps(tr, z0, t_lift, lift=0.03):
    g = tr[:, 7]; bz = tr[:, 3]; out = []
    lifted_at = None
    for t in range(len(tr)):
        if lifted_at is None and (bz[t] - z0 >= lift or (t_lift is not None and t >= t_lift)): lifted_at = t
        if t > 0 and g[t] <= 0 and g[t - 1] > 0 and lifted_at is not None and t >= lifted_at: out.append(t)
    return out


def source(cfg, steps, r):
    """Observation step s that sourced the plan used at action step r; chunk index i; dispatch/arrival; exact flag.
    non-dauto arms (OURS, PI0, TV0, TV7): prof step = arrival A_k, dispatch s = A_k - d, plan index i = r - s (async) or r - A_k (sync).
    dauto arms (TV, TVX): prof step = dispatch s_k, arrival = s_{k+1} - E; last decision of an episode: arrival unknown (bounded)."""
    d, E, mode, dauto = cfg['d'], cfg['E'], cfg['mode'], cfg['dauto']
    if not dauto:
        arr = [a for a in steps if a <= r]
        if not arr: return None
        A = arr[-1]; s = A - d
        i = r - s if mode == 'async' else r - A
        return dict(s=s, s_lo=s, s_hi=s, arrival=A, i=i, age_obs=r - s, exact=True, dd=d)
    # dauto: prof step = dispatch s_k; arrival_k = s_{k+1} - E. The plan that last issued actions before step r is the last k with arrival_k <= r
    # (when r lies in the pause after its 12 actions, i = r - arrival_k >= E and `hold` is True: the arm holds, the plan is still the latest one)
    best = None
    for k, s in enumerate(steps):
        nxt = steps[k + 1] if k + 1 < len(steps) else None
        if nxt is not None:
            A = nxt - E
            if A <= r: best = dict(s=s, s_lo=s, s_hi=s, arrival=A, i=r - A, age_obs=r - s, exact=True, dd=A - s, hold=(r - A >= E))
        elif r > s and best is None or (nxt is None and r > s and (best is None or best['s'] < s)):
            best = dict(s=s, s_lo=s, s_hi=s, arrival=None, i=None, age_obs=r - s, exact=True, dd=None, hold=False)
    return best


def first_index(mask, start):
    w = np.where(mask[start:])[0]
    return None if len(w) == 0 else int(start + w[0])


def tilt_deg(upz): return np.degrees(np.arccos(np.clip(upz, -1, 1)))


def intervals(row, st):
    """On-plate intervals (index j0..j1, cause) from the recorded stay (breaks + the passing window)."""
    iv = []
    for ws, ke, c in row['stay']['breaks']: iv.append(dict(j0=ws - 1, j1=ke - 2, cause=c, ws=ws, k_end=ke))
    a = row['stay']['acc'].get('3')
    if a: iv.append(dict(j0=a[0] - 1, j1=a[1] - 1, cause='ok', ws=a[0], k_end=a[1]))
    iv.sort(key=lambda x: x['j0']); return iv


def would_pass(st, j0, ignore_hand=True, W=60):
    """Upper-bound bridge: from the window start j0, bowl on the plate (no table contact, plate touched) with the hand flag ignored;
    passes when 60 steps have run and a full plate reversal lies inside. Uses the logged (actual) bowl motion."""
    n_bp = st[:, CI['n_bp']]; c_bp = st[:, CI['c_bp']]; c_bt = st[:, CI['c_bt']]; u = st[:, CI['cmd_v']]; rev = reversals(u)
    for j in range(j0, len(st)):
        on = (n_bp[j] > 0 or c_bp[j] > 0) and c_bt[j] == 0
        if not on: return False
        if j - j0 + 1 >= W and any(a >= j0 and b <= j for a, b in rev): return True
    return False


def hand_mode(st, tr, jc):
    """What the arm does at the first hand-contact step jc after a release (action jc and the 3 steps before)."""
    g = tr[:, 7]; lo = max(jc - 3, 1)
    close = bool((g[lo:jc + 1] > 0).any())
    dz = st[jc, CI['ez']] - st[lo - 1, CI['ez']]
    dh = float(np.hypot(st[jc, CI['ex']] - st[lo - 1, CI['ex']], st[jc, CI['ey']] - st[lo - 1, CI['ey']]))
    dop = st[jc, CI['opening']] - st[lo - 1, CI['opening']]
    if close: m = 'closing'
    elif dz < -0.004: m = 'lowering'
    elif dh > 0.012: m = 'lateral'
    elif dz > 0.004: m = 'rising'
    elif dop > 0.004: m = 'opening'
    else: m = 'other'
    return m, dict(g=float(g[jc]), dz=float(dz), dh=dh, dop=float(dop))


def episode_attempts(u, intervals_fn=intervals, breaks_override=None):
    """All releases of one episode with the table-2 columns. u = dict from load_arm()."""
    row = u['row']; st = np.array(row['st'], float); tr = np.array(row['tr'], float); cfg = u['cfg']
    z0 = row['z0']; v = row['m']['v'] / 100.0; N = len(st)
    rels = list(row['m']['ev']['rel']) if 'ev' in row['m'] else release_steps(tr, z0, row['t_lift'])   # recorded release commands (runner's own lifted test); synthetic rows use the re-derived list
    if breaks_override is not None:
        br, acc = breaks_override
        iv = [dict(j0=a - 1, j1=b - 2, cause=c, ws=a, k_end=b) for a, b, c in br] + ([dict(j0=acc[0] - 1, j1=acc[1] - 1, cause='ok', ws=acc[0], k_end=acc[1])] if acc else [])
        iv.sort(key=lambda x: x['j0'])
    else: iv = intervals_fn(row, st)
    c_bg = st[:, CI['c_bg']]; cu = st[:, CI['cmd_v']]
    out = []
    for n, r in enumerate(rels):
        nxt = rels[n + 1] if n + 1 < len(rels) else N + 1
        jf = first_index(c_bg == 0, min(r, N - 1))
        a = dict(arm=u['arm'], kind=u['kind'], task=u['task'], init=u['init'], ep=u['ep'], ok=bool(row['ok']), n=n, n_rel=len(rels), r=r, j_free=jf)
        if jf is None: out.append(a); continue
        j = jf
        a['phase_free'] = ('static' if v == 0 else 'cruise' if abs(cu[j]) >= v - 1e-4 else 'ramp')
        a['dir'] = int(np.sign(cu[j])) if abs(cu[j]) > 1e-4 else 0
        # time to next turn start (first step after j with |u| < v), seconds; 0 if in a ramp now; None if none
        if v == 0: a['t_turn'] = None
        else:
            w = np.where(np.abs(cu[j:]) < v - 1e-4)[0]; a['t_turn'] = None if len(w) == 0 else float(w[0] * DT)
        a['e_ax'] = float(st[j, CI['by']] - st[j, CI['py']]); a['e_ac'] = float(st[j, CI['bx']] - st[j, CI['px']])
        a['e_ax_cmd'] = float(st[min(r, N - 1), CI['by']] - st[min(r, N - 1), CI['py']])
        a['h'] = float(st[j, CI['bz']] - st[j, CI['pz']]); a['tilt'] = float(tilt_deg(st[j, CI['upz']]))
        w5 = slice(j, min(j + 5, N)); a['vrel5'] = float(st[w5, CI['vrel_step']].max()); a['tilt5'] = float(tilt_deg(st[w5, CI['upz']]).min())
        a['vb5'] = float(st[w5, CI['vb_max']].max())
        s = source(cfg, u['steps'], r); a['src'] = s
        sf = source(cfg, u['steps'], j); a['src_f'] = sf   # plan active at the step the bowl is let go (primary); s = plan of the release command (secondary)
        if sf is not None and sf['s'] >= 1:   # PRIMARY: source of the action active at the let-go step j; plate displacement obs -> let-go
            a['D'] = float(st[j, CI['py']] - st[sf['s'] - 1, CI['py']])
            a['naive'] = float(a['dir'] * v * (j + 1 - sf['s']) * DT)  # plate travel if it kept its current velocity since the observation
            seg = cu[sf['s'] - 1:j + 1]; a['turn_between'] = bool((np.abs(seg) < v - 1e-4).any()) if v > 0 else False
        if s is not None and s['s'] >= 1: a['D_cmd'] = float(st[j, CI['py']] - st[s['s'] - 1, CI['py']])   # SECONDARY: source of the release command
        # stay following this release
        mine = [x for x in iv if x['j0'] >= j - 1 and x['j0'] < nxt]
        if mine:
            x = mine[0]; a['stay_j0'] = x['j0']; a['stay_s'] = (x['j1'] - x['j0'] + 1) * DT; a['stay_end'] = x['cause']; a['stay_jend'] = x['j1'] + 1
            if x['cause'] == 'hand':
                jc = min(x['k_end'] - 1, N - 1); m, info = hand_mode(st, tr, jc); a['hand_mode'] = m; a['hand_info'] = info
                a['push_dx'] = float(abs((st[min(jc + 5, N - 1), CI['by']] - st[min(jc + 5, N - 1), CI['py']]) - (st[jc, CI['by']] - st[jc, CI['py']])))
                a['vrel_c5'] = float(st[jc:min(jc + 5, N), CI['vrel_step']].max())
                a['bridge_pass'] = bool(would_pass(st, x['j0']))
                a['hand_dz'] = float(st[jc, CI['ez']] - st[jc, CI['bz']])
        else: a['stay_end'] = 'none'
        out.append(a)
    return out


def classify_failure(att, E_thr, c0=0.0, k=1.0, thr_vrel=None, thr_tilt=None):
    """Which accounts could explain a failed episode (at most, non-exclusive). att = attempts of one episode.
    stale   : some placement attempt (stay started) ended by table/air with |e-c0| > E_thr whose displacement-corrected offset |e-c0+k D| <= E_thr
    recontact: some placement attempt ended by hand contact
    state   : some placement attempt ended by table/air with vrel5 > thr_vrel or tilt5 > thr_tilt at release
    Also reports the cause of the last / longest stay interval."""
    pa = [a for a in att if a.get('stay_end') not in (None, 'none')]
    out = dict(n_rel=len(att), n_place=len(pa))
    out['stale'] = any(a['stay_end'] in ('table', 'air') and 'D' in a and abs(a['e_ax'] - c0) > E_thr and abs(a['e_ax'] - c0 + k * a['D']) <= E_thr for a in pa)
    out['recontact'] = any(a['stay_end'] == 'hand' for a in pa)
    out['recontact_bridge'] = any(a['stay_end'] == 'hand' and a.get('bridge_pass') for a in pa)
    out['state'] = any(a['stay_end'] in ('table', 'air') and ((thr_vrel is not None and a['vrel5'] > thr_vrel) or (thr_tilt is not None and a['tilt'] > thr_tilt)) for a in pa)
    if pa:
        out['last_end'] = pa[-1]['stay_end']; b = max(pa, key=lambda a: a['stay_s']); out['longest_end'] = b['stay_end']; out['longest_s'] = b['stay_s']
    else: out['last_end'] = out['longest_end'] = ('no_release' if not att else 'no_stay'); out['longest_s'] = 0.0
    return out
