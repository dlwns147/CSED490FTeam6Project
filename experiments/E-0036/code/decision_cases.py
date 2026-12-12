#!/usr/bin/env python3
"""Known-answer contrast + decision cases for analyze.decide (the function that authorizes the post-run action). Writes results/smoke/cases.json"""
import sys, json; sys.path.insert(0,'code'); import analyze as A, numpy as np
def mk(fam,task,init,arm,v): return dict(metric='m',group=arm,unit=f'{fam}_t{task}_i{init}',value=float(v),by=dict(task=str(task),init=str(init),family=fam))
def grid(f3_e,f3_r,st_e,st_r,drop=None,rng=None):
    """f3_e/f3_r: success prob per arm by deterministic pattern; units 10 tasks x 20 (F3), 10 x 10 (static)"""
    U=[]
    for t in range(10):
        for i in range(20):
            for arm,p in (('E8',f3_e),('RC',f3_r)): U.append(mk('F3',t,i,arm,(i/20.0)<p))
        for i in range(10):
            for arm,p in (('E8',st_e),('RC',st_r)): U.append(mk('static',t,i,arm,(i/10.0)<p))
    if drop: U=[u for u in U if not drop(u)]
    return U
cases=[('known-answer: E8 0.50 -> RC 0.65 (+0.15), static equal','WIN',grid(.5,.65,.9,.9)),
       ('KILL: RC = E8 (diff 0, hi<0.10)','KILL',grid(.5,.5,.9,.9)),
       ('diff +0.10 point but lo<=0 (patterned: 10 tasks identical +0.10 gives lo=0.10 -> would WIN; use noisy task effects below)',None,None),
       ('WIN blocked by static drop (RC static 0.5 vs 0.9)','INCONCLUSIVE',grid(.5,.65,.9,.5)),
       ('missing RC arm (F3 RC absent)','INCOMPLETE',grid(.5,.65,.9,.9,drop=lambda u:u['group']=='RC' and u['by']['family']=='F3')),
       ('partial arm (RC task 9 absent)','INCOMPLETE',grid(.5,.65,.9,.9,drop=lambda u:u['group']=='RC' and u['by']['task']=='9')),
       ('static arm missing','INCOMPLETE',grid(.5,.65,.9,.9,drop=lambda u:u['by']['family']=='static'))]
# noisy-task case: task effects +0.30 on 3 tasks, -0.05 on 7 -> mean ~ +0.055 <0.10 and wide CI -> INCONCLUSIVE or KILL by bounds
U=[]
for t in range(10):
    for i in range(20):
        U.append(mk('F3',t,i,'E8',i<10)); U.append(mk('F3',t,i,'RC',i<(16 if t<3 else 9)))
    for i in range(10): U+= [mk('static',t,i,'E8',1),mk('static',t,i,'RC',1)]
cases[2]=('task-heterogeneous gain (+0.30 on 3 tasks, -0.05 on 7): point +0.055, CI straddles 0.10','INCONCLUSIVE',U)
res=[]
for name,exp,U in cases:
    o=A.decide(U); res.append(dict(case=name,expected=exp,actual=o['decision'],ok=o['decision']==exp,F3={k:o['F3'][k] for k in ('n_pairs','diff','lo','hi')} if o['F3'] else None,static={k:o['static'][k] for k in ('n_pairs','diff','lo','hi')} if o['static'] else None))
    print(('PASS' if res[-1]['ok'] else 'FAIL'),name,'->',o['decision'],res[-1]['F3'],res[-1]['static'])
json.dump(res,open('results/smoke/cases.json','w'),indent=1); sys.exit(0 if all(r['ok'] for r in res) else 1)
