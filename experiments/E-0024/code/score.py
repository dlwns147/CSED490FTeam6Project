#!/usr/bin/env python3
"""E-0024 scoring library: paired placement, opening-command / posture signatures.

Pure functions over the rollout JSON rows (schema produced by rt_eval_exp.py with --trace --rtraj):
  tr  row  = [t, obj_x,obj_y,obj_z, eef_x,eef_y,eef_z, grip, vcur, held, fin0,fin1, act_x,act_y,act_z]
  tr2 row  = [t, arm_q(7), jnt_margin(7), ncon, act(7)]       # act(7)=executed command; arm margins in rad

Conventions (fixed before scoring, from the deployed OSC: 1 action unit = 5 cm per control step):
  - "opening" = the first K=8 *executed* control steps (leading inference-delay holds, act==0, are skipped).
  - commanded horizontal displacement d_cmd = 0.05 * sum_{first8} act[:2]   (metres, world xy).
  - realized horizontal displacement d_eef  = eef_xy[end] - eef_xy[start]   (metres, world xy).
  - target bearing u = unit(target_xy - eef_start_xy); lateral axis = Rot+90deg(u) about world up.
  - signed lateral residual = displacement . lateral_unit (mm). Mirroring the axis negates it.

The placement success per cell is the env's own is_success flag ('ok'), averaged over the policy-noise draws.
"""
import numpy as np

UNIT_M = 0.05          # OSC: 1 action unit -> 5 cm / step
LIFT_TH = 0.02         # m, "lifted" = object rose >= 2 cm (matches the P-XINST lift convention)
SAT = 0.99             # |act| at/above this is a saturated (clipped) command
KOPEN = 8              # first 8 executed actions


def base_task(desc):
    """Base task string shared by a Robot-init cell and its nominal twin (strip the ' view ... initstate' tag)."""
    return desc.split(' view ')[0].strip() if ' view ' in desc else desc.strip()


def _eef_xy(tr, i):
    return np.array(tr[i][4:6], dtype=float)


def _target_xy(tr, i=0):
    return np.array(tr[i][1:3], dtype=float)


def _first_exec(tr):
    """Index of the first executed (non-hold) control step; holds have act[:3]==0."""
    for i, r in enumerate(tr):
        if np.abs(np.array(r[12:15])).sum() > 1e-6:
            return i
    return 0


def lateral_unit(target_xy, eef0_xy):
    u = target_xy - eef0_xy
    n = np.linalg.norm(u)
    u = u / n if n > 1e-9 else np.array([1.0, 0.0])
    return np.array([-u[1], u[0]])  # +90 deg about world up


def classify_motion(cmd_mag, eef_mag, ratio_cmd=0.6, ratio_exec=0.4):
    """Known-answer core: did the gripper fall short because the COMMAND was short, or because a feasible
    command was truncated during execution? Compares realized vs commanded horizontal magnitude.
      'command_limited'   : realized tracks the (short) command        -> supports an opening-command cause.
      'execution_limited' : command was large but little motion realized -> supports a posture/contact cause.
      'mixed'             : in between (inconclusive for this cell).
    """
    if cmd_mag < 1e-6:
        return 'command_limited'  # commanded ~nothing and nothing moved
    r = eef_mag / cmd_mag
    if r >= ratio_cmd:
        return 'command_limited'
    if r <= ratio_exec:
        return 'execution_limited'
    return 'mixed'


def exec_steps(row, k=KOPEN):
    """tr3 entries of the first k executed (plan-sourced, acts incremented) control steps, aligned by execution index.
    Each carries decision index t_plan, in-plan index i, raw/clipped command, applied controller goal, pre/post eef."""
    out, prev = [], 0
    for e in row.get('tr3', []):
        if e['acts'] > prev:
            out.append(e)
        prev = e['acts']
        if len(out) >= k:
            break
    return out


def opening_metrics_tr3(row, k=KOPEN):
    st = exec_steps(row, k)
    sc = (row.get('ctrl', {}).get('output_max') or [UNIT_M])[0]
    raw = np.array([e['raw'][:3] for e in st], dtype=float); clip = np.array([e['clip'][:3] for e in st], dtype=float)
    ee_pre = np.array([e['ee_pre'] for e in st], dtype=float); ee_post = np.array([e['ee_post'] for e in st], dtype=float)
    goal = np.array([e['goal_pos'] for e in st], dtype=float)
    tr = row['tr']; tgt = _target_xy(tr, 0)
    d_raw = sc * raw[:, :2].sum(0); d_clip = sc * clip[:, :2].sum(0)
    d_goal = (goal - ee_pre)[:, :2].sum(0)          # applied controller targets (each relative to the pre-step pose)
    d_eef = ee_post[-1, :2] - ee_pre[0, :2]          # realized, first executed step start -> k-th step end
    lat = lateral_unit(tgt, ee_pre[0, :2])
    return dict(i0=int(st[0]['t']), n=len(st), source='tr3', t_plan=[e['t_plan'] for e in st], exec_t=[e['t'] for e in st],
                cmd_mag_mm=float(np.linalg.norm(d_raw) * 1000), clip_mag_mm=float(np.linalg.norm(d_clip) * 1000),
                goal_mag_mm=float(np.linalg.norm(d_goal) * 1000), eef_mag_mm=float(np.linalg.norm(d_eef) * 1000),
                cmd_lat_mm=float(np.dot(d_raw, lat) * 1000), clip_lat_mm=float(np.dot(d_clip, lat) * 1000),
                goal_lat_mm=float(np.dot(d_goal, lat) * 1000), eef_lat_mm=float(np.dot(d_eef, lat) * 1000),
                sat_frac=float(np.mean(np.abs(raw) >= SAT)), clipped_frac=float(np.mean(np.abs(np.array([e['raw'][:3] for e in st])) > 1.0)),
                motion_class=classify_motion(np.linalg.norm(d_clip), np.linalg.norm(d_eef)))


def robot_contact_onset(row, k=KOPEN):
    """First executed-step index (0-based) with a robot contact involving a non-robot body, and the pairs; None if none."""
    for j, e in enumerate(exec_steps(row, k)):
        ps = [p for p in e.get('robot_contacts', []) if not (_isrobot(p[0]) and _isrobot(p[1]))]
        if ps:
            return j, ps
    return None, []


def _isrobot(n):
    return n.startswith('robot0') or n.startswith('gripper0') or n.startswith('mount0')


def opening_metrics(row, k=KOPEN):
    """Opening-motion readout for one episode row. Returns a dict of horizontal (xy) quantities."""
    if row.get('tr3') and len(exec_steps(row, k)) == k and all('goal_pos' in e for e in exec_steps(row, k)):
        m = opening_metrics_tr3(row, k)
        tr2 = row.get('tr2'); ts = set(m['exec_t'])
        seg = [r for r in (tr2 or []) if r[0] in ts]
        if seg:
            m['min_jnt_margin_rad'] = float(np.array([r[8:15] for r in seg], dtype=float).min())
        j, ps = robot_contact_onset(row, k)
        m['contact_onset_exec_idx'] = j; m['contact_pairs'] = ps[:6]; m['ncon_max'] = int(max(e['ncon'] for e in exec_steps(row, k)))
        return m
    tr = row['tr']
    i0 = _first_exec(tr)
    iend = min(i0 + k, len(tr) - 1)
    acts = np.array([tr[i][12:15] for i in range(i0, min(i0 + k, len(tr)))], dtype=float)  # executed xyz
    d_cmd = UNIT_M * acts[:, :2].sum(0) if len(acts) else np.zeros(2)
    eef0 = _eef_xy(tr, i0)
    d_eef = _eef_xy(tr, iend) - eef0
    lat = lateral_unit(_target_xy(tr, i0), eef0)
    sat_frac = float(np.mean(np.abs(acts[:, :3]) >= SAT)) if len(acts) else 0.0
    m = dict(
        i0=i0, n=len(acts),
        cmd_mag_mm=float(np.linalg.norm(d_cmd) * 1000),
        eef_mag_mm=float(np.linalg.norm(d_eef) * 1000),
        cmd_lat_mm=float(np.dot(d_cmd, lat) * 1000),
        eef_lat_mm=float(np.dot(d_eef, lat) * 1000),
        sat_frac=sat_frac,
        motion_class=classify_motion(np.linalg.norm(d_cmd), np.linalg.norm(d_eef)),
    )
    tr2 = row.get('tr2')
    if tr2:
        seg = [r for r in tr2 if i0 <= r[0] < i0 + k]
        if seg:
            margins = np.array([r[8:15] for r in seg], dtype=float)
            m['min_jnt_margin_rad'] = float(margins.min())
            m['ncon_max'] = int(max(r[15] for r in seg))
    return m


def lift_identity(row):
    """intended / other / none, from per-object highest rise; placement from the env flag + target final pos."""
    rise = row.get('rise', {})
    tgt = row.get('target')
    movable = [k for k in rise if not any(k.startswith(p) for p in ('wooden_cabinet', 'flat_stove', 'plate', 'basket'))]
    intended = rise.get(tgt, 0.0) >= LIFT_TH
    other = any(rise.get(k, 0.0) >= LIFT_TH for k in movable if k != tgt)
    if intended:
        return 'intended'
    if other:
        return 'other'
    return 'none'


# ---- aggregation ----

def cell_mean_ok(draws):
    """Mean placement success over the policy-noise draws of one (cell, arm)."""
    return float(np.mean([bool(d['ok']) for d in draws]))


def paired_placement_bootstrap(pairs, n_boot=20000, seed=20261201):
    """pairs: list of dicts {base, nom_ok(mean frac), pert_ok(mean frac)} (one per verified cell).
    Point estimate = mean of the per-cell paired differences (cell-weighted). Uncertainty: resample base-task clusters
    with replacement and keep every cell of a drawn cluster (so cell weighting is retained); percentile 95% interval."""
    import collections
    by = collections.defaultdict(list)
    for p in pairs:
        by[p['base']].append(p['nom_ok'] - p['pert_ok'])
    bases = list(by)
    arrs = {b: np.array(by[b], dtype=float) for b in bases}
    point = float(np.mean(np.concatenate([arrs[b] for b in bases])))
    rng = np.random.default_rng(seed)
    boot = []
    for _ in range(n_boot):
        bb = rng.integers(0, len(bases), len(bases))
        boot.append(np.concatenate([arrs[bases[j]] for j in bb]).mean())
    lo, hi = np.percentile(boot, [2.5, 97.5])
    return dict(point_pp=100 * point, lo_pp=100 * lo, hi_pp=100 * hi, n_cells=len(pairs), n_bases=len(bases))


def discordance(nom, pert, base_of):
    """nom / pert: dict (cell, noise) -> bool success on matched (cell, noise-seed) pairs. Counts both directions by base task."""
    import collections
    tab = collections.defaultdict(lambda: dict(n=0, nom_only=0, pert_only=0, both=0, neither=0))
    for key in nom:
        if key not in pert:
            continue
        b = base_of[key[0]]; a, p = bool(nom[key]), bool(pert[key])
        for t in (tab[b], tab['ALL']):
            t['n'] += 1
            t['nom_only' if a and not p else 'pert_only' if p and not a else 'both' if a else 'neither'] += 1
    return {b: dict(v) for b, v in tab.items()}
