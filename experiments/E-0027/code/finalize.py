#!/usr/bin/env python3
"""E-0027 finalize: rollouts (pert n0,n1,n2; nom n0,n1,n2, all with scene0) + g339/g338 references -> per_unit.jsonl,
outputs.jsonl, metrics.json (+ finalize.done when the registered panel is complete).

usage: finalize.py --rollouts DIR --out RESULTS_DIR [--tasks 270,412] [--ref DIR] [--bcall-nom FILE] [--partial-ok]
Complete = every (task, arm, draw) of the registered panel is present and valid. Pert draw 0 is a new rollout (g360 is not used).
Majority failure = failed in >= 2 of 3 draws. Python stdlib + numpy-free.
"""
import argparse, glob, json, math, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROBOT_IDS = [270, 291, 297, 303, 312, 315, 367, 372, 397, 407, 411, 412, 415, 417, 423,
             431, 432, 461, 463, 464, 479, 481, 495, 525, 531, 539, 551, 556, 557, 562]
PERT_DRAWS, NOM_DRAWS = (0, 1, 2), (0, 1, 2)


def rd(p):
    try:
        d = json.load(open(p)); r = d['rows']
        return (d, r[0]) if len(r) == 1 and 'ok' in r[0] and 'tr' in r[0] else (None, None)
    except Exception:
        return None, None


def ref(g, pfx, t):
    d, r = rd(f'{EXP}/results/ref/{g}/{pfx}_t{t}.json')
    return d, r


def stage(r):
    """first missed milestone: pre_lift (no lift) / post_lift (lifted, no success) / none (success)"""
    if r['ok']: return 'none'
    if 't_lift' not in r: return 'unavailable'
    return 'post_lift' if r.get('t_lift') is not None else 'pre_lift'


def base_task(d):
    return (d.get('desc') or '').split(' view ')[0]


def pearson(x, y):
    n = len(x)
    if n < 3: return None
    mx, my = sum(x) / n, sum(y) / n
    sx = math.sqrt(sum((a - mx) ** 2 for a in x)); sy = math.sqrt(sum((b - my) ** 2 for b in y))
    return None if sx == 0 or sy == 0 else sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy)


def boot_ci(vals, clusters, n=10000, seed=0):
    """task-clustered bootstrap of the mean: resample whole base tasks"""
    if not vals: return None
    cl = {}
    for v, c in zip(vals, clusters): cl.setdefault(c, []).append(v)
    ks = sorted(cl); rng = random.Random(seed); ms = []
    for _ in range(n):
        s = [v for k in (rng.choice(ks) for _ in ks) for v in cl[k]]
        ms.append(sum(s) / len(s))
    ms.sort()
    return [ms[int(0.025 * (n - 1))], ms[int(0.975 * (n - 1))]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rollouts', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--tasks', default=''); ap.add_argument('--bcall-nom', default='')
    ap.add_argument('--partial-ok', action='store_true')
    A = ap.parse_args()
    tasks = [int(t) for t in A.tasks.split(',') if t] or ROBOT_IDS
    os.makedirs(A.out, exist_ok=True)
    R, missing, outs, outs_pair = {}, [], [], []
    for t in tasks:
        for arm, draws in (('pert', PERT_DRAWS), ('nom', NOM_DRAWS)):
            for n in draws:
                d, r = rd(f'{A.rollouts}/{arm}_t{t}_n{n}.json')
                if r is None: missing.append((arm, t, n))
                else:
                    if d['args'].get('noise_seed') != n or int(d['args'].get('armnom', 0)) != (1 if arm == 'nom' else 0) or d['args'].get('seed') != 5000:
                        missing.append((arm, t, n, 'args mismatch')); continue
                    R[(t, arm, n)] = (d, r)
    complete = not missing
    # cells with all draws of both arms
    cells = [t for t in tasks if all((t, 'pert', n) in R for n in PERT_DRAWS) and all((t, 'nom', n) in R for n in NOM_DRAWS)]
    # (e) pair check per (pert draw, nom draw): same instruction + view/lighting + initstate text (desc), same task / suite / seed args,
    # same target, target start position and z0, pose intervention present (arm columns tr[0][4:7] differ), and the full non-robot scene state
    # at reset equal. The full state exists only in rows carrying 'scene0' (rt_eval --rtraj); a pair without it on both sides is
    # scene_state='unrecorded' = equality cannot be established -> the cell is NOT verified (excluded, panel incomplete).
    pairs = {}
    for t in cells:
        ok, det = True, []
        for np_ in PERT_DRAWS:
            for nn in NOM_DRAWS:
                dp, p = R[(t, 'pert', np_)]; dq, q = R[(t, 'nom', nn)]
                instr = (dp.get('desc') or '') == (dq.get('desc') or '') and bool(dp.get('desc'))
                ap, aq = dp.get('args', {}), dq.get('args', {})
                argsame = all(ap.get(k) == aq.get(k) for k in ('task', 'suite', 'seed', 'init0'))
                tgt = p['tr'][0][1:4] == q['tr'][0][1:4] and p['z0'] == q['z0'] and p['target'] == q['target']
                diff = max(abs(x - y) for x, y in zip(p['tr'][0][4:7], q['tr'][0][4:7])) > 1e-3
                sp, sq = p.get('scene0'), q.get('scene0')
                # every digest (non-robot bodies, non-robot qpos, effective lighting + camera config read from the sim model at reset) must be present
                # (a non-empty string) on BOTH sides; equal absent values never count as equal
                DIG = ('nonrobot_bodies_sha', 'nonrobot_qpos_sha', 'light_sha')
                have = lambda d: bool(d) and all(isinstance(d.get(k), str) and d.get(k) for k in DIG)
                if have(sp) and have(sq): scene = 'equal' if all(sp[k] == sq[k] for k in DIG) else 'differs'
                else: scene = 'unrecorded'
                good = instr and argsame and tgt and diff and scene == 'equal'
                ok = ok and good
                det.append(dict(pert=np_, nom=nn, instruction_view_initstate_same=bool(instr), task_args_same=bool(argsame), target_start_same=bool(tgt),
                                full_nonrobot_scene_state=scene, pose_differs=bool(diff), verified=bool(good)))
        pairs[t] = ok
        outs_pair.append(dict(cell=t, verified=ok, scene_state=sorted(set(x['full_nonrobot_scene_state'] for x in det)), detail=det))
    unver = [t for t in cells if not pairs[t]]
    cells = [t for t in cells if pairs[t]]
    if unver: complete = False
    g339 = {t: ref('g339', 'pibcallSp_Robot_sc5000', t)[1] for t in tasks}
    g338 = {t: ref('g338', 'simbcallSp_Robot_sc5000', t)[1] for t in tasks}
    # every included cell needs a valid g339 (primary) and g338 (cross-check) outcome; a missing record is explicit, never a success
    board_missing = {'g339': [t for t in cells if g339[t] is None], 'g338': [t for t in cells if g338[t] is None]}
    if board_missing['g339'] or board_missing['g338']: complete = False
    bf339 = [t for t in cells if g339[t] is not None and not g339[t]['ok']]
    bf338 = [t for t in cells if g338[t] is not None and not g338[t]['ok']]
    pu, per = [], {}
    for t in cells:
        d0 = R[(t, 'pert', 0)][0]
        info = {}
        for arm, draws in (('pert', PERT_DRAWS), ('nom', NOM_DRAWS)):
            oks = [bool(R[(t, arm, n)][1]['ok']) for n in draws]
            info[arm] = dict(ok=oks, succ_rate=sum(oks) / len(oks), maj_fail=int(sum(oks) * 2 < len(oks)),
                             stages=[stage(R[(t, arm, n)][1]) for n in draws])
            for n in draws:
                r = R[(t, arm, n)][1]
                outs.append(dict(cell=t, arm=arm, draw=n, ok=bool(r['ok']), t_steps=r.get('t'), t_lift=r.get('t_lift'),
                                 t_ok=r.get('t_ok'), stage=stage(r), n_actions=r.get('acts'), dmin=r.get('dmin'),
                                 target=r.get('target'), source='new'))
        per[t] = info
        by = dict(task=base_task(d0), cell=str(t), board_g339='missing' if g339[t] is None else ('fail' if not g339[t]['ok'] else 'success'))
        pu.append(dict(metric='teacher_nominal_failure_rate', group='teacher_nominal', unit=str(t), value=info['nom']['maj_fail'], by=by))
        if t in bf339:
            pu.append(dict(metric='teacher_failure_rate_on_board_failures', group='teacher_perturbed', unit=str(t), value=info['pert']['maj_fail'], by=by))
    # metrics
    M = dict(n_cells=len(cells), unverified_pairs=unver, board_missing=board_missing, complete=complete, missing=[list(m) for m in missing])
    tn = [per[t]['nom']['maj_fail'] for t in cells]
    M['teacher_nominal_failure_rate'] = dict(value=sum(tn) / len(tn) if tn else None, n=len(tn),
                                             ci95_task_clustered=boot_ci(tn, [base_task(R[(t, 'pert', 0)][0]) for t in cells]))
    for name, bf in (('teacher_failure_rate_on_board_failures', bf339), ('tfr_g338_crosscheck', bf338)):
        v = [per[t]['pert']['maj_fail'] for t in bf]
        M[name] = dict(value=sum(v) / len(v) if v else None, n=len(v), cells=bf,
                       ci95_task_clustered=boot_ci(v, [base_task(R[(t, 'pert', 0)][0]) for t in bf]))
    # discordant counts on g339: board failures where teacher succeeds (maj), board successes where teacher fails (maj, perturbed)
    M['discordant_g339'] = dict(
        teacher_succeeds_bcall_fails=[t for t in bf339 if not per[t]['pert']['maj_fail']],
        teacher_fails_bcall_succeeds=[t for t in cells if g339[t] is not None and t not in bf339 and per[t]['pert']['maj_fail']])
    M['pert_success_rate_by_bcall_status'] = {
        s: (lambda ts: sum(per[t]['pert']['succ_rate'] for t in ts) / len(ts) if ts else None)([t for t in cells if g339[t] is not None and (t in bf339) == (s == 'bcall_fail')])
        for s in ('bcall_fail', 'bcall_success')}
    M['stage_counts'] = {arm: {s: sum(x['stages'].count(s) for x in (per[t][arm] for t in cells)) for s in ('none', 'pre_lift', 'post_lift')} for arm in ('pert', 'nom')}
    NOMSTAGE = 'unavailable: T01 supplies the BCall nominal success rate only, no milestone data'
    def bstage(g, t): return 'missing_record' if g[t] is None else stage(g[t])
    for t in cells:
        per[t]['teacher_pose_penalty'] = per[t]['nom']['succ_rate'] - per[t]['pert']['succ_rate']   # nominal minus perturbed (prereg)
    M['per_cell'] = {str(t): dict(pert=per[t]['pert'], nom=per[t]['nom'], teacher_pose_penalty=per[t]['teacher_pose_penalty'],
                                  bcall_g339_ok=None if g339[t] is None else bool(g339[t]['ok']), bcall_g338_ok=None if g338[t] is None else bool(g338[t]['ok']),
                                  bcall_g339_stage=bstage(g339, t), bcall_g338_stage=bstage(g338, t), bcall_nominal_stage=NOMSTAGE) for t in cells}
    M['bcall_stage_counts'] = {g: {s_: sum(1 for t in cells if bstage(G, t) == s_) for s_ in ('none', 'pre_lift', 'post_lift', 'unavailable', 'missing_record')}
                               for g, G in (('g339', g339), ('g338', g338))}
    # correlation: needs BCall nominal-start success per cell (T01 / E-0024 panel). Reported only with COMPLETE paired coverage of the registered
    # cells (all tasks verified, valid g338, a nominal value each); otherwise the missing cells are recorded and the metric is deferred.
    corr = dict(status='deferred: BCall nominal-start panel (E-0024 / T01) not available', r=None)
    if A.bcall_nom and not os.path.exists(A.bcall_nom):
        corr = dict(status='deferred: BCall nominal file not found: ' + A.bcall_nom, r=None)
    elif A.bcall_nom:
        bn = json.load(open(A.bcall_nom))  # {cell: nominal success rate}; BCall perturbed = g338 outcome
        miss = sorted(set([t for t in tasks if t not in cells] + [t for t in tasks if str(t) not in bn] + [t for t in cells if g338[t] is None]))
        if miss:
            corr = dict(status='deferred: incomplete paired coverage', r=None, missing_cells=miss, n_paired=len(tasks) - len(miss))
        else:
            xs = [per[t]['teacher_pose_penalty'] for t in tasks]                    # teacher: nominal - perturbed success rate
            ys = [float(bn[str(t)]) - float(g338[t]['ok']) for t in tasks]          # BCall: T01 nominal - g338 perturbed
            corr = dict(status='computed', n=len(xs), r=pearson(xs, ys), teacher_penalty={str(t): x for t, x in zip(tasks, xs)}, bcall_penalty={str(t): y for t, y in zip(tasks, ys)})
    M['teacher_vs_student_pose_penalty_correlation'] = corr
    with open(f'{A.out}/per_unit.jsonl', 'w') as f:
        for x in pu: f.write(json.dumps(x) + '\n')
    with open(f'{A.out}/outputs.jsonl', 'w') as f:
        for x in outs: f.write(json.dumps(x) + '\n')
    with open(f'{A.out}/pair_check.jsonl', 'w') as f:
        for x in outs_pair: f.write(json.dumps(x) + '\n')
    json.dump(M, open(f'{A.out}/metrics.json', 'w'), indent=1)
    print(json.dumps({k: v for k, v in M.items() if k not in ('per_cell',)}, indent=1))
    if complete and len(cells) == len(tasks) and not unver:
        done = os.path.join(A.out, 'finalize.done') if A.out.rstrip('/').endswith('smoke') else os.path.join(os.path.dirname(A.out.rstrip('/')), 'results', 'finalize.done')
        done = os.path.join(A.out, 'finalize.done')
        open(done, 'w').write(json.dumps(dict(run_ids=sorted(set(r['run_id'] for r in map(json.loads, open(f'{EXP}/jobs.jsonl')) if r.get('event') == 'launch' and 'full' in r['run_id'])), cells=len(cells))) + '\n')
        return 0
    print('INCOMPLETE: missing', missing[:10], file=sys.stderr)
    return 0 if A.partial_ok else 1


if __name__ == '__main__':
    sys.exit(main())
