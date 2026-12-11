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

ROBOT_IDS = [270, 291, 297, 303, 312, 315, 367, 372, 397, 407, 411, 412, 415, 417, 423,
             431, 432, 461, 463, 464, 479, 481, 495, 525, 531, 539, 551, 556, 557, 562]
JNT_LIMIT_RAD = 0.05      # joint-limit margin below which the opening counts as limit-linked
RATIO_SHORT = 0.6         # pert command < 0.6 x nominal command = deficient opening command


def load(p):
    try:
        d = json.load(open(p)); r = d['rows']
        if len(r) == 1 and 'ok' in r[0] and 'tr' in r[0] and 'tr2' in r[0]:
            return d, r[0]
    except Exception:
        pass
    return None, None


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
                d, r = load(p)
                if r is None: missing.append(f'{arm}_t{t}_n{n}'); continue
                R[(t, arm, n)] = (d, r); used.append(os.path.basename(p))
    # a cell is usable only with both arms and all draws
    cells = [t for t in tasks if all((t, a, n) in R for a in ('nom', 'pert') for n in nss)]
    pu, outs = [], []
    cellinfo = {}
    for t in cells:
        base = S.base_task(R[(t, 'pert', nss[0])][0]['desc'])
        by = {'base_task': base, 'task': str(t)}
        info = dict(base=base, rescue=[], om={}, ok={})
        for arm in ('nom', 'pert'):
            rows = [R[(t, arm, n)][1] for n in nss]
            info['ok'][arm] = S.cell_mean_ok(rows)
            info['om'][arm] = [S.opening_metrics(r) for r in rows]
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
        if all(p['motion_class'] == 'command_limited' and p['cmd_mag_mm'] < RATIO_SHORT * max(nn['cmd_mag_mm'], 1e-9)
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
    pairs = [dict(base=i['base'], nom_ok=i['ok']['nom'], pert_ok=i['ok']['pert']) for i in cellinfo.values()]
    boot = S.paired_placement_bootstrap(pairs) if pairs else None
    metrics = dict(n_cells=len(cells), cells_missing=[t for t in tasks if t not in cells], missing_rollouts=missing,
                   placement_pair=boot, qualified_cells=sorted(qual), command_signature_cells=cmd_cells,
                   command_both_sides=both_sides, posture_signature_cells=pos_cells,
                   command_signature_tasks=len({cellinfo[t]['base'] for t in cmd_cells}) if both_sides else 0,
                   posture_signature_tasks=len({cellinfo[t]['base'] for t in pos_cells}),
                   reference_qualified=False,
                   note='calibration-trace reference qualification not implemented: mechanism rows are screening only')
    w = lambda n, rows: open(f'{A.out}/{n}', 'w').write(''.join(json.dumps(r) + '\n' for r in rows))
    w('per_unit.jsonl', pu); w('outputs.jsonl', outs)
    json.dump(metrics, open(f'{A.out}/metrics.json', 'w'), indent=1)
    complete = not missing
    print(f'cells={len(cells)}/{len(tasks)} missing_rollouts={len(missing)} complete={complete}')
    print(json.dumps({k: metrics[k] for k in ('placement_pair', 'qualified_cells', 'command_signature_tasks',
                                                'posture_signature_tasks')}))
    if complete and not A.no_done:
        open(f'{A.out}/finalize.done', 'w').write('\n'.join(sorted(used)) + '\n')
    elif not complete and not A.partial_ok:
        for f in ('finalize.done',):
            if os.path.exists(f'{A.out}/{f}'): os.remove(f'{A.out}/{f}')
        sys.exit(1)


if __name__ == '__main__':
    main()
