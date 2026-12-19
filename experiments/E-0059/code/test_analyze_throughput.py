# E-0059 p9 part 1: fixtures for analyze_e0059_throughput.py (run from the project root). Writes results/probes/p9/analyzer_tests.json.
import sys,json,hashlib,math,numpy as np; sys.path.insert(0,'experiments/E-0059/code'); import analyze_e0059 as A, analyze_e0059_throughput as T
CF='experiments/E-0059/results/cells_d1.json'; MF='experiments/E-0059/results/panel210_manifest.json'; sha=hashlib.sha256(open(CF,'rb').read()).hexdigest(); assert sha==A.CELLS_SHA
C=json.load(open(CF)); cells=[x for x in C['panel210'] if x['slot']==0]; R=[]
def check(name,cond,detail=''): R.append((name,bool(cond),detail)); print(('PASS ' if cond else 'FAIL '),name,str(detail)[:200])
FAMS=sorted({c['family'] for c in cells}); BASES=sorted({c['base'] for c in cells})
def r_(ok=True,t=100,te=None,acts=None,**k):
    return dict(ok=ok,t_ok=(t if ok else None),t_end=(te if te is not None else (t if ok else 282)),acts=(acts if acts is not None else (min(t,280) if ok else 280)),acts_at_success=(acts if acts is not None else min(t,280)) if ok else None,hold_terminal=k.pop('hold',False),**k)
def mk(f,cs=cells,csha=sha):
    rows=[]
    for c in cs:
        for arm in T.ARMS: rows.append(dict(cell=[c['task'],c['init']],arm=arm,cells_sha=csha,start_sha=f'{c["task"]}:{c["init"]}',**f(c,arm)))
    return rows
D=4000  # draws for the fixtures that only need the sign of a bound
# 1 identical arms
v=T.verdict(mk(lambda c,a:r_(True,100)),cells,sha,draws=D); res=v['result']
check('identical arms: ratio exactly 1, success difference 0, no win, no veto',res['ratio']==1 and res['success_diff_pp']==0 and v['status']!='win' and v[T.WINKEY]==0 and not v['veto'],(res['ratio'],v['status']))
check('identical arms: both ratio CIs are the point 1 (degenerate), upper <= 1 -> confirmed non-superiority (rule), not accept',res['ratio_ci']['base_task']==[1.0,1.0] and v['status']=='confirmed_nonsuperior' and v['reject_d1']==1,v['status'])
# 2 waits-only difference
x=r_(True,100); x['env_step_at_success']=110
try: T.score_row(x); ref=False
except A.Refused: ref=True
check('a row whose env step is the tick + 10 settling waits is refused',ref)
a=T.score_row(r_(True,100,env_step_at_success=100)); check('env step = tick accepted, charge 100*0.05 s',abs(a['minutes_fixed']-5/60)<1e-12)
v=T.verdict(mk(lambda c,ar:r_(True,100) if ar=='ours' else r_(True,110)),cells,sha,draws=D)
check('rival 10 ticks (0.5 s) slower on every cell: ratio exactly 1.1, not a refusal',abs(v['result']['ratio']-1.1)<1e-12,v['result']['ratio'])
# 3 fixed vs own-end failure charge
f=T.score_row(r_(False,te=1000)); check('cap failure charged 60 s (fixed) and 1000*0.05=50 s (own end)',abs(f['minutes_fixed']-1.0)<1e-12 and abs(f['minutes_own_end']-50/60)<1e-12,f)
f2=T.score_row(r_(False,te=282)); check('own-end charge of a 282-tick cap failure = 14.1 s while fixed stays 60 s',abs(f2['minutes_own_end']-14.1/60)<1e-12 and f2['minutes_fixed']==1.0)
rows=mk(lambda c,ar:r_(True,100) if ar=='ours' else (r_(True,200) if hash((c['task'],c['init']))%2==0 else r_(False,te=882)))
res=T.analyze_panel(rows,cells,sha,draws=500)
check('own-end sensitivity differs from the fixed charge (rival failures end at 44.1 s, charged 60 s fixed)',res['ratio_own_end']<res['ratio'] and res['ratio_own_end_ci']!=res['ratio_ci'],(res['ratio'],res['ratio_own_end']))
# 4 family weighting (unbalanced synthetic panel)
syn=[]; 
for i in range(10): syn.append(dict(task=1000+i,init=0,family='Aaa',base=f'b{i%2}'))
for i in range(2): syn.append(dict(task=2000+i,init=0,family='Bbb',base=f'b{i%2}'))
def fs(c,ar):
    if ar=='rival': return r_(True,200)
    return r_(True,100) if c['family']=='Aaa' else r_(False,te=300)   # ours: family Aaa 1.0 in 5 s, family Bbb 0.0, charged 60 s
rows=mk(fs,syn,None); keys,fam,base,per,sc,seen=T._per(rows,syn,None,None)
ef=T.estimate(per,fam,base,'family')['fixed']; ec=T.estimate(per,fam,base,'cell')['fixed']
# family weights: ours succ mean (1+0)/2=.5; minutes mean ((5/60)+1)/2 ; rival 1 and 10/60
exp_f=(0.5/(((5/60)+1)/2))/(1/(10/60)); exp_c=((10/12)/((10*(5/60)+2*1)/12))/(1/(10/60))
check('equal-family estimate on an unbalanced panel equals the hand value; the cell-weighted one differs',abs(ef['ratio']-exp_f)<1e-12 and abs(ec['ratio']-exp_c)<1e-12 and abs(exp_f-exp_c)>0.1,(ef['ratio'],exp_f,ec['ratio'],exp_c))
# 5 paired cluster multiplicities: brute force against the same generator
rng=np.random.Generator(np.random.PCG64(T.SEED)); small=cells[:0]
sel=[c for c in cells if c['family'] in FAMS[:3] and c['base'] in BASES[:4]]; rr=np.random.default_rng(5)
def fsm(c,ar):
    u=hash((c['task'],ar))%97
    return r_(True,60+u) if (u%5!=0 or ar=='ours') else r_(False,te=500+u)
rows=mk(fsm,sel); keys,fam,base,per,sc,seen=T._per(rows,sel,None,None); b=T.bootstrap(per,fam,base,draws=60)
fl=sorted(set(fam)); bl=sorted(set(base)); rng=np.random.Generator(np.random.PCG64(T.SEED)); ibase=rng.integers(0,len(bl),size=(60,len(bl))); ifam=rng.integers(0,len(fl),size=(60,len(fl)))
def brute_rate(idxs,axis,arm):
    # rows of the sampled clusters with multiplicity
    if axis=='base': samp=[i for j in idxs for i in range(len(keys)) if base[i]==bl[j]]
    else: samp=[i for j in idxs for i in range(len(keys)) if fam[i]==fl[j]]
    # family-weighted: families with sampled rows, each family weighted by (its share of sampled rows is irrelevant): mean over families of family means (family axis: weight = times sampled)
    fs_=[];ms_=[]
    if axis=='base':
        for f in fl:
            ii=[i for i in samp if fam[i]==f]
            if ii: fs_.append(np.mean([per[arm]['succ'][i] for i in ii])); ms_.append(np.mean([per[arm]['min_fixed'][i] for i in ii]))
    else:
        for j in idxs:
            ii=[i for i in range(len(keys)) if fam[i]==fl[j]]; fs_.append(np.mean([per[arm]['succ'][i] for i in ii])); ms_.append(np.mean([per[arm]['min_fixed'][i] for i in ii]))
    return np.mean(fs_),np.mean(ms_)
ok=True; mx=0
for d_ in range(60):
    for axis,ids in (('base',ibase[d_]),('fam',ifam[d_])):
        so,mo=brute_rate(ids,axis,'ours'); sr,mr=brute_rate(ids,axis,'rival'); rv=(so/mo)/(sr/mr); got=b['base_task' if axis=='base' else 'family']['ratio'][d_]; mx=max(mx,abs(rv-got)); ok&=abs(rv-got)<1e-9 and abs(100*(so-sr)-b['base_task' if axis=='base' else 'family']['diff'][d_])<1e-9
check('vectorised paired cluster bootstrap equals a brute-force resample with multiplicities (60 draws x 2 axes, same PCG64 stream, base draws first)',ok,mx)
# 6 zero rates
rows=mk(lambda c,ar:r_(True,100) if ar=='ours' else r_(False,te=500)); res=T.analyze_panel(rows,cells,sha,draws=300); res=T._jf(res)
check('rival rate 0, ours positive: ratio +inf, all bounds +inf, serialised as "inf"',res['ratio']=='inf' and res['ratio_ci']['base_task']==['inf','inf'],res['ratio_ci'])
rows=mk(lambda c,ar:r_(False,te=500)); v=T.verdict(rows,cells,sha,draws=300)
check('both rates 0: ratio undefined (serialised "undefined"), bounds [0, inf], no accept and no reject',v['result']['ratio']=='undefined' and v['result']['ratio_ci']['base_task']==[0.0,'inf'] and v[T.WINKEY]==0 and v['reject_d1']==0 and v['status']=='inconclusive',(v['result']['ratio_ci'],v['status']))
# draws with both zero: a panel where one base task alone carries all of ours' and rival's success
def one(c,ar): return r_(True,100) if c['base']==BASES[0] else r_(False,te=500)
res=T.analyze_panel(mk(one),cells,sha,draws=2000); _,bb=T.intervals(*[(T._per(mk(one),cells,sha,None)[i]) for i in (3,1,2)],draws=2000)
nan=int(np.isnan(bb['base_task']['ratio']).sum()); check('both-zero draws occur on a one-base-task panel (base draws that miss the base task) and the lower bound counts them as 0 and the upper as +inf',nan>0 and res['ratio_ci']['base_task'][0]==0.0 and res['ratio_ci']['base_task'][1]==float('inf'),(nan,res['ratio_ci']['base_task']))
# 7 late action success and hold success
late=T.score_row(r_(True,330,acts=279)); check('late answer: 279th action at tick 330 is a success (280-action allowance), charged 330*0.05 = 16.5 s',late['success']==1 and abs(late['minutes_fixed']-16.5/60)<1e-12)
h=T.score_row(r_(True,250,acts=180,hold=True)); check('success during a hold after executed actions counts and carries its tick',h['success']==1 and h['hold_terminal'] and h['t_ok']==250)
for name,x,exp in (('279 actions',r_(True,279,acts=279),1),('280 actions',r_(True,280,acts=280),1)): check(f'success at {name} counts',T.score_row(x)['success']==exp)
for name,x in (('281st action',r_(True,200,acts=281)),('hold success before any action',dict(ok=True,t_ok=12,t_end=12,acts=0,acts_at_success=0,hold_terminal=True)),('abort',r_(False,acts=40,aborted=True)),('early end',r_(False,te=100,acts=100)),('failure with a tick',dict(ok=False,t_ok=5,t_end=282,acts=280)),('success without a tick',dict(ok=True,t_ok=None,t_end=50,acts=50,acts_at_success=50))):
    try: T.score_row(x); ref=False
    except A.Refused: ref=True
    check(f'refused: {name}',ref)
# 8 speed win vetoed by success loss
fi={f:i for i,f in enumerate(FAMS)}; bi={b:i for i,b in enumerate(BASES)}
def veto(c,ar):
    if ar=='rival': return r_(True,1000)
    return r_(True,10) if (fi[c['family']]+bi[c['base']])%7>=2 else r_(False,te=282)
v=T.verdict(mk(veto),cells,sha,draws=D); res=v['result']
check('speed win with a large success loss: ratio lower bounds > 1 but both success upper bounds < 0: veto, reject_d1=1, accept_d1=0',min(res['ratio_ci']['base_task'][0],res['ratio_ci']['family'][0])>1 and v['veto'] and v[T.WINKEY]==0 and v['reject_d1']==1 and v['status']=='success_veto',(res['ratio_ci'],res['success_diff_ci'],res['success_diff_pp']))
wins=T.verdict(mk(lambda c,ar:r_(True,100) if ar=='ours' else r_(True,500)),cells,sha,draws=D)
check('plain speed win, equal success: status win, accept_d1=1, reject_d1=0',wins['status']=='win' and wins[T.WINKEY]==1 and wins['reject_d1']==0,wins['status'])
# 9 equality at thresholds (decision functions on synthetic result dicts)
def rs(rlo,rhi,dlo,dhi,diff=0.0,ratio=2.0): return dict(ratio_ci=dict(base_task=[rlo[0],rhi[0]],family=[rlo[1],rhi[1]]),success_diff_ci=dict(base_task=[dlo[0],dhi[0]],family=[dlo[1],dhi[1]]),success_diff_pp=diff,ratio=ratio)
d=T.decide_s3(rs((1.0,1.5),(3,3),(-5,-5),(5,5))); check('ratio lower bound exactly 1 on one axis: not a win (strict)',d['status']!='win' and d[T.WINKEY]==0,d['status'])
d=T.decide_s3(rs((1.01,1.01),(3,3),(-9,-9),(0.0,-1.0))); check('success upper bound exactly 0 on one axis and below 0 on the other: no veto',d['status']=='win' and not d['veto'],d['status'])
d=T.decide_s3(rs((1.01,1.01),(3,3),(-9,-9),(-0.001,-0.001))); check('both success upper bounds below 0: veto even with a throughput win',d['status']=='success_veto' and d['reject_d1']==1)
d=T.decide_s3(rs((0.5,0.5),(1.0,1.0),(-5,-5),(5,5),ratio=0.8)); check('both ratio upper bounds exactly 1: confirmed non-superiority, reject_d1=1',d['status']=='confirmed_nonsuperior' and d['reject_d1']==1)
d=T.decide_s3(rs((0.9,0.9),(1.0,1.2),(-5,-5),(5,5),ratio=1.0)); check('one ratio upper bound above 1 and no lower bound above 1: inconclusive',d['status']=='inconclusive' and d[T.WINKEY]==0 and d['reject_d1']==0)
d=T.decide_s3(rs((1.2,1.3),(2,2),(-12,-12),(3,3),diff=-4.0)); check('win with a negative unvetoed success estimate carries the unresolved-deficit note',d['status']=='win' and 'unresolved' in d['note'])
check('S2: ratio exactly 1 -> replan',T.decide_s2(dict(ratio=1.0,success_diff_pp=0.0))['open_s3']==0)
check('S2: ratio just above 1 and success difference exactly -5.0 -> open S3 (>= -5)',T.decide_s2(dict(ratio=1.0001,success_diff_pp=-5.0))['open_s3']==1)
check('S2: success difference -5.0001 -> replan; undefined ratio -> replan; cap exhausted -> replan',T.decide_s2(dict(ratio=3,success_diff_pp=-5.0001))['open_s3']==0 and T.decide_s2(dict(ratio=None,success_diff_pp=0))['open_s3']==0 and T.decide_s2(dict(ratio=3,success_diff_pp=0),over_cap=True)['open_s3']==0)
# 10 missing / aborted / duplicate rows
rows=mk(lambda c,ar:r_(True,100) if ar=='ours' else r_(True,300))
check('missing row -> invalid, no accept, no reject',T.verdict(rows[:-1],cells,sha,draws=200)['status']=='invalid')
check('duplicate row -> invalid',T.verdict(rows+[rows[0]],cells,sha,draws=200)['status']=='invalid')
bad=[dict(x) for x in rows]; bad[5]['aborted']=True; vb=T.verdict(bad,cells,sha,draws=200); check('aborted row -> invalid, accept 0, reject 0',vb['status']=='invalid' and vb[T.WINKEY]==0 and vb['reject_d1']==0)
bad=[dict(x) for x in rows]; bad[2]['cells_sha']='0'*64; check('row carrying another cells hash -> invalid',T.verdict(bad,cells,sha,draws=200)['status']=='invalid')
bad=[dict(x) for x in rows]; bad[1]['start_sha']='x'; check('arms with different start hashes -> invalid',T.verdict(bad,cells,sha,draws=200)['status']=='invalid')
man={f'{c["task"]}:{c["init"]}':f'{c["task"]}:{c["init"]}' for c in cells}; man[f'{cells[0]["task"]}:{cells[0]["init"]}']='other'
check('start hash differing from the manifest -> invalid',T.verdict(rows,cells,sha,man,draws=200)['status']=='invalid')
# 11 whole-block replacement, reruns, cap exhaustion
def at(b,n,broken,why=()): return dict(block=b,attempt=n,broken=broken,reasons=list(why))
base_att=[at(b,1,False) for b in range(1,6)]
c,o,why,val=T.audit_blocks(base_att,9.0); check('five clean blocks within the cap: complete',c and not o and val=={1:1,2:1,3:1,4:1,5:1},why)
c,o,why,val=T.audit_blocks([at(1,1,True,['tunnel lost']),at(1,2,False)]+base_att[1:],10.0); check('one broken block replaced once: complete, the replacement is scored (attempt 2)',c and val[1]==2,why)
c,o,why,val=T.audit_blocks([at(1,1,True),at(1,2,True)]+base_att[1:]); check('second break in the same block: campaign incomplete',(not c) and any('broken' in w for w in why),why)
c,o,why,val=T.audit_blocks([at(1,1,True),at(1,2,False),at(2,1,True),at(2,2,False),at(3,1,True),at(3,2,False)]+base_att[3:]); check('three reruns across S3 exceed the allowance of two: incomplete',(not c) and any('reruns' in w for w in why),why)
c,o,why,val=T.audit_blocks(base_att[:4]); check('a block with no attempt: incomplete',(not c))
c,o,why,val=T.audit_blocks(base_att,12.5); check('board hours 12.5 > hard cap 12: over cap',o and not c)
vc=T.verdict(rows,cells,sha,complete=c,over_cap=o,audit_reasons=why,draws=200); check('cap exhausted / incomplete: verdict invalid, neither win nor rejection',vc['status']=='invalid' and vc[T.WINKEY]==0 and vc['reject_d1']==0)
c,o,why,val=T.audit_blocks(base_att,12.0); check('exactly 12.0 h is within the cap',c and not o)
good=dict(rc_list=[0,0],end_lines=4,end_lines_expected=4,throttled_word=0x80000,max_gap_s=20,wall_h=2.0)
check('broken-block rule: clean attempt (historic 0x80000 throttle word allowed) -> no reason',T.broken_block_reasons(good)==[],T.broken_block_reasons(good))
for k,v_,exp in (('rc_list',[0,1],'nonzero'),('end_lines',3,'end line'),('tunnel_ok',False,'tunnel'),('relay_ok',False,'relay'),('server_ok',False,'server'),('rows_missing',1,'missing'),('rows_doubled',1,'doubled'),('rows_aborted',1,'aborted'),('rows_early',1,'early'),('start_hash_mismatch',1,'start hash'),('seed_mismatch',1,'seed'),('position_mismatch',1,'position'),('arrivals_mismatch',1,'arrivals'),('competing_pi_process',1,'competing'),('loaded_hash_mismatch',1,'loaded hash'),('throttled_word',0x80001,'throttling'),('throttled_word',0x8,'throttling'),('max_gap_s',60.5,'gap'),('wall_h',4.01,'wall')):
    f=dict(good); f[k]=v_; rs_=T.broken_block_reasons(f); check(f'broken-block rule fires: {k}',any(exp in r for r in rs_),rs_)
f=dict(good); f['max_gap_s']=60.0; f['wall_h']=4.0; check('gap exactly 60 s and wall exactly 4 h do not break',T.broken_block_reasons(f)==[])
# 12 manifest slot-0
ok_,why,s0=T.validate_slot0(CF,MF); check('slot-0 selection: 70 cells, one per family x base task, ids in the manifest, file hashes as registered',ok_,why)
# 13 archive
P='experiments/E-0059/results/probes/'; d=json.load(open(P+'inputs/p3_ext_g359_g379.json')); U={x['task']:x for x in json.load(open(P+'inputs/universe.json'))['V']}
acells=[dict(task=x['task'],init=0,family=U[x['task']]['family'],base=U[x['task']]['base']) for x in d.values() if x['run']=='g379']
arows=[dict(cell=[x['task'],0],arm='ours' if x['run']=='g379' else 'rival',ok=bool(x['ok']),t_ok=x['t_ok'],t_end=x['t'],acts=x['acts'],acts_at_success=x['acts'] if x['ok'] else None,start_sha=str(x['task'])) for x in d.values()]
out={}
for w in ('cell','family'): out[w]=T.analyze_panel(arows,acells,None,None,weight=w,with_curve=(w=='family'))
a=out['cell']; check('archive, cell weight: 187 vs 166 successes, ratio 2.62 (60 s charge) and 4.09 (own end) as the PI computed',(a['ours'],a['rival'])==(187,166) and round(a['ratio'],2)==2.62 and round(a['ratio_own_end'],2)==4.09,(a['ratio'],a['ratio_own_end']))
a=out['family']; check('archive, equal family weight: ratio 2.62 and 4.11 (the PI value 4.09 is the cell-weighted one)',round(a['ratio'],2)==2.62 and abs(a['ratio_own_end']-4.09)<0.05,(a['ratio'],a['ratio_own_end']))
check('archive: both registered cluster lower bounds above 1',T.lower_both(a['ratio_ci'])>1,a['ratio_ci'])
# PI's interval = i.i.d. pair resampling
keys,fam,base,per,sc,seen=T._per(arows,acells,None,None); S={x:np.array(per[x]['succ'],float) for x in per}; M={x:np.array(per[x]['min_fixed']) for x in per}; rng=np.random.default_rng(20261201); ix=rng.integers(0,len(keys),(20000,len(keys)))
iid=np.percentile((S['ours'][ix].sum(1)/M['ours'][ix].sum(1))/(S['rival'][ix].sum(1)/M['rival'][ix].sum(1)),[2.5,97.5]); out['iid_pair_bootstrap_fixed']=[float(x) for x in iid]
check('archive: i.i.d. pair resampling reproduces the PI interval 2.09 to 3.34 (within 0.03); the registered cluster intervals are wider',abs(iid[0]-2.09)<0.03 and abs(iid[1]-3.34)<0.04,iid)
# 14 curve
cv=a['curve']; check('curve: ticks 100..1200 (5 s to 60 s, 1101 points), monotone, equal-family, all cells in the denominator',len(cv['ours'])==1101 and all(np.diff(cv['ours'])>=0) and cv['ours'][-1]<=1,(len(cv['ours']),cv['ours'][-1],cv['rival'][-1]))
# 15 determinism and record
v1=T.verdict(mk(lambda c,ar:r_(True,100) if ar=='ours' else r_(True,300)),cells,sha,draws=500); v2=T.verdict(mk(lambda c,ar:r_(True,100) if ar=='ours' else r_(True,300)),cells,sha,draws=500)
check('same rows twice: identical verdict',json.dumps(v1,sort_keys=True)==json.dumps(v2,sort_keys=True))
T.write(v1,'/dev/null','/dev/null') if False else None
import tempfile,os; td=tempfile.mkdtemp(); T.write(v1,td+'/v.json',td+'/p.jsonl'); pu=[json.loads(l) for l in open(td+'/p.jsonl')]
check('per-unit rows: accept_d1 and reject_d1, group board, unit rule',[ (x['metric'],x['group'],x['unit']) for x in pu]==[(T.WINKEY,'board','rule'),('reject_d1','board','rule')] and pu[0]['value']==1 and pu[1]['value']==0,pu)
# 16 (S2 call 1) win metric, accepted claim, rate split
W='static_pi_throughput_win_no_demonstrated_success_loss'
check('win metric name is the registered one',T.WINKEY==W)
vw=T.verdict(mk(lambda c,ar:r_(True,100) if ar=='ours' else r_(True,500)),cells,sha,draws=D)
check('win verdict carries the accepted claim and success noninferiority "unresolved"; no accept_d1 key',vw[W]==1 and 'static Pi contract' in vw['accepted_claim'] and vw['success_noninferiority']=='unresolved' and 'accept_d1' not in vw,list(vw))
vl=T.verdict(mk(lambda c,ar:r_(True,100) if ar=='ours' else r_(True,100)),cells,sha,draws=D); check('non-win verdict: win metric 0, noninferiority unresolved, no accepted claim',vl[W]==0 and vl['success_noninferiority']=='unresolved' and 'accepted_claim' not in vl)
def spl(f,cs=cells,w='family'):
    csha=sha if cs is cells else None
    rows=mk(f,cs,csha); keys,fam,base,per,sc,seen=T._per(rows,cs,csha,None); return T.rate_split(per,fam,w),T.estimate(per,fam,base,w)['fixed']
sp,es=spl(lambda c,ar:r_(True,100,acts=50) if ar=='ours' else r_(True,300,acts=150))
check('split: terms sum to the log ratio, and the log ratio equals log of the estimator ratio',abs(sp['success_fraction']+sp['actions_per_success']+sp['ticks_per_action']-sp['log_ratio'])<1e-12 and abs(sp['log_ratio']-math.log(es['ratio']))<1e-12,(sp,es['ratio']))
check('split: identical arms give zero in every term',all(abs(spl(lambda c,ar:r_(True,120,acts=60))[0][k])<1e-12 for k in ('success_fraction','actions_per_success','ticks_per_action','log_ratio')))
sp,_=spl(lambda c,ar:r_(True,100,acts=50) if ar=='ours' else r_(True,110,acts=50))
check('split: a waits-only difference (same actions, rival 10 ticks later) lands in the ticks-per-action term only',abs(sp['success_fraction'])<1e-12 and abs(sp['actions_per_success'])<1e-12 and abs(sp['ticks_per_action']-math.log(1.1))<1e-12,sp)
sp,_=spl(lambda c,ar:r_(True,100,acts=50) if ar=='ours' else r_(True,200,acts=100))
check('split: same ticks per action, twice the actions per success: the actions term carries it, ticks per action equal',abs(sp['ticks_per_action'])<1e-12 and sp['actions_per_success']>0 and abs(sp['success_fraction'])<1e-12,sp)
fi_={f:i for i,f in enumerate(FAMS)}
sp,es=spl(lambda c,ar:r_(True,100,acts=50) if (ar=='rival' or fi_[c['family']]%2==0) else r_(False,te=282))
check('split: a success-fraction difference moves the first term; terms still sum to the log ratio',sp['success_fraction']<0 and abs(sp['success_fraction']+sp['actions_per_success']+sp['ticks_per_action']-math.log(es['ratio']))<1e-12,sp)
sp,_=spl(lambda c,ar:r_(True,100) if ar=='ours' else r_(False,te=282)); check('split undefined when the rival has no success',sp['status']=='undefined')
sp,_=spl(lambda c,ar:r_(False,te=282) if ar=='ours' else r_(True,100)); check('split undefined when ours has no success',sp['status']=='undefined')
vz=T.verdict(mk(lambda c,ar:r_(False,te=282)),cells,sha,draws=200); check('split undefined is serialised in the verdict (both arms without success)',vz['result']['rate_split']['status']=='undefined')
spu,esu=spl(fs,syn); check('split on the unbalanced panel (family weight) equals log of the family-weighted ratio',spu['status']=='ok' and abs(spu['log_ratio']-math.log(esu['ratio']))<1e-12,(spu,esu['ratio']))
json.dump(dict(tests=[dict(name=n,ok=o,detail=str(d_)[:400]) for n,o,d_ in R],archive={k:(v if k!='family' and k!='cell' else {kk:vv for kk,vv in v.items() if kk not in('breakdown',)}) for k,v in out.items()}),open('experiments/E-0059/results/s2call1/analyzer_tests.json','w'),indent=1,default=str)
import shutil; shutil.rmtree(td)
print('all pass (%d)'%len(R) if all(o for _,o,_ in R) else 'SOME FAIL: '+str([n for n,o,_ in R if not o]))
