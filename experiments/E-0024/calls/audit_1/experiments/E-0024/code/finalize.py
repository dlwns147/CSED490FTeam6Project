#!/usr/bin/env python3
"""E-0024 finalize: rollouts/*.json -> per_unit.jsonl, outputs.jsonl, metrics.json (+ finalize.done when complete).

usage: finalize.py --rollouts DIR --out RESULTS_DIR [--tasks 270,291] [--ns 0,1,2] [--partial-ok]
Complete = every (task, arm, noise draw) of the registered panel present and valid. An incomplete panel exits 1 and
writes NO finalize.done (with --partial-ok per_unit/metrics are still written for the cells that have both arms).
Run with the project python (numpy only), from experiments/E-0024/code.
"""
import argparse, json, os, sys, glob, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score as S
import run_panel as RP

ROBOT_IDS = [270, 291, 297, 303, 312, 315, 367, 372, 397, 407, 411, 412, 415, 417, 423,
             431, 432, 461, 463, 464, 479, 481, 495, 525, 531, 539, 551, 556, 557, 562]
JNT_LIMIT_RAD = 0.05      # joint-limit margin below which the opening counts as limit-linked
RATIO_SHORT = 0.6         # pert command < 0.6 x nominal command = deficient opening command


def load(p, t=None, arm=None, n=None):
    """Strict: the saved args must match the requested task / pose arm / noise draw / registered configuration and the
    aligned opening trace must be complete (run_panel.out_ok); otherwise the file counts as missing."""
    try:
        if not RP.out_ok(p, t, arm, n):
            return None, None
        d = json.load(open(p))
        return d, d['rows'][0]
    except Exception:
        return None, None


def start_across_draws(R, t, arm, nss):
    """Each arm's realized start must be identical across the noise draws: settled scene hashes (non-robot bodies / qpos),
    first-observation hash and initial arm joint pose. Returns (fixed, detail)."""
    s = [R[(t, arm, n)][1]['scene0'] for n in nss]
    h = {k: len({x[k] for x in s}) == 1 for k in ('nonrobot_bodies_sha', 'nonrobot_qpos_sha', 'obs0_sha')}
    dq = max(float(np.abs(np.array(x['arm_qpos']) - np.array(s[0]['arm_qpos'])).max()) for x in s)
    h['arm_qpos_maxdiff_rad'] = dq
    return bool(all(v for k, v in h.items() if k != 'arm_qpos_maxdiff_rad') and dq <= 1e-9), h


def pair_check(R, t, nss):
    """Eligibility of one cell's matched pose pair (nominal vs perturbed), checked before placement outcomes are used:
    identical settled non-robot scene state and the pose intervention present (arm joints differ), and each arm's realized start (scene hashes, first observation, initial joint pose) identical across the noise draws."""
    out = []
    fx = {arm: start_across_draws(R, t, arm, nss) for arm in ('nom', 'pert')}
    for n in nss:
        a, b = R[(t, 'nom', n)][1], R[(t, 'pert', n)][1]
        sa, sb = a['scene0'], b['scene0']
        same_scene = sa['nonrobot_bodies_sha'] == sb['nonrobot_bodies_sha'] and sa['nonrobot_qpos_sha'] == sb['nonrobot_qpos_sha']
        bd = max((float(np.abs(np.array(sa['bodies'][k]) - np.array(sb['bodies'][k])).max()) for k in sa['bodies']), default=0.0) if set(sa['bodies']) == set(sb['bodies']) else 9.0
        dq = float(np.abs(np.array(sa['arm_qpos']) - np.array(sb['arm_qpos'])).max())
        out.append(dict(task=t, noise=n, same_nonrobot_scene=bool(same_scene), nonrobot_body_maxdiff=bd, arm_qpos_max_diff_rad=dq,
                        pose_differs=bool(dq > 1e-3), obs0_sha_nom=sa['obs0_sha'], obs0_sha_pert=sb['obs0_sha'],
                        start_fixed_nom=fx['nom'][0], start_fixed_pert=fx['pert'][0], start_detail=dict(nom=fx['nom'][1], pert=fx['pert'][1]),
                        eligible=bool(same_scene and dq > 1e-3 and fx['nom'][0] and fx['pert'][0])))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rollouts', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--tasks', default=''); ap.add_argument('--ns', default='0,1,2')
    ap.add_argument('--partial-ok', action='store_true')
    ap.add_argument('--no-done', action='store_true')
    A = ap.parse_args()
    tasks = [int(t) for t in A.tasks.split(',') if t] or ROBOT_IDS
    nss = [int(x) for x in A.ns.split(',') if x != '']
    os.makedirs(A.out, exist_ok=True)
    R, missing, used = {}, [], []
    for t in tasks:
        for arm in ('nom', 'pert'):
            for n in nss:
                p = f'{A.rollouts}/{arm}_t{t}_n{n}.json'
                d, r = load(p, t, arm, n)
                if r is None: missing.append(f'{arm}_t{t}_n{n}'); continue
                R[(t, arm, n)] = (d, r); used.append(os.path.basename(p))
    # a cell is usable only with both arms and all draws
    cells_all = [t for t in tasks if all((t, a, n) in R for a in ('nom', 'pert') for n in nss)]
    pc = [x for t in cells_all for x in pair_check(R, t, nss)]
    inelig = sorted({x['task'] for x in pc if not x['eligible']})
    cells = [t for t in cells_all if t not in inelig]       # placement / mechanism rows use eligible pairs only
    pu, outs = [], []
    cellinfo = {}
    for t in cells:
        base = S.base_task(R[(t, 'pert', nss[0])][0]['desc'])
        by = {'base_task': base, 'task': str(t)}
        info = dict(base=base, rescue=[], om={}, ok={})
        for arm in ('nom', 'pert'):
            rows = [R[(t, arm, n)][1] for n in nss]
            info['ok'][arm] = S.cell_mean_ok(rows)
            # early termination (valid trace, < 8 executed steps): placement kept, opening inconclusive
            info['om'][arm] = [S.opening_metrics(r) if RP.trace_status(r)[1] else dict(motion_class='inconclusive', inconclusive=True) for r in rows]
            li = [S.lift_identity(r) for r in rows]
            for n, r, om, l in zip(nss, rows, info['om'][arm], li):
                outs.append(dict(task=t, arm=arm, noise=n, base=base, ok=bool(r['ok']), t_end=r.get('t'),
                                 t_ok=r.get('t_ok'), t_lift=r.get('t_lift'), lift=l, ninf=r.get('ninf'),
                                 dmin=r.get('dmin'), opening=om))
            nm = 'nominal' if arm == 'nom' else 'perturbed'
            pu.append(dict(metric='placement_success', group=nm, unit=str(t), value=info['ok'][arm], by=by))
            pu.append(dict(metric='intended_lift_fraction', group=nm, unit=str(t),
                           value=float(np.mean([l == 'intended' for l in li])), by=by))
        pu.append(dict(metric='nominal_minus_perturbed_placement', group='benchmark_pairs', unit=str(t),
                       value=info['ok']['nom'] - info['ok']['pert'], by=by))
        # nominal-only success draws (same noise draw index in both arms)
        info['rescue'] = [i for i, n in enumerate(nss) if R[(t, 'nom', n)][1]['ok'] and not R[(t, 'pert', n)][1]['ok']]
        cellinfo[t] = info
    # --- mechanism readouts on qualified (repeatable nominal-only rescue) cells ---
    need = min(2, len(nss))
    qual = {t: i for t, i in cellinfo.items() if len(i['rescue']) >= need}
    cmd_cells, pos_cells, sides = {}, {}, []
    for t, i in qual.items():
        ri = i['rescue']
        P = [i['om']['pert'][k] for k in ri]; N = [i['om']['nom'][k] for k in ri]
        if all(p['motion_class'] == 'command_limited' and not nn.get('inconclusive') and p['cmd_mag_mm'] < RATIO_SHORT * max(nn['cmd_mag_mm'], 1e-9)
               for p, nn in zip(P, N)):
            cmd_cells[t] = float(np.mean([p['eef_lat_mm'] - nn['eef_lat_mm'] for p, nn in zip(P, N)]))
        if all(p['motion_class'] == 'execution_limited' and p.get('min_jnt_margin_rad', 9) < JNT_LIMIT_RAD for p in P):
            pos_cells[t] = float(np.mean([p.get('min_jnt_margin_rad', 9) for p in P]))
    both_sides = bool(any(v > 0 for v in cmd_cells.values()) and any(v < 0 for v in cmd_cells.values()))
    bases = sorted({i['base'] for i in cellinfo.values()})
    for b in bases:
        tc = [t for t in cmd_cells if cellinfo[t]['base'] == b]; tp = [t for t in pos_cells if cellinfo[t]['base'] == b]
        by = {'base_task': b}
        pu.append(dict(metric='replicated_command_signature_tasks', group='qualified_benchmark_pairs', unit=b,
                       value=float(bool(tc) and both_sides), by=by))
        pu.append(dict(metric='replicated_posture_signature_tasks', group='qualified_benchmark_pairs', unit=b,
                       value=float(bool(tp)), by=by))
    nomd = {(t, n): bool(R[(t, 'nom', n)][1]['ok']) for t in cells for n in nss}
    pertd = {(t, n): bool(R[(t, 'pert', n)][1]['ok']) for t in cells for n in nss}
    disc = S.discordance(nomd, pertd, {t: cellinfo[t]['base'] for t in cells})
    pairs = [dict(base=i['base'], nom_ok=i['ok']['nom'], pert_ok=i['ok']['pert']) for i in cellinfo.values()]
    boot = S.paired_placement_bootstrap(pairs) if pairs else None
    metrics = dict(n_cells=len(cells), cells_ineligible=inelig, discordance_by_base_task=disc,
                   discordance_unit='matched (cell, noise-seed) pairs; nom_only = nominal ok & perturbed not (rescue); pert_only = reverse',
                   n_pairs_checked=len(pc),  cells_missing=[t for t in tasks if t not in cells], missing_rollouts=missing,
                   placement_pair=boot, qualified_cells=sorted(qual), command_signature_cells=cmd_cells,
                   command_both_sides=both_sides, posture_signature_cells=pos_cells,
                   command_signature_tasks=len({cellinfo[t]['base'] for t in cmd_cells}) if both_sides else 0,
                   posture_signature_tasks=len({cellinfo[t]['base'] for t in pos_cells}),
                   reference_qualified=False,
                   note='calibration-trace reference qualification not implemented: mechanism rows are screening only')
    w = lambda n, rows: open(f'{A.out}/{n}', 'w').write(''.join(json.dumps(r) + '\n' for r in rows))
    w('per_unit.jsonl', pu); w('outputs.jsonl', outs); w('pair_check.jsonl', pc)
    json.dump(metrics, open(f'{A.out}/metrics.json', 'w'), indent=1)
    complete = not missing
    print(f'cells={len(cells)}/{len(tasks)} missing_rollouts={len(missing)} complete={complete}')
    print(json.dumps({k: metrics[k] for k in ('placement_pair', 'cells_ineligible',  'qualified_cells', 'command_signature_tasks',
                                                'posture_signature_tasks')}))
    if complete and not A.no_done:
        open(f'{A.out}/finalize.done', 'w').write('\n'.join(sorted(used)) + '\n')
    elif not complete and not A.partial_ok:
        for f in ('finalize.done',):
            if os.path.exists(f'{A.out}/{f}'): os.remove(f'{A.out}/{f}')
        sys.exit(1)


if __name__ == '__main__':
    main()
