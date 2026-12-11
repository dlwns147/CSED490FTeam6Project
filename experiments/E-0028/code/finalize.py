#!/usr/bin/env python3
"""E-0028 finalize: cells/*.json (one per Robot-init cell, from run_cells.py) -> per_unit.jsonl, outputs.jsonl, metrics.json, sanity.json.
python3 code/finalize.py --cells results/cells --out results [--tasks 270,291] [--synth results/cells/synth_t271.json] [--partial-ok]
finalize.done is written only if every expected cell is present and valid (>= 20 verified pairs and no cell missing)."""
import argparse, glob, json, math, os, sys, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fc_query import heading_rec, wrap
ROBOT_IDS = [270, 291, 297, 303, 312, 315, 367, 372, 397, 407, 411, 412, 415, 417, 423, 431, 432, 461, 463, 464, 479, 481, 495, 525, 531, 539, 551, 556, 557, 562]
WIN = {'primary': (0, 8), 'delayed': (2, 10)}   # plan[0:8] registered (no simulated delay); plan[2:10] = what the d=2 async rollout executes
RTOL = 5e-5      # E-0024 traces store actions rounded to 4 decimals


def base_task(desc): return desc.split(' view ')[0].strip() if ' view ' in desc else desc.strip()


def sgn(x): return 0 if x == 0 else (1 if x > 0 else -1)


def replay_check(task, rows, rec_dirs):
    """student plan[2:10] vs the executed actions in E-0024 rollouts (pert/nom, draw n) for the same cell; returns list of dicts."""
    out = []
    for site, dd in rec_dirs:
        for arm, pose in (('pert', 'perturbed'), ('nom', 'nominal')):
            for ns in (0, 1, 2):
                p = f'{dd}/{arm}_t{task}_n{ns}.json'
                if not os.path.exists(p): continue
                try: tr = np.array(json.load(open(p))['rows'][0]['tr'])
                except Exception: continue
                i0 = next((i for i, x in enumerate(tr) if np.abs(x[12:15]).sum() > 1e-6), None)
                mine = [r for r in rows if r['pose'] == pose and r['ns'] == ns]
                if i0 is None or not mine or len(tr) < i0 + 8: continue
                st = np.array(mine[0]['student'])[2:10, :3]
                out.append(dict(task=task, site=site, pose=pose, ns=ns, maxdiff=float(np.abs(tr[i0:i0 + 8, 12:15] - st).max())))
    return out


def boot(vals, clusters, n=2000, seed=0):
    rng = random.Random(seed); cl = {}
    for v, c in zip(vals, clusters): cl.setdefault(c, []).append(v)
    ks = list(cl); ms = []
    for _ in range(n):
        s = [x for k in (rng.choice(ks) for _ in ks) for x in cl[k]]
        ms.append(sum(s) / len(s))
    ms.sort(); return [ms[int(0.025 * n)], ms[int(0.975 * n) - 1]]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--cells', default='results/cells'); ap.add_argument('--out', default='results'); ap.add_argument('--tasks', default='')
    ap.add_argument('--synth', default=''); ap.add_argument('--partial-ok', action='store_true')
    ap.add_argument('--rec', default='../E-0024/results/smoke/rollouts:gs09,../E-0024/results/rollouts:gs09,../E-0024/results/legacy_gs11/rollouts:gs11')
    A = ap.parse_args(); os.makedirs(A.out, exist_ok=True)
    tasks = [int(t) for t in A.tasks.split(',') if t] or ROBOT_IDS
    rec_dirs = [(x.split(':')[1], x.split(':')[0]) for x in A.rec.split(',')]
    cells, missing, excluded, used = {}, [], [], []
    for t in tasks:
        p = f'{A.cells}/cell_t{t}.json'
        try: d = json.load(open(p)); assert len(d['rows']) == 6; cells[t] = d; used.append(os.path.basename(p))
        except Exception: missing.append(t)
    rp = {}
    for t, d in list(cells.items()):
        why = []
        if d['iso']['max_obj_shift'] > 1e-6: why.append(f"object shift {d['iso']['max_obj_shift']:.2e}")
        if np.linalg.norm(d['d']) < 1e-4: why.append('no planar start offset')
        ok_all = [x for x in replay_check(t, d['rows'], rec_dirs)]; rp[t] = ok_all
        bad = [x for x in ok_all if x['site'] == 'gs09' and x['maxdiff'] > RTOL]
        if bad: why.append(f"no-op replay mismatch {max(b['maxdiff'] for b in bad):.2e}")
        if why: excluded.append(dict(task=t, why=why)); del cells[t]
    ex_ids = {e['task'] for e in excluded}
    outputs, per_unit, cellrec = [], [], {}
    for t, d in cells.items():
        base = base_task(d['desc']); by = {'base_task': base, 'task': str(t)}; cr = dict(base=base)
        tgt = np.array(d['tgt']); dd = np.array(d['d']); un = np.array(d['un'])
        for wn, (a, b) in WIN.items():
            for pose in ('perturbed', 'nominal'):
                for m in ('student', 'teacher'):
                    sg = []
                    for r in [r for r in d['rows'] if r['pose'] == pose]:
                        h = heading_rec(np.array(r[m])[a:b], r['hand'], tgt, dd, un); sg.append(h)
                        if wn == 'primary':
                            outputs.append(dict(task=t, pose=pose, model=m, ns=r['ns'], chunk8=np.array(r[m])[a:b].round(5).tolist(), heading=h))
                    cr[(wn, pose, m)] = dict(signed=float(np.mean([h['signed'] for h in sg])), absigned=float(np.mean([abs(h['signed']) for h in sg])),
                                             maj=sgn(sum(sgn(h['signed']) for h in sg)), sat=float(np.mean([h['sat'] for h in sg])), satfrac=float(np.mean([h['sat_frac'] for h in sg])),
                                             unsigned=float(np.mean([h['e'] for h in sg])))
        # divergence teacher-student (first 8, all 7 dims)
        for pose in ('perturbed', 'nominal'):
            cr[('div', pose)] = float(np.mean([np.linalg.norm(np.array(r['student'])[:8] - np.array(r['teacher'])[:8]) for r in d['rows'] if r['pose'] == pose]))
        cellrec[t] = cr
        P = lambda m, v, g, val, w='primary', **kw: per_unit.append(dict(metric=m, group=g, unit=str(t), value=float(val), by=by, **kw))
        pr = lambda w: cr[(w, 'perturbed', 'teacher')]; ps = lambda w: cr[(w, 'perturbed', 'student')]
        P('teacher_signed_heading_error_perturbed', 0, 'teacher_perturbed_starts', pr('primary')['signed'])
        P('bcall_signed_heading_error_perturbed', 0, 'bcall_perturbed_starts', ps('primary')['signed'])
        P('teacher_student_heading_sign_agreement_rate', 0, 'paired_reset_states', float(pr('primary')['maj'] == ps('primary')['maj'] and pr('primary')['maj'] != 0))
        for m, g in (('teacher', 'teacher'), ('student', 'bcall')):
            for pose, pn in (('perturbed', 'perturbed_starts'), ('nominal', 'nominal_starts')):
                c = cr[('primary', pose, m)]
                P(f'{g}_signed_heading_error_{pose}' if pose == 'nominal' else f'{g}_signed_heading_error_perturbed_ref', 0, f'{g}_{pn}', c['signed'])
                P(f'{g}_abs_signed_heading_error', 0, f'{g}_{pn}', c['absigned'])
                P(f'{g}_saturation_rate', 0, f'{g}_{pn}', c['sat'])
                P(f'{g}_signed_heading_error_delayed_window', 0, f'{g}_{pn}', cr[('delayed', pose, m)]['signed'])
        P('divergence_delta_delta', 0, 'teacher_vs_bcall', cr[('div', 'perturbed')] - cr[('div', 'nominal')])
    # drop the _ref duplicates of the registered perturbed metrics
    per_unit = [r for r in per_unit if not r['metric'].endswith('_perturbed_ref')]
    n = len(cells); T = lambda m, w='primary', pose='perturbed': [cellrec[t][(w, pose, m)]['signed'] for t in cellrec]
    cl = [cellrec[t]['base'] for t in cellrec]
    metrics = dict(n_cells_expected=len(tasks), n_verified=n, missing=missing, excluded=excluded, underpowered=n < 20)
    if n:
        for m, nm in (('teacher', 'teacher'), ('student', 'bcall')):
            v = T(m); metrics[f'{nm}_signed_heading_error_perturbed'] = dict(mean=float(np.mean(v)), ci95=boot(v, cl), n=n, per_seed_pos_frac=float(np.mean([x > 0 for x in v])))
            vn = T(m, pose='nominal'); metrics[f'{nm}_signed_heading_error_nominal'] = dict(mean=float(np.mean(vn)), ci95=boot(vn, cl))
            metrics[f'{nm}_mean_abs_nominal'] = float(np.mean([cellrec[t][('primary', 'nominal', m)]['absigned'] for t in cellrec]))
            metrics[f'{nm}_sat_rate'] = {p: float(np.mean([cellrec[t][('primary', p, m)]['sat'] for t in cellrec])) for p in ('perturbed', 'nominal')}
            metrics[f'{nm}_signed_perturbed_delayed_window'] = float(np.mean(T(m, 'delayed')))
        ag = [float(cellrec[t][('primary', 'perturbed', 'teacher')]['maj'] == cellrec[t][('primary', 'perturbed', 'student')]['maj'] != 0) for t in cellrec]
        metrics['teacher_student_heading_sign_agreement_rate'] = dict(mean=float(np.mean(ag)), ci95=boot(ag, cl), n=n)
        metrics['divergence'] = dict(perturbed=float(np.mean([cellrec[t][('div', 'perturbed')] for t in cellrec])), nominal=float(np.mean([cellrec[t][('div', 'nominal')] for t in cellrec])))
    # sanity
    san = dict(replay=dict(n=sum(len(v) for v in rp.values()), gs09_max=max([x['maxdiff'] for v in rp.values() for x in v if x['site'] == 'gs09'] or [None], key=lambda z: -1 if z is None else z),
                           gs11_max=max([x['maxdiff'] for v in rp.values() for x in v if x['site'] == 'gs11'] or [None], key=lambda z: -1 if z is None else z),
                           tol=RTOL, cells_with_record=sorted(t for t, v in rp.items() if v)))
    if n:
        a = metrics['teacher_mean_abs_nominal']; s = metrics['teacher_sat_rate']['nominal']
        san['b_teacher_nominal'] = dict(mean_abs_signed=a, sat_rate=s, expected='< 0.05 rad and < 0.10', passed=bool(a < 0.05 and s < 0.10))
    if A.synth and os.path.exists(A.synth):
        sd = json.load(open(A.synth)); dd = np.array(sd['d']); un = np.array(sd['un']); tgt = np.array(sd['tgt'])
        sy = {m: [heading_rec(np.array(r[m])[:8], r['hand'], tgt, dd, un)['signed'] for r in sd['rows'] if r['pose'] == 'synthetic_x'] for m in ('teacher', 'student')}
        san['c_synthetic_offset'] = dict(offset=sd['d'], teacher_signed=sy['teacher'], student_signed=sy['student'], expected='teacher mean > 0', passed=bool(np.mean(sy['teacher']) > 0))
    san['d_isolation'] = dict(excluded=excluded, max_obj_shift=max([c['iso']['max_obj_shift'] for c in cells.values()] or [None], key=lambda z: -1 if z is None else z))
    metrics['sanity'] = san
    metrics['void'] = bool(n and not san['b_teacher_nominal']['passed'])
    with open(f'{A.out}/per_unit.jsonl', 'w') as f: f.writelines(json.dumps(r) + '\n' for r in per_unit)
    with open(f'{A.out}/outputs.jsonl', 'w') as f: f.writelines(json.dumps(r) + '\n' for r in outputs)
    json.dump(metrics, open(f'{A.out}/metrics.json', 'w'), indent=1); json.dump(san, open(f'{A.out}/sanity.json', 'w'), indent=1)
    done = not missing and n >= 20 and not A.partial_ok
    if os.path.exists(f'{A.out}/finalize.done'): os.remove(f'{A.out}/finalize.done')
    if done: open(f'{A.out}/finalize.done', 'w').write(json.dumps(dict(used=used, n_verified=n, void=metrics['void'])) + '\n')
    print(json.dumps({k: v for k, v in metrics.items() if k != 'sanity'}, indent=1)); print('sanity:', json.dumps(san, indent=1))
    print('finalize.done' if done else f'NOT FINAL: missing={missing} n_verified={n} partial_ok={A.partial_ok}')
    sys.exit(0 if done else 1)


main()
