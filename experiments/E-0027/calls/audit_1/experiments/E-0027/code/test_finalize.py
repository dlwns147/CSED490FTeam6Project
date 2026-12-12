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


def row(ok, t, nom, scene=0.0, sha='A', lift=True, no_scene0=False, lsha='L', no_lsha=False):
    tr0 = [0, 0.1, 0.2, 0.9, (0.0 if nom else -0.2), 0.0, 1.2] + [0] * 8
    tr0[1] += scene
    r = dict(ok=ok, tr=[tr0], t=100, t_lift=(50 if lift else None) if not ok else 50, acts=100, z0=0.9, target='x', t_ok=100 if ok else None, dmin=0.1, poi={})
    if not no_scene0: r['scene0'] = dict(nonrobot_bodies_sha=sha, nonrobot_qpos_sha='Q', **({} if no_lsha else dict(light_sha=lsha)))
    return r


def write(path, r, ns, nom, desc='task A view 0 0 100 0 0 initstate 1'):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(dict(args=dict(noise_seed=ns, armnom=1 if nom else 0, seed=5000, task=0, suite='s', init0=0), desc=desc, rows=[r]), open(path, 'w'))


def build(root, pert_ok, nom_ok, drop=None, breakpair=None, nom_kw=None, nom_desc=None, pert_kw=None):
    """pert_ok / nom_ok: {cell: bool}; draws all equal. Writes all new-run rollouts (pert draws 0-2, nom draws 0-2) under root/rollouts; P0 = pert draw-0 outcome."""
    for t in cells:
        for n in (0, 1, 2):
            if (t, 'pert', n) != drop: write(f'{root}/rollouts/pert_t{t}_n{n}.json', row(P0[t] if n == 0 else pert_ok[t], t, False, **(pert_kw or {})), n, False)
        for n in (0, 1, 2):
            if (t, 'nom', n) != drop: write(f'{root}/rollouts/nom_t{t}_n{n}.json', row(nom_ok[t], t, True, 0.5 if breakpair == t else 0.0, **(nom_kw or {})), n, True, **({'desc': nom_desc[t]} if nom_desc and t in nom_desc else {}))


def run(root, outdir, refroot):
    F.EXP = refroot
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


# ---- fix-round tests (launch_1 issues 2-6) ----
def scen(tag, pert_ok, nom_ok, fails, P0_, bn=None, drop_board=None, **bk):
    """full scenario through finalize.py main(); returns (rc, metrics, outdir)"""
    global P0
    P0 = P0_
    root = f'{tmp}/{tag}'; rr = f'{root}/ref'; os.makedirs(f'{rr}/code', exist_ok=True); open(f'{rr}/jobs.jsonl', 'w').close()
    bcall_ref(rr, fails)
    if drop_board:
        for g, pfx, t in drop_board: os.remove(f'{rr}/results/ref/{g}/{pfx}_t{t}.json')
    build(root, pert_ok, nom_ok, **bk)
    F.EXP = rr
    argv = ['f', '--rollouts', f'{root}/rollouts', '--out', f'{root}/out']
    if bn is not None:
        json.dump(bn, open(f'{root}/bn.json', 'w')); argv += ['--bcall-nom', f'{root}/bn.json']
    sys.argv = argv
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()): rc = F.main()
    return rc, json.load(open(f'{root}/out/metrics.json')), f'{root}/out'

T = lambda x: {t: x for t in cells}
allok = T(True)
# (f) full non-robot scene state unrecorded (no scene0 in the nominal rows): every cell unverified, no finalize.done
rc, M, od = scen('f', allok, allok, set(), allok, nom_kw=dict(no_scene0=True))
res.append(('f scene state unrecorded -> all cells unverified, exit 1, no done', '30 unverified, 0 cells, rc 1', f'{len(M["unverified_pairs"])} unverified, {M["n_cells"]} cells, rc {rc}',
            len(M['unverified_pairs']) == 30 and M['n_cells'] == 0 and rc == 1 and not os.path.exists(f'{od}/finalize.done')))
# (f2) scene0 missing on the perturbed rows only (old g360-style rows): every cell unverified
rc, M, od = scen('f2', allok, allok, set(), allok, pert_kw=dict(no_scene0=True))
res.append(('f2 scene0 missing on pert rows -> all cells unverified, exit 1, no done', '30 unverified, rc 1', f'{len(M["unverified_pairs"])} unverified, rc {rc}',
            len(M['unverified_pairs']) == 30 and rc == 1 and not os.path.exists(f'{od}/finalize.done')))
# (f3) all scene0 present and equal, full panel -> complete, finalize.done written
rc, M, od = scen('f3', allok, allok, set(), allok)
res.append(('f3 full verified panel -> 30 cells, rc 0, finalize.done', '30 cells, rc 0, done', f'{M["n_cells"]} cells, rc {rc}', M['n_cells'] == 30 and rc == 0 and os.path.exists(f'{od}/finalize.done')))
# (g) non-robot scene state differs (scene0 sha) on one cell only -> that cell excluded; instruction differs on another -> excluded
nd = {F.ROBOT_IDS[3]: 'task B view 0 0 100 0 0 initstate 1'}
rc, M, od = scen('g', allok, allok, set(), allok, nom_desc=nd)
res.append(('g instruction differs on one pair cell -> excluded', f'[{F.ROBOT_IDS[3]}]', str(M['unverified_pairs']), M['unverified_pairs'] == [F.ROBOT_IDS[3]] and rc == 1))
rc, M, od = scen('g2', allok, allok, set(), allok, nom_desc={F.ROBOT_IDS[4]: 'task A view 0 0 100 0 0 initstate 2'})
res.append(('g2 lighting/view/initstate text differs -> excluded', f'[{F.ROBOT_IDS[4]}]', str(M['unverified_pairs']), M['unverified_pairs'] == [F.ROBOT_IDS[4]]))
rc, M, od = scen('g3', allok, allok, set(), allok, nom_kw=dict(sha='Z'))
res.append(('g3 non-robot scene sha differs on every cell -> all excluded', '30 unverified', f'{len(M["unverified_pairs"])}', len(M['unverified_pairs']) == 30))
# (g4) lighting-only mismatch, identical descriptions (light_sha differs, all else equal) -> all cells excluded
rc, M, od = scen('g4', allok, allok, set(), allok, nom_kw=dict(lsha='M'))
res.append(('g4 lighting-only mismatch, same description -> all excluded', '30 unverified', f'{len(M["unverified_pairs"])}', len(M['unverified_pairs']) == 30 and rc == 1))
# (g5) lighting digest missing on both sides (other scene0 data present, absent == absent) -> all excluded
rc, M, od = scen('g5', allok, allok, set(), allok, nom_kw=dict(no_lsha=True), pert_kw=dict(no_lsha=True))
res.append(('g5 light digest missing on both sides -> all excluded', '30 unverified', f'{len(M["unverified_pairs"])}', len(M['unverified_pairs']) == 30 and rc == 1))
# (h) a missing g339 record on an included cell: explicit 'missing', not a success, no finalize.done, same for g338
fl = set(F.ROBOT_IDS[:10]); P = {t: t not in fl for t in cells}
rc, M, od = scen('h', P, allok, fl, P, drop_board=[('g339', 'pibcallSp_Robot_sc5000', F.ROBOT_IDS[0])])
pu = [json.loads(l) for l in open(f'{od}/per_unit.jsonl')]
lab = [x['by']['board_g339'] for x in pu if x['unit'] == str(F.ROBOT_IDS[0]) and x['metric'] == 'teacher_nominal_failure_rate']
res.append(('h missing g339 record: labelled missing, not success; incomplete, rc 1, no done', "['missing'], g339_missing [cell]", f'{lab}, {M["board_missing"]["g339"]}',
            lab == ['missing'] and M['board_missing']['g339'] == [F.ROBOT_IDS[0]] and M['complete'] is False and rc == 1 and not os.path.exists(f'{od}/finalize.done')
            and F.ROBOT_IDS[0] not in M['teacher_failure_rate_on_board_failures']['cells']))
rc, M, od = scen('h2', P, allok, fl, P, drop_board=[('g338', 'simbcallSp_Robot_sc5000', F.ROBOT_IDS[1])])
res.append(('h2 missing g338 record: incomplete, rc 1, no done', "g338_missing [cell]", str(M['board_missing']['g338']), M['board_missing']['g338'] == [F.ROBOT_IDS[1]] and rc == 1 and not os.path.exists(f'{od}/finalize.done')))
# (i) signed per-cell pose penalties + known r. teacher fails perturbed on cells 0..9 (all draws), succeeds nominal everywhere: penalty +1 on 0..9, 0 elsewhere.
# BCall (g338/g339) fails on cells 2..11; T01 nominal = 1 everywhere -> BCall penalty (nominal - perturbed) = +1 on 2..11, 0 elsewhere.
# overlap 8 of 10 -> r = (30*8 - 10*10)/(30*10 - 100) = 0.7 exactly; reversing either subtraction gives -0.7.
tf = set(F.ROBOT_IDS[:10]); bf = set(F.ROBOT_IDS[2:12])
Pi = {t: t not in tf for t in cells}
bn = {str(t): 1.0 for t in cells}
rc, M, od = scen('i', Pi, allok, bf, Pi, bn=bn)
tp = {t: M['per_cell'][str(t)]['teacher_pose_penalty'] for t in cells}
sign_ok = all(tp[t] == (1.0 if t in tf else 0.0) for t in cells)
cp = M['teacher_vs_student_pose_penalty_correlation']
bp_ok = cp.get('status') == 'computed' and all(cp['bcall_penalty'][str(t)] == (1.0 if t in bf else 0.0) for t in cells) and all(cp['teacher_penalty'][str(t)] == tp[t] for t in cells)
res.append(('i signed teacher penalty (nominal - perturbed) per cell: +1 on planted cells, 0 elsewhere', 'True', str(sign_ok), sign_ok))
res.append(('i signed BCall penalty (T01 nominal - g338) per cell: +1 on planted cells, 0 elsewhere', 'True', str(bp_ok), bp_ok))
res.append(('i Pearson r from the synthetic complete BCall nominal panel through finalize.py', 0.7, cp.get('r'), cp.get('r') is not None and abs(cp['r'] - 0.7) < 1e-9 and rc == 0))
# the same panel with the BCall penalty sign reversed (T01 nominal 0, g338 ok True -> -1): r must flip to -0.7
bfl = set(F.ROBOT_IDS[2:12]); rc, M, od = scen('i2', Pi, allok, set(), Pi, bn={str(t): (0.0 if t in bfl else 1.0) for t in cells})
r2 = M['teacher_vs_student_pose_penalty_correlation']['r']
res.append(('i2 BCall penalty of opposite sign (T01 nominal 0, g338 success on 2..11) -> r = -0.7', -0.7, r2, r2 is not None and abs(r2 + 0.7) < 1e-9))
# (j) incomplete BCall nominal panel -> deferred with the missing cells listed, no r
bn_part = {k: v for k, v in bn.items() if int(k) not in (F.ROBOT_IDS[7], F.ROBOT_IDS[8])}
rc, M, od = scen('j', Pi, allok, bf, Pi, bn=bn_part)
cj = M['teacher_vs_student_pose_penalty_correlation']
res.append(('j partial BCall nominal panel (2 cells missing) -> deferred, r None, missing cells listed', f'deferred, {sorted([F.ROBOT_IDS[7], F.ROBOT_IDS[8]])}', f'{cj["status"]}, {cj.get("missing_cells")}',
            cj['status'].startswith('deferred') and cj['r'] is None and cj['missing_cells'] == sorted([F.ROBOT_IDS[7], F.ROBOT_IDS[8]])))
# (j2) partial verified coverage (one unverified cell) with a complete T01 file -> deferred (no subset r)
rc, M, od = scen('j2', Pi, allok, bf, Pi, bn=bn, breakpair=412)
cj = M['teacher_vs_student_pose_penalty_correlation']
res.append(('j2 one unverified cell + complete T01 file -> deferred, missing [412]', 'deferred, [412]', f'{cj["status"]}, {cj.get("missing_cells")}', cj['status'].startswith('deferred') and cj['r'] is None and cj['missing_cells'] == [412]))
# (j3) no T01 file -> deferred
rc, M, od = scen('j3', Pi, allok, bf, Pi)
res.append(('j3 no T01 file -> deferred', 'deferred', M['teacher_vs_student_pose_penalty_correlation']['status'], M['teacher_vs_student_pose_penalty_correlation']['status'].startswith('deferred')))
# (k) BCall failure stage per cell: g339 failures with a lift -> post_lift; failure rows without t_lift key -> unavailable
rc, M, od = scen('k', Pi, allok, bf, Pi)
st = {t: M['per_cell'][str(t)]['bcall_g339_stage'] for t in cells}
k_ok = all(st[t] == ('post_lift' if t in bf else 'none') for t in cells) and M['bcall_stage_counts']['g339']['post_lift'] == 10 and 'unavailable' in M['per_cell'][str(cells[0])]['bcall_nominal_stage']
res.append(('k BCall stage per cell (g339/g338) emitted next to teacher stages; nominal BCall stage marked unavailable', 'post_lift x10 on planted fails, none elsewhere', str(M['bcall_stage_counts']['g339']), k_ok))
ok = all(r[3] for r in res)
for r in res: print('PASS' if r[3] else 'FAIL', r[0], '| expected', r[1], '| actual', r[2])
print('ALL PASS' if ok else 'FAILED')
shutil.rmtree(tmp)
sys.exit(0 if ok else 1)
