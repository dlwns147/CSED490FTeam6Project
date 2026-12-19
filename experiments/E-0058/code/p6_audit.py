# E-0058 p6 Part 3 (rule 8): audit of the recorded moving-plate runs of E-0043 (results/raw, panels) with the p6 scorer's extra break condition. DIAGNOSTIC, DECIDES NOTHING.
# What the log holds per step (r['st'], columns st_cols): c_bp, c_bg (hand), c_bt (table), only (= no contact of the bowl with another MOVABLE object). It does NOT hold bowl contacts with fixtures or the robot base.
# Re-score: the old accepted window (stay.acc['3'] = [start step, pass step]) is re-read row by row (row index = step - 1). If `only` = 0 in any row of the window, the p6 scorer would have broken the stay there;
# the episode ended at the old pass, so the new outcome of that episode is NOT KNOWN (counted as 'cannot be judged'); bounds: lower = those count as failures charged 60 s, upper = as the old success.
# Failures stay failures (the new scorer only adds break conditions; the trajectory had no accepted stay). Fixture contact inside a window cannot be checked at all (not logged).
import gzip, json, glob, os, sys, collections, numpy as np
R = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/results/raw'; CAP, DT = 1200, 0.05; out = sys.argv[1]
rows = []
for f in sorted(glob.glob(R + '/*.json.gz')):
    b = os.path.basename(f)[:-8]; arm, cond, t, i = b.split('_')[0], b.split('_')[1], int(b.split('_')[2][1:]), int(b.split('_')[3][1:])
    d = json.load(gzip.open(f))
    for r in d['rows']:
        acc = r['stay']['acc'].get('3'); ok = bool(r['ok']) and acc is not None and acc[0] <= CAP
        rec = dict(arm=arm, cond=cond, task=t, init=i + r['ep'], ok_old=int(ok), s_old=(acc[0] if ok else CAP) * DT, status='fail_unchanged' if not ok else None, has_log=bool(r.get('st')) and bool(r.get('st_cols')))
        if ok:
            if not rec['has_log']: rec['status'] = 'cannot_judge_no_log'
            else:
                L = np.array(r['st'], float); ix = {n: k for k, n in enumerate(r['st_cols'])}; a0, a1 = acc[0] - 1, acc[1] - 1
                W = L[a0:a1 + 1]; rec['win_rows'] = len(W); rec['old_hand_rows'] = int(W[:, ix['c_bg']].sum()); rec['old_table_rows'] = int(W[:, ix['c_bt']].sum()); rec['run_end'] = float(W[-1, ix['run']]); rec['other_rows'] = int((W[:, ix['only']] == 0).sum())
                rec['status'] = 'cannot_judge_other_object_in_window' if rec['other_rows'] else 'success_kept_fixture_unlogged'
        rows.append(rec)
json.dump(rows, open(out + '.rows.json', 'w'))
def agg(sel):
    n = len(sel); ok = sum(x['ok_old'] for x in sel); s = sum(x['s_old'] for x in sel); bad = [x for x in sel if x['status'].startswith('cannot_judge')]; okl = ok - len(bad); sl = s + sum(CAP * DT - x['s_old'] for x in bad)
    pm = lambda o, ss: round(60 * o / ss, 3) if ss else None
    return dict(n=n, old_ok=ok, old_s=round(s, 1), old_per_min=pm(ok, s), new_ok_low=okl, new_s_low=round(sl, 1), new_per_min_low=pm(okl, sl), new_ok_high=ok, new_per_min_high=pm(ok, s), cannot_judge=len(bad), other_object=sum(x['status'] == 'cannot_judge_other_object_in_window' for x in bad), no_log=sum(x['status'] == 'cannot_judge_no_log' for x in bad))
res = {}
for cond in ('mov', 's0'):
    for arm in sorted(set(x['arm'] for x in rows)):
        for lab, tk in (('all', None), ('tasks 2,6,8,9', {2, 6, 8, 9})) + tuple((f'task {t}', {t}) for t in sorted(set(x['task'] for x in rows))):
            sel = [x for x in rows if x['cond'] == cond and x['arm'] == arm and (tk is None or x['task'] in tk)]
            if sel: res[f'{cond} | {arm} | {lab}'] = agg(sel)
json.dump(res, open(out, 'w'), indent=1)
chk = [x for x in rows if x['ok_old'] and x['has_log']]; print('episodes', len(rows), 'old successes', sum(x['ok_old'] for x in rows), 'with log', len(chk), '| window rows with old hand/table contact (should be 0):', sum(x['old_hand_rows'] + x['old_table_rows'] for x in chk), '| window end run != rows:', sum(1 for x in chk if abs(x['run_end'] - x['win_rows']) > 1))
print('status', collections.Counter((x['cond'], x['status']) for x in rows))
for k, v in res.items():
    if k.split(' | ')[2] in ('all', 'tasks 2,6,8,9') or k.startswith('mov') and 'task' in k.split(' | ')[2]: print(k, v)
