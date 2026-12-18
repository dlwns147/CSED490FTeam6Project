"""E-0043 probe p7 library: episode summary, 0.5 s window features, steadiness, matching, restricted ceiling. Pure functions of the logged arrays."""
import numpy as np
from p6_lib import CI
CAP = 1200; DT = 0.05; WIN = 10; V = 0.1

def episode(row, task, unit):
    st = np.array(row['st'], float); N = len(st)
    rels = list(row['m']['ev']['rel']) if 'ev' in row['m'] else []
    acc = row['stay']['acc'].get('3'); ok = bool(row['ok']) and acc is not None and acc[0] <= CAP
    stays = [dict(ws=a, k_end=b, cause=c) for a, b, c in row['stay']['breaks']] + ([dict(ws=acc[0], k_end=acc[1], cause='ok')] if acc else [])
    stays.sort(key=lambda x: x['ws'])
    opened = (st[:, CI['grip']] <= 0) & (st[:, CI['opening']] > 0.02)
    wsB = None
    if rels:
        w = np.where(opened[min(rels[0], N - 1):])[0]
        if len(w): wsB = int(min(rels[0], N - 1) + w[0] + 1)
    return dict(task=task, unit=unit, ok=int(ok), steps=int(acc[0] if ok else CAP), n_rel=len(rels), r1=rels[0] if rels else None, stays=stays, wsB=wsB, st=st)

def feats(st, j):
    """per-step features at log index j: relative speed, tilt (deg), centre offset (cm)"""
    return (st[j, CI['vrel_step']], np.degrees(np.arccos(np.clip(st[j, CI['upz']], -1, 1))), 100 * np.hypot(st[j, CI['bx']] - st[j, CI['px']], st[j, CI['by']] - st[j, CI['py']]))

def window(st, a, b):
    """features over log indices a..b-1 (b exclusive): max rel speed, mean rel speed, max tilt, max offset, n steps"""
    js = np.arange(a, b); F = np.array([feats(st, j) for j in js])
    return dict(vmax=float(F[:, 0].max()), vmean=float(F[:, 0].mean()), tilt=float(F[:, 1].max()), off=float(F[:, 2].max()), n=int(len(js)))

def phase(st, j):
    """plate command phase at j: (cruise?, steps to the next ramp start, steps since the last ramp end) with the ramp = |cmd_v| < 0.1"""
    u = np.abs(st[:, CI['cmd_v']]); ramp = u < V - 1e-4; cr = not ramp[j]
    nxt = np.where(ramp[j:])[0] if cr else np.where(~ramp[j:])[0]; prv = np.where(ramp[:j + 1][::-1])[0] if cr else np.where(~ramp[:j + 1][::-1])[0]
    return cr, (int(nxt[0]) if len(nxt) else 999), (int(prv[0]) if len(prv) else 999)

def stay_j(s):
    """log index range of a stay: j0 = first on-plate step, j1 = last on-plate step (pass: the step that completes the window), jc = the contact step (hand-ended)"""
    j0 = s['ws'] - 1; j1 = s['k_end'] - 2 if s['cause'] != 'ok' else s['k_end'] - 1
    return j0, j1, (s['k_end'] - 1 if s['cause'] == 'hand' else None)

def contact_windows(e):
    out = []
    for si, s in enumerate(e['stays']):
        if s['cause'] != 'hand': continue
        j0, j1, jc = stay_j(s); a = max(j0, jc - WIN)
        if jc - a < 1: w = None
        else: w = window(e['st'], a, jc)
        out.append(dict(si=si, j0=j0, jc=jc, win=w, full=(jc - a == WIN), phase=phase(e['st'], jc - 1) if w else None, lg=feats(e['st'], j0), age=jc - j0))
    return out

def control_windows(e, margin=WIN):
    """every 0.5 s window inside a stay not ended by the hand; for table/air stays only windows ending >= 0.5 s before the stay's end"""
    out = []
    for si, s in enumerate(e['stays']):
        if s['cause'] == 'hand': continue
        j0, j1, _ = stay_j(s); last = j1 if s['cause'] == 'ok' else j1 - margin
        for je in range(j0 + WIN, last + 1):
            out.append(dict(si=si, j0=j0, je=je, win=window(e['st'], je - WIN, je), phase=phase(e['st'], je - 1), lg=feats(e['st'], j0), age=je - j0, cause=s['cause']))
    return out

def steady_limits(ctrl_ok, q=95):
    """limits of 'steady' from windows of stays that went on to pass"""
    return dict(vmax=float(np.percentile([c['win']['vmax'] for c in ctrl_ok], q)), tilt=float(np.percentile([c['win']['tilt'] for c in ctrl_ok], q)), off=float(np.percentile([c['win']['off'] for c in ctrl_ok], q)))

def is_steady(w, L): return w is not None and w['vmax'] <= L['vmax'] and w['tilt'] <= L['tilt'] and w['off'] <= L['off']

def match(cw, pool, k=5, tol=dict(age=10, off=1.0, tilt=5.0, vr=0.05, ph=10)):
    """controls for one contact window: another stay (not the same episode), same plate phase class (cruise/ramp) at the window end, time to the next turn within tol.ph steps,
    age since let-go within tol.age steps, let-go offset within 1 cm, tilt within 5 deg, rel speed within 0.05 m/s; the k nearest by scaled distance."""
    c0 = cw['phase'][0]; res = []
    for p in pool:
        if p['key'] == cw['key']: continue
        if p['phase'][0] != c0 or abs(p['phase'][1] - cw['phase'][1]) > tol['ph'] and c0: continue
        da = abs(p['age'] - cw['age']); dv = abs(p['lg'][0] - cw['lg'][0]); dt = abs(p['lg'][1] - cw['lg'][1]); do = abs(p['lg'][2] - cw['lg'][2])
        if da > tol['age'] or dv > tol['vr'] or dt > tol['tilt'] or do > tol['off']: continue
        res.append((da / tol['age'] + dv / tol['vr'] + dt / tol['tilt'] + do / tol['off'], p))
    res.sort(key=lambda x: x[0]); return [p for _, p in res[:k]]

def credited(e, cws, L, tight, short_steady=False):
    """restricted ceiling for one episode: -> (credit?, success start step). Credit: the first hand contact that ended a stay came while the bowl was steady
    (a stay shorter than 0.5 s counts as not steady unless short_steady); or: solved with no hand-ended stay. Loose time = first lifted opening, tight = start of the touched stay."""
    if not cws: return (e['ok'] == 1 and e['wsB'] is not None, e['wsB']) if e['ok'] else (False, None)
    c = cws[0]; st_ = is_steady(c['win'], L) and (c['full'] or short_steady)
    if not st_: return (False, None)
    return (True, e['stays'][c['si']]['ws'] if tight else e['wsB'])
