# E-0059 p7 part 7: tests of analyze_e0059.py. run from the project root: python3 experiments/E-0059/code/test_analyze_e0059.py
import sys,json,hashlib,numpy as np; sys.path.insert(0,'experiments/E-0059/code'); import analyze_e0059 as A
CF='experiments/E-0059/results/cells_d1.json'; sha=hashlib.sha256(open(CF,'rb').read()).hexdigest(); assert sha==A.CELLS_SHA
cells=json.load(open(CF))['panel210']; out=[]
def mk(o,r,cs=sha):
    rows=[]
    for c in cells:
        for arm,v in (('ours',o(c)),('rival',r(c))):
            rows.append(dict(cell=[c['task'],c['init']],arm=arm,ok=bool(v),acts=100 if v else 280,acts_at_success=100 if v else None,cells_sha=cs,start_sha=f'{c["task"]}:{c["init"]}'))
    return rows
def refused(rows,**kw):
    try: A.analyze_panel(rows,cells,**kw); return None
    except A.Refused as e: return str(e)
T=[]
def check(name,cond,detail=''): T.append((name,bool(cond),detail)); print(('PASS ' if cond else 'FAIL '),name,detail)
# 1 identical arms
rng=np.random.default_rng(1); b={(c['task'],c['init']):rng.random()<0.8 for c in cells}
r=A.analyze_panel(mk(lambda c:b[(c['task'],c['init'])],lambda c:b[(c['task'],c['init'])]),cells,sha); check('identical arms: estimates and bounds 0',r['estimate_family']==0 and r['estimate_base']==0 and r['base_task']==[0,0] and r['family']==[0,0],str({k:r[k] for k in ('estimate_family','base_task','family')}))
v=A.decide(r); check('identical arms: decision is a nonpositive tie with both upper bounds <= 0 (confirmed nonpositive by the table)',v['status']=='confirmed_nonpositive' and v['accept_d1']==0,v['status'])
# 2 ours always right, rival always wrong
r=A.analyze_panel(mk(lambda c:1,lambda c:0),cells,sha); check('ours always right, rival always wrong: +100 and both bounds +100',r['estimate_family']==100 and r['base_task']==[100,100] and r['family']==[100,100],str({k:r[k] for k in ('estimate_family','base_task','family')}))
check('... decision win',A.decide(r)['accept_d1']==1)
r=A.analyze_panel(mk(lambda c:0,lambda c:1),cells,sha); check('ours always wrong, rival always right: -100, nonpositive confirmed',r['estimate_family']==-100 and A.decide(r)['confirmed_nonpositive']==1)
# 3 refusals
rows=mk(lambda c:1,lambda c:0)
check('missing cell refused',refused(rows[:-1],cells_sha=sha) is not None and 'missing' in refused(rows[:-1],cells_sha=sha),refused(rows[:-1],cells_sha=sha))
check('doubled cell refused',refused(rows+[rows[5]],cells_sha=sha) is not None and 'doubled' in refused(rows+[rows[5]],cells_sha=sha),refused(rows+[rows[5]],cells_sha=sha))
bad=[dict(x) for x in rows]; bad[7]['cells_sha']='0'*64
check('wrong hash refused',refused(bad,cells_sha=sha) is not None and 'wrong hash' in refused(bad,cells_sha=sha),refused(bad,cells_sha=sha))
bad=[dict(x) for x in rows]; bad[7]['start_sha']='x'
check('starts differing between arms refused',refused(bad,cells_sha=sha) is not None,refused(bad,cells_sha=sha))
man={f'{c["task"]}:{c["init"]}':f'{c["task"]}:{c["init"]}' for c in cells}; man2=dict(man); man2['%d:%d'%(cells[0]['task'],cells[0]['init'])]='other'
check('start differing from the manifest refused',refused(rows,cells_sha=sha,start_manifest=man2) is not None and refused(rows,cells_sha=sha,start_manifest=man) is None)
v=A.verdict(rows[:-1],cells,sha); check('verdict of a refused panel is invalid, no accept, no kill',v['status']=='invalid' and v['accept_d1']==0 and v['confirmed_nonpositive']==0)
# 4 scorer boundary
sc=lambda **k:A.score_episode(dict(ok=True,acts=k.get('acts',280),acts_at_success=k.get('a'),**{x:y for x,y in k.items() if x not in('acts','a')}))[0]
check('success at action 279 scores 1',sc(a=279)==1); check('success at action 280 scores 1',sc(a=280)==1)
try: A.score_episode(dict(ok=True,acts=281,acts_at_success=281)); check('a 281st action refused',False)
except A.Refused: check('a 281st action refused',True)
check('cap failure scores 0',A.score_episode(dict(ok=False,acts=280))[0]==0)
check('hold-only terminal flag recorded separately and scored by its action count',A.score_episode(dict(ok=True,acts=150,acts_at_success=150,hold_terminal=True))[1]['hold_terminal'] is True)
try: A.score_episode(dict(ok=None,acts=3,abort=True)); check('abort refused',False)
except A.Refused: check('abort refused',True)
# 5 p2's archived 210 pairs
U={v['task']:v for v in json.load(open('experiments/E-0059/results/probes/inputs/universe.json'))['V']}
def load(f):
    d=json.load(open('experiments/E-0059/results/probes/inputs/'+f)); return {v['task']:int(bool(v['rows'][0]['ok'])) for v in d.values()}
PT=load('g379.json'); X=json.load(open('experiments/E-0059/results/probes/inputs/p2_ext_g359.json')); TV={v['task']:int(bool(v['row']['ok'])) for v in X.values() if v['run']=='g359'}
tasks=sorted(PT); assert tasks==sorted(TV) and len(tasks)==210
d=np.array([PT[t]-TV[t] for t in tasks],float); base=[U[t]['base'] for t in tasks]; fam=[U[t]['family'] for t in tasks]
# (a) the registered statistic (mean of the sampled cluster means)
reg=A.intervals(d,base,fam)
# (b) p2's ratio estimator (cells weighted), same seed, same draws per axis from one generator started fresh per axis (p2's code)
def p2ci(cl,B=20000):
    rng=np.random.default_rng(20261201); cl=np.array(cl); ks=sorted(set(cl)); s=np.array([d[cl==k].sum() for k in ks]); n=np.array([(cl==k).sum() for k in ks]); idx=rng.integers(0,len(ks),size=(B,len(ks))); est=s[idx].sum(1)/n[idx].sum(1)
    return [100*x for x in np.percentile(est,[2.5,97.5])]
p2b,p2f=p2ci(base),p2ci(fam)
print('registered rule on archived 210: point cell mean %.2f, equal-cluster-mean estimates base %.2f family %.2f, base-task'%(100*d.mean(),reg['estimate_base'],reg['estimate_family']),np.round(reg['base_task'],1),'family',np.round(reg['family'],1))
print("p2's ratio estimator: base-task",np.round(p2b,1),'family',np.round(p2f,1))
check("archived 210: cell-mean point +10.0",abs(100*d.mean()-10.0)<0.05,'%.3f'%(100*d.mean()))
check("archived 210: p2's estimator gives [3.8, 15.3] and [0.9, 20.2]",[round(x,1) for x in p2b]==[3.8,15.3] and [round(x,1) for x in p2f]==[0.9,20.2],str((np.round(p2b,2),np.round(p2f,2))))
p2m=A.intervals(d,base,fam,mode='p2')
check("archived 210: analyzer mode 'p2' (cells weighted, a generator per axis) gives +10.0 with [3.8, 15.3] and [0.9, 20.2]",abs(p2m['estimate_base']-10.0)<0.05 and [round(x,1) for x in p2m['base_task']]==[3.8,15.3] and [round(x,1) for x in p2m['family']]==[0.9,20.2],str((np.round(p2m['base_task'],2),np.round(p2m['family'],2))))
ok_reg=[round(x,1) for x in reg['base_task']]==[3.8,15.3] and [round(x,1) for x in reg['family']]==[0.9,20.2]
print('NOTE registered rule (mean of cluster means, one generator) on the unbalanced archived panel: base-task',np.round(reg['base_task'],2),'family',np.round(reg['family'],2),'estimates base %.2f family %.2f; reproduces p2 intervals: %s'%(reg['estimate_base'],reg['estimate_family'],ok_reg))
# balanced panel: the registered rule and the ratio estimator coincide in the estimate
bal=A.intervals(np.array([c['task']%3-1 for c in cells],float),[c['base'] for c in cells],[c['family'] for c in cells]); balr=A.intervals(np.array([c['task']%3-1 for c in cells],float),[c['base'] for c in cells],[c['family'] for c in cells],mode='p2')
check('balanced panel210: base-task and family point estimates identical and equal to the cell mean',abs(bal['estimate_base']-bal['estimate_family'])<1e-9 and abs(bal['estimate_base']-balr['estimate_base'])<1e-9)
reg['reproduces_p2_intervals']=bool(ok_reg); json.dump(dict(tests=[dict(name=n,ok=o,detail=d_) for n,o,d_ in T],registered_on_archived=reg,p2_ratio=dict(base_task=p2b,family=p2f),cell_mean=100*d.mean()),open('experiments/E-0059/results/probes/p7/analyzer_tests.json','w'),indent=1)
print('all pass' if all(o for _,o,_ in T) else 'SOME FAIL: '+str([n for n,o,_ in T if not o]))
