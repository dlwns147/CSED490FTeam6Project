"""E-0046 paired scorer (prereg Scorer / Test / Actions). score(rows) -> dict.
rows: [{"arm":"joint"|"product","cell":int,"task":int,"ok":bool,"ran_on":{...}}]; validation failures raise ScoreInvalid.
Delta = joint - product completion; test = percentile paired task-cluster bootstrap (resample tasks with replacement, ratio of summed paired differences to summed cell counts), 20000 draws, seed 20261201."""
import numpy as np
RUNTIME_KEYS=('device','cuda','torch','py','mujoco')
class ScoreInvalid(Exception): pass
def pairs(rows,expected_cells=None):
    by={}
    for r in rows:
        if r['arm'] not in ('joint','product'): raise ScoreInvalid(f"bad arm {r['arm']}")
        if not isinstance(r['ok'],bool): raise ScoreInvalid(f"non-binary outcome cell {r['cell']}")
        k=(r['cell'],r['arm'])
        if k in by: raise ScoreInvalid(f"duplicate row {k}")
        by[k]=r
    cells=sorted({c for c,_ in by})
    if expected_cells is not None and set(cells)!=set(expected_cells): raise ScoreInvalid(f"cell set differs from manifest: missing {sorted(set(expected_cells)-set(cells))} extra {sorted(set(cells)-set(expected_cells))}")
    out=[]
    for c in cells:
        if (c,'joint') not in by or (c,'product') not in by: raise ScoreInvalid(f"missing pair for cell {c}")
        j,p=by[(c,'joint')],by[(c,'product')]
        if j['task']!=p['task']: raise ScoreInvalid(f"task mismatch cell {c}")
        for k in RUNTIME_KEYS:
            if j.get('ran_on',{}).get(k)!=p.get('ran_on',{}).get(k) or k not in j.get('ran_on',{}): raise ScoreInvalid(f"runtime mismatch cell {c} field {k}")
        out.append((c,j['task'],int(j['ok']),int(p['ok'])))
    return out
def action(L,U):
    if L>=0.15: return 'WIN'
    if U<0: return 'KILL'
    if 0<=U<0.15: return 'EXCLUDE_LARGE'
    return 'INCONCLUSIVE'
def score(rows,expected_cells=None,draws=20000,seed=20261201):
    P=pairs(rows,expected_cells); tasks=sorted({t for _,t,_,_ in P}); d={t:np.array([j-p for _,tt,j,p in P if tt==t]) for t in tasks}
    s=np.array([d[t].sum() for t in tasks],float); n=np.array([len(d[t]) for t in tasks],float); rng=np.random.RandomState(seed)
    idx=rng.randint(0,len(tasks),(draws,len(tasks))); b=s[idx].sum(1)/n[idx].sum(1); L,U=float(np.quantile(b,0.025)),float(np.quantile(b,0.975))
    D=sum(len(v) for v in d.values()); delta=float(s.sum()/n.sum())
    return dict(n_cells=len(P),n_tasks=len(tasks),delta=delta,L=L,U=U,joint_only=sum(1 for _,_,j,p in P if j>p),product_only=sum(1 for _,_,j,p in P if p>j),both=sum(1 for _,_,j,p in P if j and p),neither=sum(1 for _,_,j,p in P if not j and not p),action=action(L,U))
