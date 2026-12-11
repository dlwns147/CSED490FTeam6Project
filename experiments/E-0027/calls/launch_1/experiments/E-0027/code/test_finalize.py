#!/usr/bin/env python3
"""E-0027 known-answer tests of finalize.py on synthetic rollouts (own tmp tree; no GPU).
(a) 5 planted teacher-success / BCall-fail cells are recovered exactly; (b) permuting teacher outcomes among cells shifts the
overlap count by the expected integer; (c) missing arm / partial panel -> no finalize.done, exit 1; (e) broken pair -> excluded."""
import json, os, subprocess, sys, tempfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import finalize as F
cells = F.ROBOT_IDS
bc_fail = set(F.ROBOT_IDS[:10])                     # synthetic BCall failures (g339 reference is read from real ref: patched below)
tmp = tempfile.mkdtemp(); out = {}


def row(ok, t, nom, scene=0.0):
    tr0 = [0, 0.1, 0.2, 0.9, (0.0 if nom else -0.2), 0.0, 1.2] + [0] * 8
    tr0[1] += scene
    return dict(ok=ok, tr=[tr0], t=100, t_lift=50 if ok else (None), acts=100, z0=0.9, target='x', t_ok=100 if ok else None, dmin=0.1, poi={})


def write(path, r, ns, nom):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(dict(args=dict(noise_seed=ns, armnom=1 if nom else 0, seed=5000), desc='task A view', rows=[r]), open(path, 'w'))


def build(root, pert_ok, nom_ok, drop=None, breakpair=None):
    """pert_ok / nom_ok: {cell: bool}; draws all equal. Writes new-run rollouts under root/rollouts and g360 draw 0 under EXP-like ref."""
    for t in cells:
        for n in (1, 2):
            if (t, 'pert', n) != drop: write(f'{root}/rollouts/pert_t{t}_n{n}.json', row(pert_ok[t], t, False), n, False)
        for n in (0, 1, 2):
            if (t, 'nom', n) != drop: write(f'{root}/rollouts/nom_t{t}_n{n}.json', row(nom_ok[t], t, True, 0.5 if breakpair == t else 0.0), n, True)


def run(root, outdir, refroot):
    F.EXP = refroot
    for t in cells: write(f'{refroot}/results/ref/g360/pi05Sp_Robot_sc5000_t{t}.json', row(P0[t], t, False), 0, False)
    sys.argv = ['f', '--rollouts', f'{root}/rollouts', '--out', outdir, '--partial-ok']
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()): F.main()
    return json.load(open(f'{outdir}/metrics.json'))


# BCall reference: use synthetic g339 files in the tmp tree
def bcall_ref(refroot, fails):
    for t in cells: write(f'{refroot}/results/ref/g339/pibcallSp_Robot_sc5000_t{t}.json', row(t not in fails, t, False), 0, False)
    for t in cells: write(f'{refroot}/results/ref/g338/simbcallSp_Robot_sc5000_t{t}.json', row(t not in fails, t, False), 0, False)


res = []
ref = f'{tmp}/ref'; os.makedirs(f'{ref}/code', exist_ok=True); open(f'{ref}/jobs.jsonl', 'w').close()
bcall_ref(ref, bc_fail)
# (a) teacher succeeds on exactly 5 of the 10 BCall failures (perturbed), fails the other 5; nominal succeeds everywhere
P0 = {t: not (t in bc_fail and t in F.ROBOT_IDS[:5]) for t in cells}   # draw 0 fails on first 5 BCall-fail cells
pert = dict(P0); nom = {t: True for t in cells}
build(f'{tmp}/a', pert, nom); M = run(f'{tmp}/a', f'{tmp}/a/out', ref)
a_rec = sorted(M['discordant_g339']['teacher_succeeds_bcall_fails'])
res.append(('a planted discordant cells', 5, len(a_rec), len(a_rec) == 5 and a_rec == sorted(F.ROBOT_IDS[5:10])))
res.append(('a teacher_failure_rate_on_board_failures', 0.5, M['teacher_failure_rate_on_board_failures']['value'], abs(M['teacher_failure_rate_on_board_failures']['value'] - 0.5) < 1e-9))
res.append(('a teacher_nominal_failure_rate', 0.0, M['teacher_nominal_failure_rate']['value'], M['teacher_nominal_failure_rate']['value'] == 0.0))
# (b) permutation: swap teacher perturbed outcomes of one failing BCall cell with one succeeding BCall cell -> rate changes by 1/10 per swap
P0b = dict(P0); fa, su = F.ROBOT_IDS[0], F.ROBOT_IDS[20]; P0b[fa], P0b[su] = P0[su], P0[fa]
pertb = dict(P0b); P0 = P0b
build(f'{tmp}/b', pertb, nom); M2 = run(f'{tmp}/b', f'{tmp}/b/out', ref)
res.append(('b permuted outcome: rate shifts by -1/10 (a failing BCall cell now succeeds)', 0.4, M2['teacher_failure_rate_on_board_failures']['value'], abs(M2['teacher_failure_rate_on_board_failures']['value'] - 0.4) < 1e-9))
# (c) a missing rollout: no finalize.done, nonzero exit
P0 = {t: True for t in cells}
build(f'{tmp}/c', {t: True for t in cells}, nom, drop=(412, 'nom', 1))
F.EXP = ref
sys.argv = ['f', '--rollouts', f'{tmp}/c/rollouts', '--out', f'{tmp}/c/out']
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()): rc = F.main()
res.append(('c missing nom draw: exit code 1, no finalize.done', '1, absent', f'{rc}, {"present" if os.path.exists(f"{tmp}/c/out/finalize.done") else "absent"}', rc == 1 and not os.path.exists(f'{tmp}/c/out/finalize.done')))
# complete panel: finalize.done present
build(f'{tmp}/d', {t: True for t in cells}, nom)
with contextlib.redirect_stdout(io.StringIO()): rc = F.main.__call__() if False else None
sys.argv = ['f', '--rollouts', f'{tmp}/d/rollouts', '--out', f'{tmp}/d/out']
with contextlib.redirect_stdout(io.StringIO()): rc = F.main()
res.append(('d complete panel: exit 0, finalize.done present', '0, present', f'{rc}, {"present" if os.path.exists(f"{tmp}/d/out/finalize.done") else "absent"}', rc == 0 and os.path.exists(f'{tmp}/d/out/finalize.done')))
# (e) broken pair on cell 412: scene differs -> cell unverified, excluded, no finalize.done
build(f'{tmp}/e', {t: True for t in cells}, nom, breakpair=412)
sys.argv = ['f', '--rollouts', f'{tmp}/e/rollouts', '--out', f'{tmp}/e/out']
with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()): rc = F.main()
Me = json.load(open(f'{tmp}/e/out/metrics.json'))
res.append(('e broken pair excluded', '[412], 29 cells, no done', f'{Me["unverified_pairs"]}, {Me["n_cells"]} cells', Me['unverified_pairs'] == [412] and Me['n_cells'] == 29 and not os.path.exists(f'{tmp}/e/out/finalize.done')))
ok = all(r[3] for r in res)
for r in res: print('PASS' if r[3] else 'FAIL', r[0], '| expected', r[1], '| actual', r[2])
print('ALL PASS' if ok else 'FAILED')
shutil.rmtree(tmp)
sys.exit(0 if ok else 1)
