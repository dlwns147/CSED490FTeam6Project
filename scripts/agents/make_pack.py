# Evidence packs for Codex (2026-12-01). Codex's sandbox cannot execute commands on GS11 (no user namespaces for bwrap), so instead of
# reading files it gets a mechanically aggregated, conclusion-free summary of the raw results inline in its prompt.
#   python make_pack.py blind  OUT   -> per-arm aggregates of every result group + the job line that produced each arm (no write-ups)
#   python make_pack.py audit  OUT   -> the same + the QUEUE.md entries since a date + the PI_RESULTS headline section
import json,glob,os,re,sys,collections,numpy as np
RT='/SSD/dl_imp_vla/rt'; P='/NAS/SJ/POSTECH/dl_imp/project'; mode,out=sys.argv[1],sys.argv[2]; since=sys.argv[3] if len(sys.argv)>3 else '2026-11-30'
# mode 'review': arg 3 is a comma-separated list of project-relative files (agent docs, QUEUE excerpts) appended after the aggregates
def arm_of(f): return re.sub(r'_sc\d+_t\d+\.json$','',os.path.basename(f))
def jobline(group,arm):
    # one job line per arm as a TEMPLATE: the per-job task id is replaced by <task> (round-1 lesson: showing the first job's task id made
    # arms on identical cells look like different tasks). Cells are compared through the task-set fingerprint instead.
    for jf in sorted(glob.glob(f'{RT}/{group}*.jobs')):
        for l in open(jf):
            if f'/{group}/{arm}_sc' in l:
                l=re.sub(r'--dev cuda:\d+ ','',l.strip()); l=re.sub(r' --out \S+','',l); return re.sub(r'--task \d+','--task <task>',l)
    return ''
import hashlib
def fp(R):  # fingerprint of the evaluated cells (suite, task, init state, episode)
    return hashlib.md5(repr(sorted(R)).encode()).hexdigest()[:6]
lines=['# Raw-result aggregates (mechanical; per arm: episodes, success %, failure kinds, median steps)','',
       'Columns: arm | n episodes | success % | failed without lift | failed after lift | median steps of successes | n distinct tasks | cell fingerprint | job-line template',
       'Arms with the same cell fingerprint were evaluated on exactly the same (suite, task id, init state, episode) cells, so they are paired.',
       'Board arms (--policy pi) do not record the checkpoint in their args; the checkpoint is identified by the arm name (pi<head>...) and the QUEUE entry.',
       'Sim teacher arms use --policy remote; pi05* arms are pi0.5, turbo* arms are TurboVLA.','']
for gd in sorted(glob.glob(f'{RT}/g2[5-9][0-9]'))+sorted(glob.glob(f'{RT}/g3[0-9][0-9]')):
    g=os.path.basename(gd); arms=collections.defaultdict(list)
    for f in glob.glob(f'{gd}/*.json'):
        try: d=json.load(open(f))
        except Exception: continue
        if not isinstance(d,dict): continue
        a=d.get('args',{}); arms[arm_of(f)]+=[dict(r,_cell=(a.get('suite'),a.get('task'),a.get('init0'),r.get('ep'))) for r in d.get('rows',[])]
    if not arms: continue
    lines.append(f'## {g}')
    for a,R in sorted(arms.items()):
        if not R: continue
        ok=np.array([bool(r.get('ok')) for r in R]); lift=np.array([r.get('t_lift') is not None for r in R])
        st=[r.get('t',0) for r in R if r.get('ok')]; cells=[r['_cell'] for r in R]
        lines.append(f"{a} | {len(R)} | {100*ok.mean():.1f} | {int(((~ok)&~lift).sum())} | {int(((~ok)&lift).sum())} | {int(np.median(st)) if st else '-'} | {len({c[1] for c in cells})} | {fp(cells)} | {jobline(g,a)[:240]}")
    lines.append('')
if mode=='review':
    for f in since.split(','):
        if f.startswith('QUEUE@'):  # QUEUE@<date prefix>: the QUEUE.md entries from that date on
            q=open(f'{P}/docs/QUEUE.md').read(); i=q.find('['+f[6:]); lines+=['',f'# docs/QUEUE.md since {f[6:]}','',q[i:] if i>=0 else '']
        else: lines+=['',f'# {f}','',open(f'{P}/{f}').read()]
if mode=='audit':
    q=open(f'{P}/docs/QUEUE.md').read(); i=q.find(f'[{since}'); lines+=['','# docs/QUEUE.md entries since '+since,'',q[i:] if i>=0 else '']
    r=open(f'{P}/docs/PI_RESULTS.md').read(); lines+=['','# docs/PI_RESULTS.md (current)','',r]
open(out,'w').write('\n'.join(lines)); print(out,len('\n'.join(lines)),'chars')
