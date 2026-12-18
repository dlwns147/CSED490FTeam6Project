# E-0043 p3, issues 2 and 3: every decision-table case, with fixtures of FULL panel size, through finalize.sh and scripts/score.py in a temporary copy of the experiment folder
# (valid prereg.lock = sha256 of prereg.md; the copy of finalize.sh differs from the real one in its work-dir line only). Never writes into the real experiment folder.
# p4: the hashes the scorer and finalize.sh really read go into every row; the claim wording is asserted exactly.
# Usage (in the dlimp container, project root = /NAS/SJ/POSTECH/dl_imp/project):  /SSD/dl_imp_vla/env/bin/python -B experiments/E-0043/code/fixtures.py OUTDIR
import sys, os, json, shutil, subprocess, hashlib, time
sha_f = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
def code_sha(d):  # the kit's code hash: cd <experiment folder> && find code -type f | LC_ALL=C sort | xargs sha256sum | sha256sum (no __pycache__)
    return subprocess.run("find code -type f -not -path '*/__pycache__/*' | LC_ALL=C sort | xargs sha256sum | sha256sum", shell=True, cwd=d, capture_output=True, text=True).stdout.split()[0]
CLAIM_LINE = 'Claim: success-margin claim against released TurboVLA only.'  # the registered wording, written out here and not imported from analyze.py
H = os.path.dirname(os.path.abspath(__file__)); E0 = os.path.abspath(H + '/..'); O = os.path.abspath(sys.argv[1]); PROJ = os.path.abspath(E0 + '/../..')
shutil.rmtree(O, ignore_errors=True); os.makedirs(O); B = O + '/out'; R = O + '/root'; E = R + '/experiments/E-0043'; os.makedirs(B)
src = open(H + '/test_analyze.py').read().split('# the rule on hand-made intervals')[0]; sys.argv = ['t', B + '/gen', 'S']; g = dict(__file__=H + '/test_analyze.py', __name__='fx'); exec(compile(src, 'test_analyze_prelude', 'exec'), g)
make, ARMS, TK, U = g['make'], g['ARMS'], g['TK'], g['U']; sec = lambda c, a, t: dict(OURS=10., TV=25., TV0=10., TV7=14., TVX=25., PI0=9.)[a]
W2 = lambda c, a, t, j: c == 's0' or (j + t) % 15 >= (1 if a in ('OURS', 'TV0') else 2)
def t5(c, a, t, j):  # task 5 alone decides: TurboVLA 0/15 there
    if t == 5: return a == 'OURS'
    return (t * 7 + j * 4) % 15 >= 4 if a == 'OURS' else (t * 11 + j * 7) % 15 >= 4
def cx(c, a, t, j):  # review_2's counterexample: full panel WIN, panel without task 5 LOSS
    if c == 's0': return True
    if t == 5: return a == 'OURS' and j < 10
    return not (a == 'OURS' and t in (0, 1, 2, 3, 4, 6) and j == 0)
tvx_like_ours = lambda c, a, t, j: W2(c, 'OURS' if a == 'TVX' else a, t, j)
CASES = [  # name, ok, sec, expected verdict, expected score.py status, expected claim flag (OURS/TVX interval reaches 1; None = not applicable)
    ('SIM-WIN', W2, sec, 'SIM-WIN', 'promote', False), ('SIM-LOSS by success', lambda c, a, t, j: c == 's0' or (j + t) % 15 >= (4 if a == 'OURS' else 0), sec, 'SIM-LOSS', 'kill', None),
    ('SIM-LOSS by rate', lambda c, a, t, j: (j + t) % 15 >= 1, lambda c, a, t: 30. if a == 'OURS' else 15., 'SIM-LOSS', 'kill', None), ('OPEN', lambda c, a, t, j: (t * 7 + j * 4) % 15 >= 4 if a == 'OURS' else (t * 11 + j * 7) % 15 >= (4 if a != 'TV0' else 2) if a != 'OURS' else 0, sec, 'OPEN', 'hold', None),
    ('full-panel-only WIN', t5, sec, 'OPEN', 'hold', None), ('SIM-WIN, OURS/TVX interval includes 1', tvx_like_ours, lambda c, a, t: 10. if a == 'TVX' else sec(c, a, t), 'SIM-WIN', 'promote', True),
    ('review_2 counterexample', cx, sec, 'OPEN', 'hold', None), ('partial panel (TV job missing)', W2, sec, 'no verdict (finalize stops)', 'no per_unit.jsonl', None)]
fin = open(E0 + '/code/finalize.sh').read(); assert fin.count('B=/SSD/dl_imp_vla/work/E-0043/out') == 1
def mk_root():
    shutil.rmtree(R, ignore_errors=True); os.makedirs(E + '/results'); shutil.copytree(E0 + '/code', E + '/code', ignore=shutil.ignore_patterns('__pycache__')); open(E + '/code/finalize.sh', 'w').write(fin.replace('B=/SSD/dl_imp_vla/work/E-0043/out', 'B=' + B))
    for f in ('units', 'ranges', 'config', 'tv_pi_ms', 'tv_pi_ms_rel'): shutil.copy(f'{E0}/results/{f}.json', f'{E}/results/{f}.json')
    shutil.copy(E0 + '/prereg.md', E + '/prereg.md'); open(E + '/prereg.lock', 'w').write(hashlib.sha256(open(E + '/prereg.md', 'rb').read()).hexdigest() + '  prereg.md\n'); os.makedirs(R + '/scripts'); shutil.copy(PROJ + '/scripts/score.py', R + '/scripts/score.py')
out = []; hand = None
for i, (nm, ok, sc, ev, es, ef) in enumerate(CASES):
    gen = f'case{i}'; edit = (lambda d, c, a, t, lo: (c, a, t, lo) == ('mov', 'TV', 9, 2)) if 'partial' in nm else None; make(gen, ok, sc, edit, ('--boot', '300')); shutil.rmtree(f'{B}/gen/{gen}_out', ignore_errors=True); mk_root()
    shutil.rmtree(B + '/full', ignore_errors=True); shutil.move(f'{B}/gen/{gen}', B + '/full'); os.makedirs(B + '/full/cont', exist_ok=True); open(B + '/full.log', 'w').write(f'START {int(time.time())} fixture\nEXIT 0 {int(time.time())}\n')
    nfiles = len(os.listdir(B + '/full')); f = subprocess.run(['bash', 'experiments/E-0043/code/finalize.sh', 'full'], cwd=R, capture_output=True, text=True); row = dict(case=nm, files=nfiles, finalize_rc=f.returncode, expected_verdict=ev, expected_score=es, expected_claim_flag=ef, finalize_tail=(f.stdout + f.stderr).strip().split('\n')[-1][:200])
    cd = f'{O}/cases/{i}'; os.makedirs(cd)
    if f.returncode == 0:
        S = json.load(open(E + '/results/full/stage.json')); sc_ = subprocess.run([sys.executable, '-B', 'scripts/score.py', 'experiments/E-0043', '--out', cd + '/verdict.json', '--boot', '200'], cwd=R, capture_output=True, text=True); V = json.load(open(cd + '/verdict.json'))
        row.update(actual_verdict=S['verdict'], actual_score=V['verdict'], score_problems=V['problems'], lock_ok=V['lock_ok'], checks=[(c['role'], c['metric'], c['value'], c['status']) for c in V['checks']], panel_verdicts=S['panel_verdicts'], claim_flag=S['claim']['tvx_interval_reaches_1'], claim_scope=S['claim']['claim_scope'], ours_over_tvx_ci=[round(x, 3) for x in S['claim']['ours_over_tvx_ci']],
                   R=round(S['contrasts']['OURS / TV | mov']['ratio'], 4), Dy_pp=round(100 * S['contrasts']['OURS / TV | mov']['diff'], 2), per_unit_rows=sum(1 for _ in open(E + '/results/per_unit.jsonl')), results_per_unit_copied=os.path.exists(E + '/results/per_unit.jsonl'), raw_gz=len(os.listdir(E + '/results/raw')) if os.path.isdir(E + '/results/raw') else 0,
                   claim_line_ok=None, prereg_sha256_scorer=V['prereg_sha256'], prereg_sha256_file_in_copy=sha_f(E + '/prereg.md'), prereg_sha256_current=sha_f(E0 + '/prereg.md'), code_sha256_real=code_sha(E0), code_sha256_copy=code_sha(E), analyze_py_sha256_read=sha_f(E + '/code/analyze.py'), score_py_sha256_read=sha_f(R + '/scripts/score.py'),
                   ok_row=(S['verdict'] == ev and V['verdict'] == es and not V['problems'] and (ef is None or S['claim']['tvx_interval_reaches_1'] == ef)))
        cl = S['claim']; md = open(E + '/results/full/stage.md').read().split('\n'); xr_ = cl['ours_over_tvx_ci']; xd_ = cl['ours_minus_tvx_success_ci_pp']
        want_desc = f"Descriptive, not part of the claim: OURS / TVX moving ratio {cl['ours_over_tvx_ratio']:.2f} [{xr_[0]:.2f}, {xr_[1]:.2f}] (interval reaches 1: {cl['tvx_interval_reaches_1']}); OURS - TVX success difference {cl['ours_minus_tvx_success_pp']:+.1f} pp [{xd_[0]:+.1f}, {xd_[1]:+.1f}]."
        if ev.startswith('SIM-WIN'): row['claim_line_ok'] = cl['claim_scope'] == CLAIM_LINE[len('Claim: '):-1] and CLAIM_LINE in md and want_desc in md and 'TurboVLA-BC' not in ' '.join(l for l in md if l.startswith('Claim:'))
        else: row['claim_line_ok'] = cl['claim_scope'] == 'no claim (verdict is not a WIN)' and 'Claim: no claim (verdict is not a WIN).' in md
        row['claim_line'] = [l for l in md if l.startswith('Claim:') or l.startswith('Descriptive, not part')]; row['ok_row'] = row['ok_row'] and row['claim_line_ok'] and row['prereg_sha256_scorer'] == row['prereg_sha256_current'] == row['prereg_sha256_file_in_copy']
        shutil.copy(E + '/results/full/stage.json', cd + '/stage.json'); shutil.copy(E + '/results/full/stage.md', cd + '/stage.md')
        if i == 0:  # issue 3: the moving fixture, R and Dy by hand from the raw result files (not through analyze.py)
            cnt = {}
            for fn in os.listdir(B + '/full'):
                if not fn.endswith('.json') or '_mov_' not in fn or fn.split('_')[0] not in ('OURS', 'TV'): continue
                d = json.load(open(f'{B}/full/{fn}')); a = fn.split('_')[0]; z = cnt.setdefault(a, [0, 0, 0.])
                for r in d['rows']: s = r['stay']['acc'].get('3'); z[0] += 1; z[1] += bool(r['ok']); z[2] += (s[0] * 0.05 if r['ok'] else 60.)
            (nO, kO, sO), (nT, kT, sT) = cnt['OURS'], cnt['TV']; hand = dict(OURS=dict(units=nO, successes=kO, seconds=sO), TV=dict(units=nT, successes=kT, seconds=sT), R_by_hand=(kO / sO) / (kT / sT), R_by_hand_text='(140 / 2000 s) / (130 / 4450 s) = 2.39615', Dy_by_hand_pp=100 * (kO - kT) / nO, analyzer_R=row['R'], analyzer_Dy_pp=row['Dy_pp'], analyzer_cells={k: [v['ok'], v['robot_s'], v['per_min']] for k, v in S['cells'].items() if k in ('OURS | mov', 'TV | mov')})
    else: row.update(actual_verdict='none (no stage.json)', actual_score='no per_unit.jsonl' if not os.path.exists(E + '/results/per_unit.jsonl') else 'present', ok_row=f.returncode == 3 and not os.path.exists(E + '/results/full/stage.json') and not os.path.exists(E + '/results/per_unit.jsonl'))
    out.append(row); print(json.dumps({k: v for k, v in row.items() if k != 'checks'}), flush=True)
json.dump(dict(prereg_sha256=sha_f(E0 + '/prereg.md'), code_sha256=code_sha(E0), cases=out, moving_fixture=hand, finalize_sh_diff='B=' + B + ' replaces B=/SSD/dl_imp_vla/work/E-0043/out; nothing else'), open(O + '/fixtures.json', 'w'), indent=1); print('ALL ROWS OK' if all(r['ok_row'] for r in out) else 'SOME ROW NOT OK')
