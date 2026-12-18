# f, tasks, optimistic vectors and 10-task cluster bootstrap. usage: summ44.py CENSUS.json OUT.md
import sys,json,collections,numpy as np
R=json.load(open(sys.argv[1])); O=[json.loads(l) for l in open('experiments/E-0032/results/outputs.jsonl')]
task={x['cell']:x['task'] for x in O if x['arm']=='C' and x['suite']=='plus'}; fam={x['cell']:x['family'] for x in O if x['arm']=='C' and x['suite']=='plus'}
B={x['cell']:int(x['ok']) for x in O if x['arm']=='base' and x['suite']=='plus'}; Cc={x['cell']:int(x['ok']) for x in O if x['arm']=='C' and x['suite']=='plus'}
cells=sorted(R); assert all(R[c]['ok']==bool(Cc[c]) for c in cells), 'native ok differs from E-0032 C'
def elig(r,mode):
    if r['ok'] or r['stable'] is None or not r['pred_stays_true']: return False
    if mode=='direct': return not r['exposed_direct']
    if mode=='strict': return not r['exposed_any']
    if mode=='any': return True
rng=np.random.default_rng(20261201); tk=sorted(set(task.values()))
def boot(d):
    d=np.array(d,float); t=np.array([task[c] for c in cells]); idx=[np.where(t==k)[0] for k in tk]
    m=[]; 
    for _ in range(20000):
        pick=rng.integers(0,len(tk),len(tk)); sel=np.concatenate([idx[i] for i in pick]); m.append(d[sel].mean())
    return d.mean(),np.percentile(m,2.5),np.percentile(m,97.5)
L=['# census','']
L.append(f'cells {len(cells)}; C ok {sum(Cc[c] for c in cells)}; failures {sum(1 for c in cells if not R[c]["ok"])}; B ok {sum(B[c] for c in cells)}')
fl=[c for c in cells if not R[c]['ok']]
L.append(f'failures with a stable completed placement (any goal): {sum(R[c]["stable"] is not None for c in fl)}; of them predicate stays true to end: {sum(R[c]["stable"] is not None and R[c]["pred_stays_true"] for c in fl)}')
for mode in ('any','direct','strict'):
    E=[c for c in cells if elig(R[c],mode)]
    L+=['',f'## f ({mode}): {len(E)}  tasks {sorted(set(task[c] for c in E))} ({len(set(task[c] for c in E))} of 10)','cells: '+', '.join(f'{c}(t{task[c]},B={B[c]})' for c in E)]
    H={c:max(B[c],Cc[c]) for c in cells}
    dA=[(1-H[c]) if c in E else 0 for c in cells]            # V=1 on f, V=H elsewhere
    dB=[((1-H[c]) if c in E else (Cc[c]-H[c])) for c in cells] # V=1 on f, V=C elsewhere (literal)
    for nm,d in (('V=1 on f, V=H elsewhere',dA),('V=1 on f, V=C elsewhere (literal)',dB)):
        m,lo,hi=boot(d); L.append(f'- optimistic V-H, {nm}: mean {100*m:+.2f} pp, 95% task-cluster bootstrap [{100*lo:+.2f}, {100*hi:+.2f}] (20k, seed 20261201)')
L+=['','## failures by task (C), stable-placement status']
tb=collections.defaultdict(lambda: collections.Counter())
for c in fl:
    r=R[c]; k='no stable placement' if r['stable'] is None else ('placement not kept' if not r['pred_stays_true'] else ('direct contact' if r['exposed_direct'] else ('indirect contact only' if r['exposed_any'] else 'ELIGIBLE (contact-free)')))
    tb[task[c]][k]+=1
for t in sorted(tb): L.append(f'- task {t}: '+', '.join(f'{k} {v}' for k,v in tb[t].items())+f'  (cells {sum(1 for c in cells if task[c]==t)}, C ok {sum(Cc[c] for c in cells if task[c]==t)})')
L+=['','## failures by family x status (family from E-0032 outputs)']
fb=collections.defaultdict(collections.Counter)
for c in fl:
    r=R[c]; k='none' if r['stable'] is None else ('kept' if r['pred_stays_true'] else 'lost'); fb[fam[c]][k+('+elig' if elig(r,'strict') else '')]+=1
for k in sorted(fb): L.append(f'- {k}: '+', '.join(f'{a} {b}' for a,b in fb[k].items()))
L+=['','## stable-placement goal per task (first stable goal in failures)']
g=collections.defaultdict(collections.Counter)
for c in fl:
    if R[c]['stable']: g[task[c]][R[c]['stable']['goal'].split(' ')[0]+' '+R[c]['stable']['obj']]+=1
for t in sorted(g): L.append(f'- task {t}: {dict(g[t])}')
open(sys.argv[2],'w').write('\n'.join(L)); print('\n'.join(L))
