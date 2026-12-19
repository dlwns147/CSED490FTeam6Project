# E-0059 p8 part 3: tests of analyze_e0059_p8.py (run from the project root). Old tests: test_analyze_e0059.py (must still pass).
import sys,json,hashlib,numpy as np; sys.path.insert(0,'experiments/E-0059/code'); import analyze_e0059 as A, analyze_e0059_p8 as B
CF='experiments/E-0059/results/cells_d1.json'; sha=hashlib.sha256(open(CF,'rb').read()).hexdigest(); assert sha==A.CELLS_SHA
cells=json.load(open(CF))['panel210']; T=[]
def check(name,cond,detail=''): T.append((name,bool(cond),detail)); print(('PASS ' if cond else 'FAIL '),name,str(detail)[:230])
def row(ok=True,t=100,acts=None,**k): return dict(ok=ok,t_ok=(t if ok else None),acts=(acts if acts is not None else (min(t,280) if ok else 280)),hold_terminal=k.pop('hold',False),**k)
def sc(r):
    try: return B.score14(r)[0]
    except A.Refused as e: return 'refused: '+str(e)
# boundary fixtures
check('success at tick 279 scores 1',sc(row(t=279,acts=279))==1); check('success at tick 280 scores 1',sc(row(t=280,acts=280))==1)
check('success at tick 281 scores 0 in the 14 s score (and 1 in the 280-action score)',sc(row(t=281,acts=200))==0 and A.score_episode(dict(ok=True,acts=200,acts_at_success=200))[0]==1)
check('success during a hold (tick 250, 180 actions) counts at its tick',sc(row(t=250,acts=180,hold=True))==1 and B.score14(row(t=250,acts=180,hold=True))[1]['hold_terminal'])
check('success during a hold at tick 281 scores 0',sc(row(t=281,acts=190,hold=True))==0)
check('late answer: 279th action but tick 330 (holds waiting): 14 s 0, 280-action 1',sc(row(t=330,acts=279))==0 and A.score_episode(dict(ok=True,acts=279,acts_at_success=279))[0]==1)
check('failure at the 280-action cap scores 0',sc(row(ok=False,acts=280))==0)
check('waits after reset not counted: a row whose env step at success is 10 more than its tick is refused',str(sc(row(t=270,acts=270,env_step_at_success=280))).startswith('refused'))
check('waits after reset not counted: env step equal to the tick is accepted',sc(row(t=270,acts=270,env_step_at_success=270))==1)
check('waits counted as steps before tick 1 are refused',str(sc(row(t=100,acts=100,waits_before=10))).startswith('refused'))
check('aborted episode refused',str(sc(row(ok=False,acts=40,aborted=True))).startswith('refused') and str(sc(row(ok=False,acts=40,abort=True))).startswith('refused'))
check('episode that ended early without success and without the cap refused',str(sc(row(ok=False,acts=100))).startswith('refused'))
check('281st action refused',str(sc(row(t=200,acts=281))).startswith('refused'))
check('success without a tick refused',str(sc(dict(ok=True,acts=50,t_ok=None))).startswith('refused'))
# panel tests
def mk(o,r,cs=sha):
    rows=[]
    for c in cells:
        for arm,v in (('ours',o(c)),('rival',r(c))): rows.append(dict(cell=[c['task'],c['init']],arm=arm,cells_sha=cs,start_sha=f'{c["task"]}:{c["init"]}',acts_at_success=100 if v[0] else None,**row(ok=v[0],t=v[1],acts=(100 if v[0] else 280))))
    return rows
rows=mk(lambda c:(True,100),lambda c:(True,400))   # rival solves everything but late: 14 s says +100, 280-action says 0
v=B.verdict(rows,cells,sha); r14,r280=v['result'],v['score280']
check('rival always late: 14 s estimate +100 and win; 280-action estimate 0 and not a win',r14['estimate_family']==100 and v['accept_d1']==1 and r280['estimate_family']==0,f"{v['status']} {r280['estimate_family']}")
check('the 280-action score never decides: with a 280-action loss and a 14 s win the action is still accept',v['score280_decides']==False)
rows2=mk(lambda c:(True,300),lambda c:(True,100)); v2=B.verdict(rows2,cells,sha)
check('ours late, rival fast: 14 s says -100 (confirmed nonpositive), 280-action says 0',v2['confirmed_nonpositive']==1 and v2['score280']['estimate_family']==0,v2['status'])
v3=B.verdict(mk(lambda c:(True,100),lambda c:(True,100)),cells,sha); check('identical arms: confirmed nonpositive tie, both scores 0',v3['result']['estimate_family']==0 and v3['score280']['estimate_family']==0 and v3['status']=='confirmed_nonpositive')
check('a missing cell makes the whole verdict invalid',B.verdict(rows[:-1],cells,sha)['status']=='invalid')
bad=[dict(x) for x in rows]; bad[3]['aborted']=True; check('one aborted row makes the verdict invalid (no accept, no kill)',B.verdict(bad,cells,sha)['status']=='invalid' and B.verdict(bad,cells,sha)['accept_d1']==0)
check('incomplete / unaudited -> invalid',B.verdict(rows,cells,sha,complete=False)['status']=='invalid' and B.verdict(rows,cells,sha,audited=False)['status']=='invalid')
# archive: the archived 210-cell pair through the analyzer (cells = archived cells at init 0, family and base from universe.json)
P='experiments/E-0059/results/probes/'; d=json.load(open(P+'inputs/p3_ext_g359_g379.json')); U={x['task']:x for x in json.load(open(P+'inputs/universe.json'))['V']}
acells=[dict(task=x['task'],init=0,family=U[x['task']]['family'],base=U[x['task']]['base']) for x in d.values() if x['run']=='g379']
arows=[]
for x in d.values():
    arm='ours' if x['run']=='g379' else 'rival'; arows.append(dict(cell=[x['task'],0],arm=arm,ok=bool(x['ok']),t_ok=x['t_ok'],acts=x['acts'],acts_at_success=x['acts'] if x['ok'] else None,hold_terminal=bool(x['ok'] and x['holds']>0 and False),start_sha=str(x['task'])))
a14,a280=B.analyze_both(arows,acells,None,None)
check('archive: 14 s counts 187 vs 14 (only ours 173, only rival 0)',(a14['ours'],a14['rival'],a14['only_ours'],a14['only_rival'])==(187,14,173,0),(a14['ours'],a14['rival'],a14['only_ours'],a14['only_rival']))
check('archive: 280-action score counts 187 vs 166',(a280['ours'],a280['rival'])==(187,166),(a280['ours'],a280['rival']))
reg14=a14; p2=A.intervals(np.array([ (1 if (x['ok'] and x['t_ok']<=280) else 0) for x in d.values() if x['run']=='g379'],float)-np.array([ (1 if (y['ok'] and y['t_ok']<=280) else 0) for y in d.values() if y['run']=='g359'],float),[c['base'] for c in acells],[c['family'] for c in acells],mode='p2') if False else None
# equal-family estimate beside the cell-weighted one on the archive
out=dict(archive_14s={k:a14[k] for k in a14},archive_280={k:a280[k] for k in a280},archive_note='registered estimator on the unbalanced archived panel (families of 29..31 cells); equal_family_estimate = estimate_family; point_cell_mean = cell-weighted')
for nm,r in (('14 s',a14),('280 actions',a280)): print(f"archive {nm}: ours {r['ours']} rival {r['rival']} cell-weighted {r['point_cell_mean']:.2f} equal-family {r['estimate_family']:.2f} equal-base {r['estimate_base']:.2f} base-task {r['base_task']} family {r['family']}")
json.dump(dict(tests=[dict(name=n,ok=o,detail=str(d_)) for n,o,d_ in T],archive=out),open(P+'p8/analyzer_tests.json','w'),indent=1)
print('all pass' if all(o for _,o,_ in T) else 'SOME FAIL: '+str([n for n,o,_ in T if not o]))
