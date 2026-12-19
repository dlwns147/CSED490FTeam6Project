# E-0059 analyzer, p8 version: the 14-second score (success flag first true at tick <= 280; a tick is 50 ms of robot time, holds and waits for an answer count, the 10 settling waits inside env.reset do not) decides;
# the 280-action score (R3 of analyze_e0059.py) is reported beside it with its own intervals. Same registered estimator for both (two cluster bootstraps, 20,000 draws each, PCG64 seed 20261201, a fresh generator per score), same validation.
# Row fields used: cell, arm, ok, t_ok (tick of the first success flag; harness p8 'p8.t_first_success'), acts, acts_at_success, hold_terminal, abort, cells_sha, start_sha; optional env_step_at_success + waits_before (env steps before tick 1 that were counted as steps; must be 0), cap_reached.
# usage: analyze_e0059_p8.py ROWS.jsonl [--cells ... --list panel210 --out ... --per_unit ...]
import sys,json,hashlib,numpy as np; sys.path.insert(0,'experiments/E-0059/code'); import analyze_e0059 as A
TICK_CAP=280; Refused=A.Refused
def score14(row):
    """1 when the success flag was first true at tick 1..280 (tick = executed action or hold, counted from the first observation after reset); the episode must have run to its end (success, or 280 actions); an aborted or unlabelled row is refused."""
    if row.get('abort') or row.get('aborted') or row.get('ok') is None or row.get('acts') is None: raise Refused('unscorable row (abort or missing ok / acts)')
    ok=bool(row['ok']); acts=int(row['acts']); t=row.get('t_ok')
    if acts>A.CAP: raise Refused(f'{acts} executed actions: the 281st action must not run')
    if row.get('waits_before'): raise Refused(f'{row["waits_before"]} settling steps counted as ticks')
    if row.get('env_step_at_success') is not None and ok and t is not None and row['env_step_at_success']!=t: raise Refused(f'tick of success {t} differs from the env step {row["env_step_at_success"]} (a wait counted as a tick?)')
    if not ok: 
        if t is not None: raise Refused('failure with a success tick')
        if acts<A.CAP: raise Refused(f'episode ended after {acts} actions without success and without reaching the cap')
        return 0,dict(t_ok=None,acts=acts)
    if t is None or t<1: raise Refused('success without a tick (reset or missing t_ok)')
    return (1 if t<=TICK_CAP else 0),dict(t_ok=int(t),acts=acts,hold_terminal=bool(row.get('hold_terminal',False)))
def _panel(rows,cells,cells_sha,start_manifest,draws,scorer):
    seen=A.validate(rows,cells,cells_sha,start_manifest); fam={(c['task'],c['init']):c['family'] for c in cells}; base={(c['task'],c['init']):c['base'] for c in cells}; keys=sorted(fam); d=[];n=[];late=0
    for k in keys:
        so,io=scorer(seen[(k,'ours')]); sr,ir=scorer(seen[(k,'rival')]); d.append(so-sr); n.append((so,sr))
    d=np.array(d,float); res=A.intervals(d,[base[k] for k in keys],[fam[k] for k in keys],draws)
    fm=[100*float(np.mean([d[i] for i,k in enumerate(keys) if fam[k]==f])) for f in sorted(set(fam.values()))]
    res.update(n_cells=len(keys),ours=int(sum(a for a,b in n)),rival=int(sum(b for a,b in n)),only_ours=int(sum(a>b for a,b in n)),only_rival=int(sum(a<b for a,b in n)),point_cell_mean=100*float(d.mean()),equal_family_estimate=res['estimate_family'],family_lead_points=fm,
        balanced=bool(len({sum(fam[k]==f for k in keys) for f in set(fam.values())})==1 and len({sum(base[k]==b for k in keys) for b in set(base.values())})==1)); return res
def analyze_both(rows,cells,cells_sha=None,start_manifest=None,draws=A.DRAWS):
    r14=_panel(rows,cells,cells_sha,start_manifest,draws,score14); r280=_panel(rows,cells,cells_sha,start_manifest,draws,A.score_episode); return r14,r280
def verdict(rows,cells,cells_sha=None,start_manifest=None,stage='S4',complete=True,audited=True,over_cap=False,draws=A.DRAWS):
    """the 14-second score alone decides (A.decide on its intervals); the 280-action score is reported under 'score280' and never changes the action"""
    try: r14,r280=analyze_both(rows,cells,cells_sha,start_manifest,draws)
    except Refused as e: return dict(stage=stage,status='invalid',action='invalid confirmation: replan; publish diagnostics with their audit status',reason=str(e),accept_d1=0,confirmed_nonpositive=0)
    if not complete or over_cap or not audited: return dict(stage=stage,status='invalid',action='invalid confirmation: replan',reason=f'complete={complete} over_cap={over_cap} audited={audited}',result=r14,score280=r280,accept_d1=0,confirmed_nonpositive=0)
    return dict(stage=stage,deciding_score='14 s (success flag first true at tick <= 280)',result=r14,score280=r280,score280_decides=False,**A.decide(r14))
def write(v,out,per_unit): A.write(v,out,per_unit)
if __name__=='__main__':
    import argparse; ap=argparse.ArgumentParser(); ap.add_argument('rows'); ap.add_argument('--cells',default='experiments/E-0059/results/cells_d1.json'); ap.add_argument('--list',default='panel210'); ap.add_argument('--out',default='experiments/E-0059/results/verdict_record.json')
    ap.add_argument('--per_unit',default='experiments/E-0059/results/per_unit.jsonl'); ap.add_argument('--manifest',default=None); X=ap.parse_args()
    sha=hashlib.sha256(open(X.cells,'rb').read()).hexdigest(); assert sha==A.CELLS_SHA,('cells file changed',sha)
    cells=json.load(open(X.cells))[X.list]; rows=[json.loads(l) for l in open(X.rows)]; man=json.load(open(X.manifest)) if X.manifest else None
    v=verdict(rows,cells,sha,man); write(v,X.out,X.per_unit); print(json.dumps({k:v[k] for k in v if k not in('result','score280')}),v.get('result'),v.get('score280'))
