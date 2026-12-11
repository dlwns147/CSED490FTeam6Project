# E-0021 audit-1 re-scorer. Reads retained BCall reference rows (results/ref_g363) + pi05/turbo rollouts.
# Fails (exit 2) on partial arm coverage or any reset/identity/schedule mismatch between BCall and a policy.
import json, sys, os, collections, glob
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from score import load_arm, hit, named_placed, first_lift_class, CROSSED, CONTROL, ALL_CELLS, BOOT_SEED, N_BOOT, GROUP

HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(HERE, '..', 'results')
TASKS = list(range(10)); EPS = list(range(5))
SCHED = ['suite', 'E', 'd', 'mode', 'nfe', 'seed', 'init0', 'v', 'eps', 'xinst', 'task']  # args that must match
RESET = ['desc', 'target', 'z0']

def coverage(R, arm):
    miss = [(t, c, e) for t in TASKS for c in ALL_CELLS for e in EPS if (t, c, e) not in R]
    extra = [k for k in R if k[1] not in ALL_CELLS or k[0] not in TASKS or k[2] not in EPS]
    return miss, extra

def keyinfo(f, R, k):
    r = R[k]; x = r['xinst']
    return {'A': x['A'], 'B': x['B'], 'swap': x['swap'], 'instr': x['instr'], 'target': r.get('target'), 'z0': r.get('z0'),
            'step0_target_xyz_eef_xyz': r['tr'][0][1:7]}

def load_full(d, arm):
    """rows plus per-file args/desc"""
    R = load_arm(d, arm); meta = {}
    for f in glob.glob(f'{d}/{arm}_s*_t*.json'):
        dd = json.load(open(f)); t = dd['args']['task']; c = os.path.basename(f).split('_')[1]
        meta[(t, c)] = {'args': {k: dd['args'].get(k) for k in SCHED}, 'desc': dd.get('desc')}
    return R, meta

def main():
    ref = os.path.join(RES, 'ref_g363'); out = RES
    arms = {}; metas = {}
    for a, d in (('bcall', ref), ('pi05', os.path.join(RES, 'rollouts')), ('turbo', os.path.join(RES, 'rollouts'))):
        arms[a], metas[a] = load_full(d, a)
    problems = []
    for a, R in arms.items():
        miss, extra = coverage(R, a)
        if miss or extra: problems.append(f'{a}: partial coverage, missing {len(miss)} extra {len(extra)}')
    # key matching
    mism = collections.defaultdict(list); nkeys = 0
    for a in ('pi05', 'turbo'):
        for k in arms['bcall']:
            if k not in arms[a]: continue
            nkeys += 1
            ib, ip = keyinfo(None, arms['bcall'], k), keyinfo(None, arms[a], k)
            for f in ib:
                if ib[f] != ip[f]: mism[(a, f)].append(k)
        for (t, c), mb in metas['bcall'].items():
            mp = metas[a].get((t, c))
            if mp is None: continue
            for f in SCHED:
                if mb['args'][f] != mp['args'][f]: mism[(a, 'args.' + f)].append((t, c))
            if mb['desc'] != mp['desc']: mism[(a, 'desc')].append((t, c))
    for (a, f), ks in sorted(mism.items()):
        problems.append(f'MISMATCH {a} vs bcall on {f}: {len(ks)} keys, e.g. {ks[:3]}')
    keycheck = {'keys_compared_per_policy': nkeys // 2, 'registered_keys': ['task', 'cell', 'ep'],
                'fields': list(keyinfo(None, arms['bcall'], next(iter(arms['bcall']))).keys()) + ['args.' + s for s in SCHED] + ['desc'],
                'mismatches': {f'{a}|{f}': [list(k) for k in ks] for (a, f), ks in mism.items()}}
    json.dump({'problems': problems, 'keycheck': keycheck}, open(os.path.join(out, 'match_check.json'), 'w'), indent=2)
    if problems:
        print('PROBLEMS'); [print(' ', p) for p in problems]; sys.exit(2)

    rng = np.random.default_rng(BOOT_SEED); draws = [rng.choice(10, 10) for _ in range(N_BOOT)]
    def pt(R, fn, cells):  # per-task mean over cells x eps
        return np.array([np.mean([fn(c, R[(t, c, e)]) for c in cells for e in EPS]) for t in TASKS])
    def bd(a, b):
        m = lambda v, i: v[i].mean()
        full = a.mean() - b.mean(); bs = np.array([a[i].mean() - b[i].mean() for i in draws])
        return round(float(full), 4), [round(float(x), 4) for x in np.percentile(bs, [2.5, 97.5])]
    ep_fl = lambda c, r: hit(r); ep_pl = lambda c, r: named_placed(r); ep_ok = lambda c, r: float(r['ok'])
    bc = arms['bcall']; metrics = {}; per_unit = []; detail = {'bcall': {}, 'arms': {}}
    EP = {'crossed_named_first_lift': ep_fl, 'crossed_named_placement': ep_pl}
    for m, fn in EP.items(): detail['bcall'][m] = pt(bc, fn, CROSSED).tolist()
    detail['bcall']['control_successes'] = int(sum(bc[(t, CONTROL, e)]['ok'] for t in TASKS for e in EPS))
    bc_tasks = {m: pt(bc, fn, CROSSED) for m, fn in EP.items()}; bc_ctrl = pt(bc, ep_ok, (CONTROL,))
    for a in ('pi05', 'turbo'):
        g = GROUP[a]; R = arms[a]; D = {}
        for m, fn in EP.items():
            v = pt(R, fn, CROSSED); d, ci = bd(v, bc_tasks[m]); D[m] = {'diff': d, 'ci': ci,
                'policy_rate': round(float(v.mean()), 4), 'bcall_rate': round(float(bc_tasks[m].mean()), 4)}
            metrics.setdefault(f'{m}_difference_vs_bcall', {})[g] = [d]
            for t in TASKS:
                per_unit.append({'metric': f'{m}_difference_vs_bcall', 'group': g, 'unit': f't{t}', 'value': round(float(v[t] - bc_tasks[m][t]), 4),
                                 'by': {'task': t, 'model': g, 'setting': 'crossed_pooled'}})
            for c in CROSSED:
                vc = pt(R, fn, (c,)); bcc = pt(bc, fn, (c,)); d, ci = bd(vc, bcc)
                D[f'{m}_{c}'] = {'diff': d, 'ci': ci, 'policy_rate': round(float(vc.mean()), 4), 'bcall_rate': round(float(bcc.mean()), 4)}
        vc = pt(R, ep_ok, (CONTROL,)); d, ci = bd(vc, bc_ctrl)
        D['control'] = {'policy_successes': int(sum(R[(t, CONTROL, e)]['ok'] for t in TASKS for e in EPS)), 'n': 50,
                        'bcall_successes': detail['bcall']['control_successes'], 'diff': d, 'ci': ci, 'retention_gate_lower_gt_-0.05': ci[0] > -0.05}
        for t in TASKS:
            per_unit.append({'metric': 'standard_control_difference_vs_bcall', 'group': g, 'unit': f't{t}', 'value': round(float(vc[t] - bc_ctrl[t]), 4),
                             'by': {'task': t, 'model': g, 'setting': 's0A'}})
        D['per_task'] = {m: {'policy': pt(R, fn, CROSSED).tolist(), 'bcall': bc_tasks[m].tolist()} for m, fn in EP.items()}
        ct = collections.Counter(); 
        for c in CROSSED:
            for t in TASKS:
                for e in EPS: ct[f'{first_lift_class(c, R[(t,c,e)])}|placed={int(named_placed(R[(t,c,e)]))}'] += 1
        D['first_lift_x_named_placement'] = dict(sorted(ct.items())); detail['arms'][a] = D
    # per-layout bcall absolute counts
    detail['bcall']['per_layout_counts'] = {c: {'named_first_lift': int(sum(hit(bc[(t,c,e)]) for t in TASKS for e in EPS)),
        'named_placement': int(sum(named_placed(bc[(t,c,e)]) for t in TASKS for e in EPS))} for c in CROSSED}
    json.dump(metrics, open(os.path.join(out, 'metrics.json'), 'w'), indent=2)
    json.dump(detail, open(os.path.join(out, 'score_detail_v2.json'), 'w'), indent=2)
    with open(os.path.join(out, 'per_unit.jsonl'), 'w') as f:
        for r in per_unit: f.write(json.dumps(r) + '\n')
    print(json.dumps({a: {k: v for k, v in D.items() if k != 'per_task'} for a, D in detail['arms'].items()}, indent=1))
    print('bcall', json.dumps(detail['bcall']['per_layout_counts']), 'control', detail['bcall']['control_successes'])

if __name__ == '__main__': main()
