# E-0035 analysis, prereg revision 1. Usage: python analyze2.py BASE_RAW N_RAW OUT [--e34 DIR] [--boot N]
# BASE_RAW / N_RAW: per-job jsons F3_v10_{base|N}_tT.json (init 0-19), F2_d8t_*_tT.json (init 5-14), REG_static_*_tT.json (init 0-9). A unit is (family, task, init), init = args.init0 + row.ep.
# Primary (F3 v10, 200 cells, 10 task clusters): N - base success at 60 s (ok within the 1200-step wallcap), paired by cell; a cell missing in an arm is scored as failure for that arm and listed.
# Regression: static success within the standard 220-step cap (ok and t_ok <= 220); also reported uncapped. Bootstrap: task clusters, 20k draws, seed 20261201, percentile 2.5 / 97.5, strict bounds.
# Rule: WIN = point >= +0.10 and lo > 0 and regression lo > -0.10.  KILL = hi < +0.10, or (regression lo <= -0.10 and regression point < 0).  Else INCONCLUSIVE.
# F2 d8t, TurboVLA / pi0.5 (E-0034 rows on the overlapping seeds) and failure phases are descriptive only.
import sys,os,json,glob,re,argparse,numpy as np
ap=argparse.ArgumentParser(); ap.add_argument('base'); ap.add_argument('n'); ap.add_argument('out'); ap.add_argument('--e34',default='experiments/E-0034/results/raw'); ap.add_argument('--boot',type=int,default=20000); ap.add_argument('--seed',type=int,default=20261201); ap.add_argument('--smoke',action='store_true'); A=ap.parse_args()
os.makedirs(A.out,exist_ok=True); DT=0.05
EXP={'F3_v10':(range(10),range(0,20)),'F2_d8t':(range(10),range(5,15)),'REG_static':(range(10),range(0,10))}
if A.smoke: EXP={'F3_v10':(range(1),range(0,2)),'F2_d8t':(range(1),range(5,7)),'REG_static':(range(1),range(0,2))}  # smoke: task 0, 2 inits
def load(d,pat,armname=None):
    R={}
    for f in sorted(glob.glob(os.path.join(d,'*.json'))):
        m=re.match(pat,os.path.basename(f))
        if not m: continue
        cell=m.group(1)+'_'+m.group(2); arm=armname or m.group(3); task=int(m.group(4)); js=json.load(open(f)); i0=js['args']['init0']
        for r in js['rows']:
            e=r.get('e33') or {}; ok=bool(r['ok'])
            ph=None if ok else ('approach' if (r['t_lift'] is None and r['dmin']>0.03) else 'grasp' if r['t_lift'] is None else 'transport' if e.get('drmin',9)>0.06 else 'place')
            R.setdefault((cell,arm),{})[(task,i0+r['ep'])]=dict(ok=ok,t_ok=r['t_ok'] if ok else None,t_end=r['t_ok'] if ok else r['t'],t_lift=r['t_lift'],phase=ph,holds=r['holds'],ninf=r['ninf'],dmin=r['dmin'],fired=e.get('fired'),drmin=e.get('drmin'),disp_close=(e.get('disp_close') or {}).get('tgt'),dd=r.get('dd'))
    return R
D=load(A.base,r'(F\d|REG)_(.+)_(base)_t(\d+)\.json$'); D.update(load(A.n,r'(F\d|REG)_(.+)_(N)_t(\d+)\.json$')); D.update(load(A.e34,r'(F\d)_(.+)_(TV|PI0)_t(\d+)\.json$'))
FAIL=dict(ok=False,t_ok=None,t_end=1200,t_lift=None,phase='missing',holds=0,ninf=0,dmin=None,fired=None,drmin=None,disp_close=None,dd=None)
def cells(cell,arm):
    tasks,inits=EXP[cell]; got=D.get((cell,arm),{}); miss=[(t,i) for t in tasks for i in inits if (t,i) not in got]
    return {(t,i):got.get((t,i),FAIL) for t in tasks for i in inits},miss
def succ(r,cell): return float(r['ok'] and (cell!='REG_static' or r['t_ok']<=220))
rng=np.random.RandomState(A.seed)
def boot(a,b,cell,fn=None):
    ks=sorted(a); tasks=sorted(set(k[0] for k in ks)); x=np.array([[sum(succ(a[k],cell) for k in ks if k[0]==t),sum(succ(b[k],cell) for k in ks if k[0]==t),sum(1 for k in ks if k[0]==t)] for t in tasks],float)
    idx=rng.randint(0,len(tasks),size=(A.boot,len(tasks))); s=x[idx].sum(1); est=(s[:,0]-s[:,1])/s[:,2]; pt=(x[:,0].sum()-x[:,1].sum())/x[:,2].sum()
    return dict(point=float(pt),lo=float(np.percentile(est,2.5)),hi=float(np.percentile(est,97.5)),n_cells=len(ks),n_tasks=len(tasks),per_task_N=[float(v) for v in x[:,0]/x[:,2]],per_task_base=[float(v) for v in x[:,1]/x[:,2]])
V={}; miss={}
for cell in EXP:
    a,ma=cells(cell,'N'); b,mb=cells(cell,'base'); miss[cell]=dict(N=ma,base=mb)
    V[cell]=dict(N_minus_base=boot(a,b,cell),rate_N=float(np.mean([succ(r,cell) for r in a.values()])),rate_base=float(np.mean([succ(r,cell) for r in b.values()])))
    if cell=='REG_static':
        V[cell]['uncapped']=dict(rate_N=float(np.mean([r['ok'] for r in a.values()])),rate_base=float(np.mean([r['ok'] for r in b.values()])))
P=V['F3_v10']['N_minus_base']; G=V['REG_static']['N_minus_base']
win=P['point']>=0.10 and P['lo']>0 and G['lo']>-0.10; kill=P['hi']<0.10 or (G['lo']<=-0.10 and G['point']<0)
decision='WIN' if win and not kill else 'KILL' if kill else 'INCONCLUSIVE'
rec=dict(decision=decision,primary_F3_N_minus_base=P,regression_static_N_minus_base=G,rule=dict(win='point>=0.10, lo>0, regression lo>-0.10',kill='hi<0.10 or (regression lo<=-0.10 and regression point<0)'),families=V,missing_cells=miss)
json.dump(rec,open(os.path.join(A.out,'verdict_record.json'),'w'),indent=1)
# descriptive: E-0034 TV / PI0 on the overlapping seeds; failure phases
desc={}
for cell in ('F3_v10','F2_d8t'):
    tasks,inits=EXP[cell]
    for arm in ('N','base','TV','PI0'):
        got=D.get((cell,arm),{}) if arm in('TV','PI0') else cells(cell,arm)[0]
        ks=[k for k in got if k in {(t,i) for t in tasks for i in inits}]
        if arm in ('TV','PI0'): ks=[k for k in ks if k[1] in range(5,15)]
        if not ks: continue
        R=[got[k] for k in ks]; fl=[r for r in R if not r['ok']]; T=[r['t_ok']*DT for r in R if r['ok']]
        desc[f'{cell}|{arm}']=dict(n=len(R),success=float(np.mean([r['ok'] for r in R])),t_ok_median_s=(float(np.median(T)) if T else None),throughput_per_min=float(sum(r['ok'] for r in R)/(sum(r['t_end'] for r in R)*DT/60)),failure_phases={p:sum(r['phase']==p for r in fl) for p in ('approach','grasp','transport','place','missing')},fired=sum(1 for r in R if r['fired']))
json.dump(desc,open(os.path.join(A.out,'descriptive.json'),'w'),indent=1)
with open(os.path.join(A.out,'per_unit.jsonl'),'w') as fo:
    for cell in EXP:
        for arm in ('base','N'):
            for (t,i),r in cells(cell,arm)[0].items():
                fo.write(json.dumps(dict(ran_on='sim',metric='success_static_220' if cell=='REG_static' else 'success_60s',group=f'{cell}|{arm}',unit=f'{cell}_t{t}_i{i}',value=succ(r,cell),by=dict(family=cell.split('_')[0],setting=cell.split('_',1)[1],arm=arm,task=str(t),init=str(i),phase=str(r['phase']))))+'\n')
with open(os.path.join(A.out,'outputs.jsonl'),'w') as fo:
    for (cell,arm),got in sorted(D.items()):
        for (t,i),r in sorted(got.items()): fo.write(json.dumps(dict(cell=cell,arm=arm,task=t,init=i,**r))+'\n')
f=lambda d:f"{d['point']:+.3f} [{d['lo']:+.3f}, {d['hi']:+.3f}] ({d['n_cells']} cells, {d['n_tasks']} tasks)"
L=[f'Decision: **{decision}**','',f"- F3 v10 (primary) N - base success@60s: {f(P)}",f"- static regression N - base (220-step cap): {f(G)}",'']
for cell in ('F2_d8t',): L.append(f"- {cell} (descriptive) N - base: {f(V[cell]['N_minus_base'])}")
L+=['','| cell | arm | n | success | t_ok median s | throughput /min | approach | grasp | transport | place | missing |','|---|---|---|---|---|---|---|---|---|---|---|']
for k,v in desc.items(): L.append(f"| {k.split('|')[0]} | {k.split('|')[1]} | {v['n']} | {100*v['success']:.1f} | {v['t_ok_median_s'] if v['t_ok_median_s'] is None else round(v['t_ok_median_s'],1)} | {v['throughput_per_min']:.3f} | "+' | '.join(str(v['failure_phases'][p]) for p in ('approach','grasp','transport','place','missing'))+' |')
L+=['','Per task success (N / base):']
for cell in EXP: L.append(f"- {cell}: "+' '.join(f"t{t}={100*n:.0f}/{100*b:.0f}" for t,(n,b) in enumerate(zip(V[cell]['N_minus_base']['per_task_N'],V[cell]['N_minus_base']['per_task_base']))))
L+=['',f"Missing cells (scored as failure): {json.dumps({k:{a:len(m) for a,m in v.items()} for k,v in miss.items()})}"]
open(os.path.join(A.out,'report_tables.md'),'w').write('\n'.join(L)+'\n'); json.dump(dict(decision=decision,F3_N_minus_base=P['point'],F3_lo=P['lo'],F3_hi=P['hi'],REG_N_minus_base=G['point'],REG_lo=G['lo']),open(os.path.join(A.out,'metrics.json'),'w'))
print('\n'.join(L))
