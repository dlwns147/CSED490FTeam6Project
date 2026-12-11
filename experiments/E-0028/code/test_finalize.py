#!/usr/bin/env python3
"""E-0028 known-answer contrast + decision cases for finalize.py (synthetic cells; headings built to a known angle)."""
import json, math, os, shutil, subprocess, sys, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); FIN = f'{HERE}/finalize.py'


def chunk(theta, n=16, mag=0.5): return [[mag * math.cos(theta), mag * math.sin(theta), 0.0, 0, 0, 0, -1.0]] * n


def cell(t, teacher_off, student_off, shift=0.0):
    tgt = [1.0, 0.0, 0.9]; hp = [0.0, 0.1, 1.0]; hn = [0.0, 0.0, 1.0]
    th_p = math.atan2(-0.1, 1.0); th_n = 0.0     # target direction from each hand
    rows = []
    for pose, h, th in (('perturbed', hp, th_p), ('nominal', hn, th_n)):
        for ns in (0, 1, 2):
            off = (teacher_off, student_off) if pose == 'perturbed' else (0.0, 0.0)
            rows.append(dict(pose=pose, ns=ns, hand=h, student=chunk(th + off[1]), teacher=chunk(th + off[0])))
    return dict(task=t, desc=f'pick up the bowl {t % 5} view x', target='b', tgt=tgt, d=[0.0, 0.1], un=[1.0, 0.0], iso=dict(max_obj_shift=shift), rows=rows)


def run(cells, tasks, extra=()):
    d = tempfile.mkdtemp(); os.makedirs(f'{d}/cells'); os.makedirs(f'{d}/out')
    for t, c in cells.items(): json.dump(c, open(f'{d}/cells/cell_t{t}.json', 'w'))
    r = subprocess.run([sys.executable, FIN, '--cells', f'{d}/cells', '--out', f'{d}/out', '--tasks', ','.join(map(str, tasks)), '--rec', f'{d}/none:gs09', *extra], capture_output=True, text=True)
    m = json.load(open(f'{d}/out/metrics.json')); done = os.path.exists(f'{d}/out/finalize.done'); shutil.rmtree(d); return r.returncode, done, m


ids = list(range(1001, 1021)); ok = True
def chk(name, exp, act, tol=1e-6):
    global ok
    p = (abs(exp - act) <= tol) if isinstance(exp, float) else exp == act; ok &= p
    print(f'{"PASS" if p else "FAIL"} {name}: expected {exp} actual {act}')

cells = {t: cell(t, 0.3, 0.3 if i < 12 else -0.2) for i, t in enumerate(ids)}
rc, done, m = run(cells, ids)
print('== known-answer contrast: teacher +0.3 rad on all 20 cells; student +0.3 on 12, -0.2 on 8; nominal exact 0')
chk('teacher_signed_heading_error_perturbed', 0.3, m['teacher_signed_heading_error_perturbed']['mean'], 1e-9)
chk('bcall_signed_heading_error_perturbed', 0.1, m['bcall_signed_heading_error_perturbed']['mean'], 1e-9)
chk('teacher_student_heading_sign_agreement_rate', 0.6, m['teacher_student_heading_sign_agreement_rate']['mean'], 1e-9)
chk('teacher nominal mean |err| (sanity b passes)', 0.0, m['teacher_mean_abs_nominal'], 1e-9); chk('void', False, m['void'])
chk('finalize exit/done', (0, True), (rc, done))
print('== decision cases')
c2 = dict(cells); c2.pop(ids[-1]); rc, done, m = run(c2, ids); chk('missing cell: exit 1, no finalize.done', (1, False), (rc, done)); chk('missing listed', [ids[-1]], m['missing'])
c3 = dict(cells); c3[ids[0]] = cell(ids[0], 0.3, 0.3, shift=0.01); rc, done, m = run(c3, ids)
chk('isolation failure: cell excluded, 19 verified, underpowered, no finalize.done', (1, False, 19, True), (rc, done, m['n_verified'], m['underpowered']))
rc, done, m = run(cells, ids, ['--partial-ok']); chk('--partial-ok: exit 1, no finalize.done', (1, False), (rc, done))
c4 = {t: cell(t, 0.3, 0.3) for t in ids}
for t in ids:
    for r in c4[t]['rows']:
        if r['pose'] == 'nominal': r['teacher'] = chunk(0.4)
rc, done, m = run(c4, ids); chk('teacher nominal off-target (0.4 rad): void flag, still complete', (True, True), (m['void'], done))
print('ALL PASS' if ok else 'SOME FAIL'); sys.exit(0 if ok else 1)
