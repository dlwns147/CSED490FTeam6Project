"""p6 part b: base rates and the centred / near-zero-displacement test, from results/probes/p6_out/attempts.jsonl (written by run_p6.py)."""
import json, collections
import numpy as np
OUT = 'results/probes/p6_out'
A = [json.loads(l) for l in open(f'{OUT}/attempts.jsonl')]
S = json.load(open(f'{OUT}/summary.json')); c0 = S['thr']['c0']; Ethr = S['thr']['E_thr']
rng = np.random.default_rng(20261218); NB = 20000
ARMS = ['OURS', 'PI0', 'TV', 'TV0', 'TV7']
def place(rows): return [a for a in rows if a.get('stay_end') not in (None, 'none') and a.get('j_free') is not None]
def tb_share(per_task, nb=NB):
    """per_task: {task: (k, n)} -> share and task-bootstrap 95% CI (tasks resampled)."""
    ts = sorted(per_task); k = np.array([per_task[t][0] for t in ts], float); n = np.array([per_task[t][1] for t in ts], float)
    sh = k.sum() / n.sum(); out = []
    for _ in range(nb):
        i = rng.integers(0, len(ts), len(ts))
        if n[i].sum() > 0: out.append(k[i].sum() / n[i].sum())
    return float(sh), np.percentile(out, [2.5, 97.5]).tolist()
R = {}
# coverage of the source link
R['coverage'] = {arm: dict(placements=len(place([a for a in A if a['arm'] == arm and a['kind'] == 'mov'])),
                           src_found=sum('sf_s' in a for a in place([a for a in A if a['arm'] == arm and a['kind'] == 'mov'])),
                           sf_i_unknown=sum(('sf_s' in a and a['sf_i'] is None) for a in place([a for a in A if a['arm'] == arm and a['kind'] == 'mov']))) for arm in ARMS}
# episodes
EP = collections.defaultdict(list)
for a in A: EP[(a['arm'], a['kind'], a['task'], a['init'], a['ep'])].append(a)
# base rates: hand-ended intervals in successes vs failures (moving, no task 5)
base = {}
for arm in ARMS:
    for ok in (True, False):
        eps = [(k, v) for k, v in EP.items() if k[0] == arm and k[1] == 'mov' and k[2] != 5 and v and v[0]['ok'] == ok]
        # an episode with no release has no rows: count it with zero attempts via summary (not needed for rates)
        nh = [sum(a.get('stay_end') == 'hand' for a in v) for k, v in eps]; npl = [len(place(v)) for k, v in eps]
        first_hand = [min(a['stay_s'] for a in v if a.get('stay_end') == 'hand') for k, v in eps if any(a.get('stay_end') == 'hand' for a in v)]
        base[f'{arm}_{"ok" if ok else "fail"}'] = dict(n_eps=len(eps), eps_with_hand_end=int(sum(x > 0 for x in nh)), hand_intervals_mean=float(np.mean(nh)) if nh else None, placements_mean=float(np.mean(npl)) if npl else None,
                                                    hand_share_of_placements=float(sum(nh) / max(1, sum(npl))), hand_end_after_s_median=float(np.median(first_hand)) if first_hand else None)
R['base_rates'] = base
# failures outside task 5: what ended the interval that came closest to passing (longest), with the arm's action, and bounds
F = {}
for arm in ARMS:
    eps = [(k, v) for k, v in EP.items() if k[0] == arm and k[1] == 'mov' and k[2] != 5 and v and not v[0]['ok']]
    n_all_fail = S['T2'][arm]['fails'] - S['T2'][arm]['by_task_fail'].get('5', 0)
    rows = []
    for k, v in eps:
        pa = place(v)
        if not pa: rows.append(dict(task=k[2], longest='no_stay', longest_s=0, hand_mode=None)); continue
        b = max(pa, key=lambda a: a['stay_s']); h = [a for a in pa if a['stay_end'] == 'hand']
        light = any(a.get('bridge_pass') and a['push_dx'] < 0.005 and a['vrel_c5'] < 0.02 for a in h)
        rows.append(dict(task=k[2], longest=b['stay_end'], longest_s=b['stay_s'], hand_mode=b.get('hand_mode'), any_bridge=any(a.get('bridge_pass') for a in h), any_light=light,
                         longest_bridge=bool(b.get('bridge_pass')), n_hand=len(h), centred=abs(b['e_ax'] - c0) <= 0.02, smallD=('D' in b and abs(b['D']) <= 0.01), longest_ge_2_5=b['stay_s'] >= 2.5))
    F[arm] = dict(n_fail_no5=n_all_fail, n_with_rows=len(rows))
    F[arm]['longest_end'] = dict(collections.Counter(r['longest'] for r in rows))
    F[arm]['longest_hand_mode'] = dict(collections.Counter(r['hand_mode'] for r in rows if r['longest'] == 'hand'))
    F[arm]['longest_hand_ge2.5s'] = sum(r['longest'] == 'hand' and r['longest_s'] >= 2.5 for r in rows)
    F[arm]['any_bridge_pass(upper)'] = sum(bool(r.get('any_bridge')) for r in rows); F[arm]['any_light_bridge(lower-ish)'] = sum(bool(r.get('any_light')) for r in rows)
    F[arm]['longest_hand_and_bridge'] = sum(r['longest'] == 'hand' and r.get('longest_bridge', False) for r in rows)
    F[arm]['longest_hand_centred'] = sum(r['longest'] == 'hand' and r.get('centred', False) for r in rows); F[arm]['longest_hand_smallD'] = sum(r['longest'] == 'hand' and r.get('smallD', False) for r in rows)
    F[arm]['longest_hand_centred_and_smallD'] = sum(r['longest'] == 'hand' and r.get('centred', False) and r.get('smallD', False) for r in rows)
    pt = collections.defaultdict(lambda: [0, 0])
    tasks_all = [t for t in range(10) if t != 5]
    for t in tasks_all: pt[t]
    for r in rows: pt[r['task']][1] += 1; pt[r['task']][0] += int(r['longest'] == 'hand')
    F[arm]['share_longest_hand_taskboot'] = tb_share({t: tuple(v) for t, v in pt.items() if v[1] > 0})
R['failures_no5'] = F
# centred / near-zero displacement placements: what ended the stay (moving, all placements)
C = {}
for arm in ARMS:
    P = place([a for a in A if a['arm'] == arm and a['kind'] == 'mov'])
    def tab(sel):
        c = collections.Counter(a['stay_end'] for a in sel); n = len(sel)
        return dict(n=n, **{k: c.get(k, 0) for k in ('ok', 'hand', 'table', 'air')})
    cen = [a for a in P if abs(a['e_ax'] - c0) <= 0.02 and 'D' in a]
    C[arm] = dict(all=tab(P), centred=tab(cen), centred_smallD=tab([a for a in cen if abs(a['D']) <= 0.01]), centred_bigD=tab([a for a in cen if abs(a['D']) > 0.02]),
                  off=tab([a for a in P if abs(a['e_ax'] - c0) > Ethr]), mid=tab([a for a in P if 0.02 < abs(a['e_ax'] - c0) <= Ethr]))
    # 'ok' share inside failed episodes too (centred, small D)
    C[arm]['centred_smallD_in_failed_eps'] = tab([a for a in cen if abs(a['D']) <= 0.01 and not a['ok']])
    C[arm]['speed0_all'] = tab(place([a for a in A if a['arm'] == arm and a['kind'] == 's0']))
R['placements_by_state'] = C
# direction: signed offset by travel direction at cruise (moving), OURS and others
Dd = {}
for arm in ARMS:
    P = [a for a in place([a for a in A if a['arm'] == arm and a['kind'] == 'mov']) if a['phase_free'] == 'cruise']
    Dd[arm] = {str(s): dict(n=sum(a['dir'] == s for a in P), mean_e=float(np.mean([a['e_ax'] for a in P if a['dir'] == s])), med_e=float(np.median([a['e_ax'] for a in P if a['dir'] == s]))) for s in (1, -1)}
    Dd[arm]['lead_cm_per_dir (e+ minus e-)/2'] = (Dd[arm]['1']['mean_e'] - Dd[arm]['-1']['mean_e']) / 2 * 100
    Dd[arm]['sd_age_obs_steps'] = float(np.std([a['sf_age'] for a in P if 'sf_age' in a])); Dd[arm]['mean_age_obs_steps'] = float(np.mean([a['sf_age'] for a in P if 'sf_age' in a]))
R['by_direction'] = Dd
# D vs age: mean |D| per arm and the share of placements whose |D| exceeds 2 cm
R['D_stats'] = {arm: dict(n=len([a for a in place([a for a in A if a['arm'] == arm and a['kind'] == 'mov']) if 'D' in a]),
                          absD_mean=float(np.mean([abs(a['D']) for a in place([a for a in A if a['arm'] == arm and a['kind'] == 'mov']) if 'D' in a])),
                          share_absD_gt_2cm=float(np.mean([abs(a['D']) > 0.02 for a in place([a for a in A if a['arm'] == arm and a['kind'] == 'mov']) if 'D' in a]))) for arm in ARMS}
json.dump(R, open(f'{OUT}/summary_b.json', 'w'), indent=1)
print(json.dumps(R, indent=0)[:200], 'written')
