# E-0043 p4: see rescore.sh. Usage: rescore.py [--check] [--units-rows PER_UNIT.jsonl]  (project root)
import sys, os, json, re, shutil, subprocess, hashlib, tempfile
E = 'experiments/E-0043'; S = E + '/results/smoke'; ROWS = E + '/results/dry5/per_unit.jsonl'; PY = os.environ.get('PY') or sys.executable
sha_f = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
def code_sha(): return subprocess.run("find code -type f -not -path '*/__pycache__/*' | LC_ALL=C sort | xargs sha256sum | sha256sum", shell=True, cwd=E, capture_output=True, text=True).stdout.split()[0]
if '--units-rows' in sys.argv: ROWS = sys.argv[sys.argv.index('--units-rows') + 1]
if not os.path.exists(ROWS): ROWS = S + '/per_unit.jsonl'
def patch(blk):  # the block between the markers of smoke.md and manifest.md (appended when absent)
    for f in ('smoke.md', 'manifest.md'):
        p = f'{S}/{f}'; s = open(p).read() if os.path.exists(p) else ''
        s = re.sub(r'<!-- rescore:begin -->.*?<!-- rescore:end -->', lambda m: blk, s, flags=re.S) if '<!-- rescore:begin -->' in s else s.rstrip('\n') + '\n\n' + blk + '\n'; open(p, 'w').write(s)
if '--patch' in sys.argv: patch(json.load(open(S + '/rescore.json'))['block']); print('rescore block patched into smoke.md and manifest.md'); sys.exit(0)
def refuse(why, rc=11): print('RESCORE: REFUSED -', why); sys.exit(rc)
pre = sha_f(E + '/prereg.md')
if os.path.exists(E + '/prereg.lock') and open(E + '/prereg.lock').read().split()[:1] != [pre]: refuse(f'prereg.lock is not the sha256 of prereg.md ({pre})')
def stored():  # every hash stored by an earlier rescore
    h = {}
    for f in ('score_copy.json', 'fixtures.json', 'rescore.json'):
        if os.path.exists(f'{S}/{f}'):
            d = json.load(open(f'{S}/{f}')); h[f] = d.get('prereg_sha256') or (d.get('rescore') or {}).get('prereg_sha256_scorer')
    return h
if '--check' in sys.argv:
    h = stored(); bad = {k: v for k, v in h.items() if v != pre}; print('stored prereg hashes:', h, 'current', pre)
    if not h or bad: refuse('stored hash differs from the current prereg.md (or none stored): ' + json.dumps(bad or h))
    print('RESCORE --check: OK'); sys.exit(0)
before = stored(); T = tempfile.mkdtemp(prefix='e43_rescore_'); out = {}
try:
    # 1. the dry5 rows through score.py in a temporary copy with a valid lock of the CURRENT prereg.md
    R = T + '/copy'; ed = R + '/experiments/E-0043'; os.makedirs(ed + '/results'); os.makedirs(ed + '/code'); os.makedirs(R + '/scripts')
    shutil.copy(E + '/prereg.md', ed + '/prereg.md'); shutil.copy(E + '/code/analyze.py', ed + '/code/analyze.py'); shutil.copy('scripts/score.py', R + '/scripts/score.py'); shutil.copy(ROWS, ed + '/results/per_unit.jsonl')
    open(ed + '/prereg.lock', 'w').write(sha_f(ed + '/prereg.md') + '  prereg.md\n')
    r = subprocess.run([sys.executable, '-B', 'scripts/score.py', 'experiments/E-0043', '--out', T + '/score_copy.json', '--boot', '200'], cwd=R, capture_output=True, text=True); open(S + '/score_copy.out', 'w').write(r.stdout + r.stderr)
    V = json.load(open(T + '/score_copy.json'))
    V['rescore'] = dict(prereg_sha256_scorer=V['prereg_sha256'], prereg_sha256_current=pre, code_sha256=code_sha(), analyze_py_sha256_copied=sha_f(ed + '/code/analyze.py'), score_py_sha256_read=sha_f(R + '/scripts/score.py'), per_unit_source=ROWS, per_unit_sha256=sha_f(ed + '/results/per_unit.jsonl'), per_unit_rows=sum(1 for _ in open(ed + '/results/per_unit.jsonl')), note='score.py reads prereg.md, prereg.lock and per_unit.jsonl of the copy; analyze.py is copied for the record and is not read by score.py')
    json.dump(V, open(S + '/score_copy.json', 'w'), indent=1)
    # 2. every decision fixture (finalize.sh + score.py in a temporary copy, full-size panels)
    r = subprocess.run([PY, '-B', E + '/code/fixtures.py', T + '/fx'], capture_output=True, text=True); open(S + '/fixtures.out', 'w').write(r.stdout + r.stderr); print(r.stdout.strip().split('\n')[-1] if r.stdout.strip() else r.stderr[-800:])
    FX = json.load(open(T + '/fx/fixtures.json')); json.dump(FX, open(S + '/fixtures.json', 'w'), indent=1)
    # 3. checks
    prev = {c['case']: (c['actual_verdict'], c['actual_score']) for c in json.load(open(S + '/fixtures_before_p4.json'))['cases']} if os.path.exists(S + '/fixtures_before_p4.json') else {}
    tab = [(c['case'], prev.get(c['case'], ('-', '-')), (c['actual_verdict'], c['actual_score']), c['expected_verdict'], c['hash_ok'] if 'hash_ok' in c else (c.get('prereg_sha256_scorer', pre) == pre), c['ok_row']) for c in FX['cases']]
    why = []
    if pre != sha_f(E + '/prereg.md'): why.append('prereg.md changed during the run')
    if V['rescore']['prereg_sha256_scorer'] != pre: why.append(f"score copy read prereg {V['rescore']['prereg_sha256_scorer']}, current {pre}")
    if V['problems'] or not V['lock_ok']: why.append(f"score copy problems {V['problems']} lock_ok {V['lock_ok']}")
    if FX['prereg_sha256'] != pre or any(c.get('prereg_sha256_scorer', pre) != pre for c in FX['cases']): why.append('a fixture row read another prereg hash')
    if not all(c['ok_row'] for c in FX['cases']): why.append('fixture rows not ok: ' + str([c['case'] for c in FX['cases'] if not c['ok_row']]))
    changed = [t[0] for t in tab if t[1] != ('-', '-') and t[1] != t[2]]
    if changed: why.append('verdict changed against the stored p3 fixtures: ' + str(changed))
    out = dict(prereg_sha256=pre, code_sha256=code_sha(), stored_before=before, stored_before_matches=all(v == pre for v in before.values()), fixtures_before_after=[dict(case=t[0], before=t[1], after=t[2], expected=t[3], ok=t[5]) for t in tab], score_copy=dict(verdict=V['verdict'], problems=V['problems'], lock_ok=V['lock_ok']), refused=why or None)
    json.dump(out, open(S + '/rescore.json', 'w'), indent=1)
    blk = ['<!-- rescore:begin -->', f"## Rescore (code/rescore.sh, no GPU, no model call): temporary copy with a valid lock of the prereg.md in the folder at that moment", f"- prereg.md sha256 read by the scorer: **{V['rescore']['prereg_sha256_scorer']}** (current file: {pre}; stored hashes before this run: {before or 'none'})",
           f"- code sha256 (`cd experiments/E-0043 && find code -type f | LC_ALL=C sort | xargs sha256sum | sha256sum`, no __pycache__): **{out['code_sha256']}**; score.py sha256 {V['rescore']['score_py_sha256_read'][:16]}, rows scored: {ROWS} ({V['rescore']['per_unit_rows']} rows, sha256 {V['rescore']['per_unit_sha256'][:16]}): verdict {V['verdict']}, problems {V['problems']}, lock_ok {V['lock_ok']} (results/smoke/score_copy.json)",
           '| fixture | verdict before (p3) | verdict after | score.py before / after | expected | prereg sha256 read by the scorer | code sha256 (copy) | row ok |', '|---|---|---|---|---|---|---|---|']
    for c, t in zip(FX['cases'], tab): blk.append(f"| {t[0]} | {t[1][0]} | {t[2][0]} | {t[1][1]} / {t[2][1]} | {t[3]} | {c.get('prereg_sha256_scorer', 'no scorer run (finalize stops)')[:16]} | {c.get('code_sha256_copy', '-')[:16]} | {t[5]} |")
    blk += [f"- status: {'REFUSED: ' + '; '.join(why) if why else 'OK'}", '<!-- rescore:end -->']; blk = '\n'.join(blk)
    out['block'] = blk; json.dump(out, open(S + '/rescore.json', 'w'), indent=1); patch(blk)
    for t in tab: print(f'  {t[0]:42s} before {t[1]} after {t[2]} expected {t[3]} ok {t[5]}')
    if why: refuse('; '.join(why), 12)
    h = {k: v for k, v in stored().items() if v != pre}
    if h: refuse('a stored hash differs after the run: ' + json.dumps(h), 13)
    print(f'RESCORE: OK prereg {pre} code {out["code_sha256"]}')
finally: shutil.rmtree(T, ignore_errors=True)
