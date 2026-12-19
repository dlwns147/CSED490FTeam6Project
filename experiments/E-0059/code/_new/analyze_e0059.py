# E-0059 analyzer (p7 version): the prereg's scorer (R3), the one-stage paired cluster bootstrap and the S4 decision table.
# Rule: score_episode -> 0/1 per (cell, arm); d = ours - rival per cell; two bootstraps (10 base-task clusters, 7 family clusters), each draw = original number of clusters resampled with replacement,
# all paired cells of a sampled cluster kept with multiplicity, statistic = mean of the sampled clusters' means (equal cluster weight); 20,000 draws per axis, one NumPy PCG64 generator seeded 20261201,
# base-task draws first then family draws, labels in lexical order, linear 2.5 / 97.5 percentiles. Win: both lower bounds > 0. Confirmed nonpositive: estimate <= 0 and both upper bounds <= 0.
# usage: analyze_e0059.py ROWS.jsonl [--cells results/cells_d1.json --list panel210 --out results/verdict_record.json]   (ROWS: one line per cell and arm: {cell:[task,init], arm, ok, acts, ..., cells_sha, start_sha})
import json,sys,hashlib,numpy as np
SEED=20261201; DRAWS=20000; CAP=280; CELLS_SHA='ef4c52a99a5aa1d5763738adacd7e7587d30164108bea5a2f28c18229536eb7f'; ARMS=('ours','rival')
class Refused(Exception): pass
def score_episode(row):
    """R3: 1 when the native success flag is true after an executed policy action numbered 1..280; hold ticks and reset waits do not count as actions. Returns (score, info).
    row: ok (success flag seen), acts (executed actions at the end), acts_at_success (executed actions when the flag first became true; needs 'ok'), hold_terminal (flag first true on a hold tick)."""
    if row.get('abort') or row.get('ok') is None or row.get('acts') is None: raise Refused('unscorable row (abort or missing ok / acts)')
    ok=bool(row['ok']); acts=int(row['acts']); a_s=row.get('acts_at_success',acts if ok else None)
    if acts>CAP: raise Refused(f'{acts} executed actions: the 281st action must not run')
    if ok and (a_s is None or a_s<1): raise Refused('success without an executed action (reset or hold success)')
    s=1 if (ok and 1<=int(a_s)<=CAP) else 0
    return s,dict(hold_terminal=bool(row.get('hold_terminal',False)),acts=acts,acts_at_success=a_s)
def boot(d,cluster,rng,draws=DRAWS):
    """d: per-cell differences (array), cluster: label per cell. One-stage bootstrap of the clusters (lexical order); mean of sampled cluster means."""
    labs=sorted(set(cluster)); cl=np.asarray(cluster); m=np.array([d[cl==k].mean() for k in labs]); K=len(labs)
    idx=rng.integers(0,K,size=(draws,K)); est=m[idx].mean(1); return est,float(m.mean())
def cluster_means_estimate(d,cluster):
    labs=sorted(set(cluster)); cl=np.asarray(cluster); return float(np.mean([d[cl==k].mean() for k in labs]))
def boot_ratio(d,cluster,rng,draws=DRAWS):
    """p2's estimator for unbalanced panels (cells weighted: sum of the sampled clusters' differences / their cells); equal to boot() when all clusters have the same size"""
    labs=sorted(set(cluster)); cl=np.asarray(cluster); s=np.array([d[cl==k].sum() for k in labs]); n=np.array([(cl==k).sum() for k in labs]); idx=rng.integers(0,len(labs),size=(draws,len(labs)))
    return s[idx].sum(1)/n[idx].sum(1),float(d.mean())
def intervals(d,base,fam,draws=DRAWS,mode='registered'):
    if mode=='registered':
        rng=np.random.Generator(np.random.PCG64(SEED))     # one generator, base-task draws first, then family draws
        eb,pb=boot(d,base,rng,draws); ef,pf=boot(d,fam,rng,draws)
    else:  # 'p2': p2's archived-panel check: ratio estimator, a fresh generator (same seed) per axis
        eb,pb=boot_ratio(d,base,np.random.Generator(np.random.PCG64(SEED)),draws); ef,pf=boot_ratio(d,fam,np.random.Generator(np.random.PCG64(SEED)),draws)
    q=lambda e:[float(x) for x in np.percentile(e,[2.5,97.5])]
    return dict(estimate_base=100*pb,estimate_family=100*pf,base_task=[100*x for x in q(eb)],family=[100*x for x in q(ef)])
def validate(rows,cells,cells_sha=None,start_manifest=None,list_name='panel210'):
    """refuse: missing cell, doubled cell, unknown cell, a row that carries another cells file hash, an arm start that differs from the manifest or between arms"""
    want={(c['task'],c['init']) for c in cells}; seen={}
    for r in rows:
        k=(tuple(r['cell']),r['arm'])
        if r['arm'] not in ARMS: raise Refused(f'unknown arm {r["arm"]}')
        if k in seen: raise Refused(f'doubled cell {k}')
        if cells_sha and r.get('cells_sha')!=cells_sha: raise Refused(f'wrong hash on {k}: cells_sha {r.get("cells_sha")}')
        seen[k]=r
    for a in ARMS:
        have={k[0] for k in seen if k[1]==a}
        if have-want: raise Refused(f'cells of {a} outside the list: {sorted(have-want)[:3]}')
        if want-have: raise Refused(f'missing cells of {a}: {len(want-have)} e.g. {sorted(want-have)[:3]}')
    if start_manifest is not None:
        for (c,a),r in seen.items():
            if r.get('start_sha')!=start_manifest[f'{c[0]}:{c[1]}']: raise Refused(f'start hash of {a} on {c} differs from the manifest')
    for c in want:
        if seen[(c,'ours')].get('start_sha')!=seen[(c,'rival')].get('start_sha'): raise Refused(f'starts differ between arms on {c}')
    return seen
def analyze_panel(rows,cells,cells_sha=None,start_manifest=None,draws=DRAWS):
    seen=validate(rows,cells,cells_sha,start_manifest); fam={(c['task'],c['init']):c['family'] for c in cells}; base={(c['task'],c['init']):c['base'] for c in cells}
    keys=sorted(fam); d=[];info=[]
    for k in keys:
        so,io=score_episode(seen[(k,'ours')]); sr,ir=score_episode(seen[(k,'rival')]); d.append(so-sr); info.append((k,so,sr,io['hold_terminal'] or ir['hold_terminal']))
    d=np.array(d,float); res=intervals(d,[base[k] for k in keys],[fam[k] for k in keys],draws)
    res.update(n_cells=len(keys),ours=int(sum(i[1] for i in info)),rival=int(sum(i[2] for i in info)),only_ours=int(sum(i[1]>i[2] for i in info)),only_rival=int(sum(i[1]<i[2] for i in info)),hold_terminal=int(sum(i[3] for i in info)),
        point_cell_mean=100*float(d.mean()),balanced=bool(len({sum(fam[k]==f for k in keys) for f in set(fam.values())})==1 and len({sum(base[k]==b for k in keys) for b in set(base.values())})==1))
    return res
def decide(res):
    """S4 rows of the decision table (valid, complete, audited panel)"""
    est=res['estimate_family']; lo=min(res['base_task'][0],res['family'][0]); hi=max(res['base_task'][1],res['family'][1])
    if res['base_task'][0]>0 and res['family'][0]>0: return dict(status='win',action='accept D1 for the registered scope and stop',accept_d1=1,confirmed_nonpositive=0)
    if est>0: return dict(status='positive_inconclusive',action='HOLD the superiority claim; report the estimate and both intervals; replan',accept_d1=0,confirmed_nonpositive=0)
    if res['base_task'][1]<=0 and res['family'][1]<=0: return dict(status='confirmed_nonpositive',action='record the confirmed nonpositive result; replan',accept_d1=0,confirmed_nonpositive=1)
    return dict(status='nonpositive_uncertain',action='HOLD for uncertainty; report the tie or loss as estimated; replan',accept_d1=0,confirmed_nonpositive=0)
def verdict(rows,cells,cells_sha=None,start_manifest=None,stage='S4',complete=True,audited=True,over_cap=False,draws=DRAWS):
    try: res=analyze_panel(rows,cells,cells_sha,start_manifest,draws)
    except Refused as e: return dict(stage=stage,status='invalid',action='invalid confirmation: replan; publish diagnostics with their audit status',reason=str(e),accept_d1=0,confirmed_nonpositive=0)
    if not complete or over_cap or not audited: return dict(stage=stage,status='invalid',action='invalid confirmation: replan',reason=f'complete={complete} over_cap={over_cap} audited={audited}',result=res,accept_d1=0,confirmed_nonpositive=0)
    return dict(stage=stage,result=res,**decide(res))
def write(v,out,per_unit):
    json.dump(v,open(out,'w'),indent=1)
    with open(per_unit,'w') as f:
        for m in ('accept_d1','confirmed_nonpositive'): f.write(json.dumps(dict(metric=m,group='board',unit='rule',value=v[m]))+'\n')
if __name__=='__main__':
    import argparse; ap=argparse.ArgumentParser(); ap.add_argument('rows'); ap.add_argument('--cells',default='experiments/E-0059/results/cells_d1.json'); ap.add_argument('--list',default='panel210'); ap.add_argument('--out',default='experiments/E-0059/results/verdict_record.json')
    ap.add_argument('--per_unit',default='experiments/E-0059/results/per_unit.jsonl'); ap.add_argument('--manifest',default=None); A=ap.parse_args()
    sha=hashlib.sha256(open(A.cells,'rb').read()).hexdigest(); assert sha==CELLS_SHA,('cells file changed',sha)
    cells=json.load(open(A.cells))[A.list]; rows=[json.loads(l) for l in open(A.rows)]; man=json.load(open(A.manifest)) if A.manifest else None
    v=verdict(rows,cells,sha,man); write(v,A.out,A.per_unit); print(json.dumps({k:v[k] for k in v if k!='result'}),v.get('result'))
