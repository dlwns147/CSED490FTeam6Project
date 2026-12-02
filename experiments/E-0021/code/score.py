# E-0021 scorer. Which policies lift and place the NAMED object on crossed Object scenes?
#
# Compares frozen pi0.5 teacher and BC-adapted TurboVLA against frozen BCall (reused from E-0010/g363)
# on matched crossed LIBERO-Object cells, on two endpoints:
#   - named first lift  : the first object lifted >=2 cm with a 3-step grasp is the object the instruction named
#   - named placement    : that named object ends in the basket at episode end
# plus a standard-competence control on the original-layout, original-instruction cell (s0A).
#
# Cell naming (one rt_eval_exp.py --xinst SWAP,INSTR run each): s<SWAP><INSTR>, SWAP in {0,1}, INSTR in {A,B}.
#   named object  = A (the suite's trained target) if INSTR==A, else B (the first-by-name other free object).
#   slot occupant = A in layout 0 (no swap), B in layout 1 (target<->B positions swapped).
#   => s0A: named==slot occupant (A)  -> ORIGINAL-LAYOUT ORIGINAL-INSTRUCTION STANDARD CONTROL
#      s0B: named B != slot A         -> CROSSED
#      s1A: named A != slot B         -> CROSSED
#      s1B: named==slot occupant (B)  -> not run (not a crossed cell, not the standard control)
# named/hit/inbasket replicate rt_gate/analysis/p_mix.py lines 9-12 exactly.
import json, glob, sys, os, collections, numpy as np

CROSSED = ('s0B', 's1A')     # the two crossed layouts, equally weighted
CONTROL = 's0A'              # original-layout original-instruction standard control
ALL_CELLS = ('s0A', 's0B', 's1A')
BOOT_SEED = 20261201
N_BOOT = 20000
GROUP = {'pi05': 'pi05', 'turbo': 'turbovla'}   # arm name on disk -> prediction group name


def load_arm(d, arm):
    """Return {(task, cell, ep): row} for every <arm>_s*_t*.json under directory d."""
    R = {}
    for f in sorted(glob.glob(f'{d}/{arm}_s*_t*.json')):
        try:
            dd = json.load(open(f))
        except Exception as e:
            print(f'WARN could not read {f}: {e}', file=sys.stderr); continue
        t = dd['args']['task']; cell = os.path.basename(f).split('_')[1]
        for r in dd['rows']:
            if 'xinst' not in r:
                print(f'WARN {f} ep{r.get("ep")} has no xinst field', file=sys.stderr); continue
            R[(t, cell, r['ep'])] = r
    return R


named = lambda r: r['xinst']['A'] if r['xinst']['instr'] == 'A' else r['xinst']['B']
def hit(r):  # named first lift
    return float(r['xinst']['first_lift'] == named(r))
def inbasket(r, o):  # object o's final xy within 7 cm of the basket and above its base
    f = r['xinst']['fin']; b = f['basket_1']; p = f[o]
    return float(np.hypot(p[0] - b[0], p[1] - b[1]) < 0.07 and p[2] > b[2])
def named_placed(r):
    return inbasket(r, named(r))
def slot_occupant(cell, r):
    return r['xinst']['A'] if cell[1] == '0' else r['xinst']['B']
def first_lift_class(cell, r):
    fl = r['xinst']['first_lift']
    if fl is None: return 'none'
    if fl == named(r): return 'named'
    if fl == slot_occupant(cell, r): return 'slot'
    return 'other'


def per_task(R, fn, cells, tasks, eps):
    """{task: [fn(row) for cell in cells for ep in eps present]}"""
    out = {}
    for t in tasks:
        vals = []
        for c in cells:
            for e in eps:
                if (t, c, e) in R: vals.append(fn(c, R[(t, c, e)]))
        out[t] = vals
    return out


def boot_diff(A_pt, B_pt, tasks, draws):
    """Point estimate and 95% CI of mean(A)-mean(B), paired whole-task bootstrap.
    A_pt / B_pt are {task: [values]}. Pools episodes across the resampled tasks (matches p_mix.py stat())."""
    def m(pt, idx): return np.mean(sum((pt[tasks[i]] for i in idx), []))
    full = list(range(len(tasks)))
    pt = float(m(A_pt, full) - (m(B_pt, full) if B_pt is not None else 0.0))
    bs = [m(A_pt, dr) - (m(B_pt, dr) if B_pt is not None else 0.0) for dr in draws]
    lo, hi = np.percentile(bs, [2.5, 97.5])
    return round(pt, 4), [round(float(lo), 4), round(float(hi), 4)]


def main():
    roll_dir = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'results', 'rollouts')
    bcall_dir = sys.argv[2] if len(sys.argv) > 2 else '/SSD/dl_imp_vla/rt/g363'
    out_dir = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(__file__), '..', 'results')

    arms = {'bcall': load_arm(bcall_dir, 'bcall'),
            'pi05': load_arm(roll_dir, 'pi05'),
            'turbo': load_arm(roll_dir, 'turbo')}
    for a, R in arms.items():
        print(f'loaded {a}: {len(R)} rows over cells {collections.Counter(k[1] for k in R)}')

    # common task / episode indices (intersection used for pairing); bootstrap draws fixed by seed
    tasks = sorted({k[0] for R in arms.values() for k in R})
    eps = sorted({k[2] for R in arms.values() for k in R})
    rng = np.random.default_rng(BOOT_SEED)
    draws = [rng.choice(len(tasks), len(tasks)) for _ in range(N_BOOT)]
    print('tasks', tasks, 'eps', eps)

    bc = arms['bcall']
    detail = {'tasks': tasks, 'eps': eps, 'crossed_cells': list(CROSSED), 'control_cell': CONTROL,
              'n_boot': N_BOOT, 'boot_seed': BOOT_SEED, 'arms': {}}
    metrics = {'crossed_named_first_lift_difference_vs_bcall': {},
               'crossed_named_placement_difference_vs_bcall': {}}

    # bcall reference crossed rates (for the report)
    bc_fl = per_task(bc, lambda c, r: hit(r), CROSSED, tasks, eps)
    bc_pl = per_task(bc, lambda c, r: named_placed(r), CROSSED, tasks, eps)
    bc_ctrl_ok = per_task(bc, lambda c, r: float(r['ok']), (CONTROL,), tasks, eps)
    detail['bcall_reference'] = {
        'crossed_named_first_lift': round(float(np.mean(sum(bc_fl.values(), []))), 4),
        'crossed_named_placement': round(float(np.mean(sum(bc_pl.values(), []))), 4),
        'control_s0A_standard_success': round(float(np.mean(sum(bc_ctrl_ok.values(), []))), 4),
    }

    for arm in ('pi05', 'turbo'):
        R = arms[arm]
        if not R:
            print(f'NOTE: no rows for {arm}; skipping'); continue
        g = GROUP[arm]
        a_fl = per_task(R, lambda c, r: hit(r), CROSSED, tasks, eps)
        a_pl = per_task(R, lambda c, r: named_placed(r), CROSSED, tasks, eps)
        a_ctrl_ok = per_task(R, lambda c, r: float(r['ok']), (CONTROL,), tasks, eps)

        d_fl, ci_fl = boot_diff(a_fl, bc_fl, tasks, draws)
        d_pl, ci_pl = boot_diff(a_pl, bc_pl, tasks, draws)
        d_ctrl, ci_ctrl = boot_diff(a_ctrl_ok, bc_ctrl_ok, tasks, draws)

        metrics['crossed_named_first_lift_difference_vs_bcall'][g] = [d_fl]
        metrics['crossed_named_placement_difference_vs_bcall'][g] = [d_pl]

        # per-layout diffs
        perlayer = {}
        for c in CROSSED:
            fl_c = per_task(R, lambda cc, r: hit(r), (c,), tasks, eps)
            pl_c = per_task(R, lambda cc, r: named_placed(r), (c,), tasks, eps)
            bfl_c = per_task(bc, lambda cc, r: hit(r), (c,), tasks, eps)
            bpl_c = per_task(bc, lambda cc, r: named_placed(r), (c,), tasks, eps)
            perlayer[c] = {
                'named_first_lift_rate': round(float(np.mean(sum(fl_c.values(), []))), 4),
                'named_placement_rate': round(float(np.mean(sum(pl_c.values(), []))), 4),
                'named_first_lift_diff_vs_bcall': boot_diff(fl_c, bfl_c, tasks, draws),
                'named_placement_diff_vs_bcall': boot_diff(pl_c, bpl_c, tasks, draws),
            }

        # cross-tab first-lift class x named placement; no-lift vs post-lift failures (crossed cells)
        ct = collections.Counter(); nolift_fail = 0; postlift_fail = 0; named_lift_then_place = 0; named_lift_no_place = 0
        for c in CROSSED:
            for t in tasks:
                for e in eps:
                    if (t, c, e) not in R: continue
                    r = R[(t, c, e)]; cls = first_lift_class(c, r); pl = named_placed(r)
                    ct[(cls, int(pl))] += 1
                    if pl == 0:
                        if cls == 'none': nolift_fail += 1
                        else: postlift_fail += 1
                    if cls == 'named':
                        if pl == 1: named_lift_then_place += 1
                        else: named_lift_no_place += 1

        detail['arms'][arm] = {
            'group': g,
            'n_rows': len(R),
            'crossed_named_first_lift_rate': round(float(np.mean(sum(a_fl.values(), []))), 4),
            'crossed_named_placement_rate': round(float(np.mean(sum(a_pl.values(), []))), 4),
            'crossed_named_first_lift_diff_vs_bcall': [d_fl, ci_fl],
            'crossed_named_placement_diff_vs_bcall': [d_pl, ci_pl],
            'control_s0A_standard_success': round(float(np.mean(sum(a_ctrl_ok.values(), []))), 4),
            'control_s0A_standard_success_diff_vs_bcall': [d_ctrl, ci_ctrl],
            'control_retention_ok': ci_ctrl[0] > -0.05,   # prereg: lower bound of standard-placement diff > -5 pp
            'per_layer': perlayer,
            'first_lift_x_named_placement': {f'{k[0]}|placed={k[1]}': v for k, v in sorted(ct.items())},
            'nolift_failures': nolift_fail, 'postlift_failures': postlift_fail,
            'named_lift_then_place': named_lift_then_place, 'named_lift_no_place': named_lift_no_place,
            'no_certified_first_lift': sum(R[k]['xinst']['first_lift'] is None for k in R),
        }
        print(f"\n== {arm} ({g}) ==")
        print(f"  crossed named first lift: {detail['arms'][arm]['crossed_named_first_lift_rate']} "
              f"(bcall {detail['bcall_reference']['crossed_named_first_lift']}), diff {d_fl} CI {ci_fl}")
        print(f"  crossed named placement : {detail['arms'][arm]['crossed_named_placement_rate']} "
              f"(bcall {detail['bcall_reference']['crossed_named_placement']}), diff {d_pl} CI {ci_pl}")
        print(f"  control s0A std success : {detail['arms'][arm]['control_s0A_standard_success']} "
              f"(bcall {detail['bcall_reference']['control_s0A_standard_success']}), diff {d_ctrl} CI {ci_ctrl} "
              f"retention_ok={detail['arms'][arm]['control_retention_ok']}")
        print(f"  first-lift x placement: {detail['arms'][arm]['first_lift_x_named_placement']}")
        print(f"  no-lift fails {nolift_fail}, post-lift fails {postlift_fail}")

    os.makedirs(out_dir, exist_ok=True)
    json.dump(metrics, open(os.path.join(out_dir, 'metrics.json'), 'w'), indent=2)
    json.dump(detail, open(os.path.join(out_dir, 'score_detail.json'), 'w'), indent=2)
    print('\nwrote', os.path.join(out_dir, 'metrics.json'), 'and score_detail.json')


if __name__ == '__main__':
    main()
