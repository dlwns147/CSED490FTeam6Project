# Evidence packs for Codex (2026-12-01). Codex's sandbox cannot execute commands on GS11 (no user namespaces for bwrap), so instead of
# reading files it gets a mechanically aggregated, conclusion-free summary of the raw results inline in its prompt.
#   python make_pack.py blind  OUT   -> per-arm aggregates of every result group + the job line that produced each arm (no write-ups)
#   python make_pack.py audit  OUT   -> the same + the QUEUE.md entries since a date + the PI_RESULTS headline section
import json,glob,os,re,sys,collections,numpy as np
RT='/SSD/dl_imp_vla/rt'; P='/NAS/SJ/POSTECH/dl_imp/project'; mode,out=sys.argv[1],sys.argv[2]; since=sys.argv[3] if len(sys.argv)>3 else '2026-11-30'
def arm_of(f): return re.sub(r'_sc\d+_t\d+\.json$','',os.path.basename(f))
def jobline(group,arm):
    for jf in sorted(glob.glob(f'{RT}/{group}*.jobs')):
        for l in open(jf):
            if f'/{group}/{arm}_sc' in l:
                l=re.sub(r'--dev cuda:\d+ ','',l.strip()); l=re.sub(r' --out \S+','',l); return l
    return ''
lines=['# Raw-result aggregates (mechanical; per arm: episodes, success %, failure kinds, median steps)','',
       'Columns: arm | n episodes | success % | failed without lift | failed after lift | median episode steps | job line (policy, checkpoint, suite, perturbation flags)','']
for gd in sorted(glob.glob(f'{RT}/g2[5-9][0-9]'))+sorted(glob.glob(f'{RT}/g3[0-9][0-9]')):
    g=os.path.basename(gd); arms=collections.defaultdict(list)
    for f in glob.glob(f'{gd}/*.json'):
        try: d=json.load(open(f))
        except Exception: continue
        arms[arm_of(f)]+=d.get('rows',[])
    if not arms: continue
    lines.append(f'## {g}')
    for a,R in sorted(arms.items()):
        if not R: continue
        ok=np.array([bool(r.get('ok')) for r in R]); lift=np.array([r.get('t_lift') is not None for r in R])
        lines.append(f"{a} | {len(R)} | {100*ok.mean():.1f} | {int(((~ok)&~lift).sum())} | {int(((~ok)&lift).sum())} | {int(np.median([r.get('t',0) for r in R]))} | {jobline(g,a)[:260]}")
    lines.append('')
if mode=='audit':
    q=open(f'{P}/docs/QUEUE.md').read(); i=q.find(f'[{since}'); lines+=['','# docs/QUEUE.md entries since '+since,'',q[i:] if i>=0 else '']
    r=open(f'{P}/docs/PI_RESULTS.md').read(); lines+=['','# docs/PI_RESULTS.md (current)','',r]
open(out,'w').write('\n'.join(lines)); print(out,len('\n'.join(lines)),'chars')
