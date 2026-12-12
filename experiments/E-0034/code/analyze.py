# E-0034 stage-S analysis. Usage: python analyze.py RESULT_DIR OUT_DIR   (RESULT_DIR: per-job jsons FAM_SETTING_ARM_tTASK.json, arms OURS / TV / PI0)
# Writes per_unit.jsonl, outputs.jsonl, stageS.json (rule + decision), stageS.md (tables), metrics.json.
# Rule (prereg): per task (F2 d8t, F3 v10), paired seed difference OURS - TV in success within the 20 s deadline (t_ok <= 400 env steps incl. holds), bootstrap over LIBERO tasks (20k, seed 20261201, two-sided 95% percentile, inclusive).
# GO: OURS-TV >= +15 pp with lower bound > 0 on at least one task; FUTILE: upper bound < +5 pp on both; else INCONCLUSIVE. A seed missing in any of the three arms is dropped from all arms and counted.
import sys,os,json,glob,re,argparse,numpy as np
ap=argparse.ArgumentParser(); ap.add_argument('res'); ap.add_argument('out'); ap.add_argument('--boot',type=int,default=20000); ap.add_argument('--seed',type=int,default=20261201); ap.add_argument('--ntask',type=int,default=10); ap.add_argument('--neps',type=int,default=10); A=ap.parse_args()
os.makedirs(A.out,exist_ok=True); ARMS=('OURS','TV','PI0'); DL={'20s':400,'30s':600,'none':10**9}
rows=[]
for f in sorted(glob.glob(os.path.join(A.res,'*.json'))):
    m=re.match(r'(F\d)_(.+)_(OURS|TV|PI0)_t(\d+)\.json$',os.path.basename(f))
    if not m: continue
    fam,sett,arm,task=m.group(1),m.group(2),m.group(3),int(m.group(4)); d=json.load(open(f))
    for r in d['rows']:
        e=r.get('e33') or {}; ok=bool(r['ok']); t_ok=r['t_ok'] if ok else None
        ph=None
        if not ok: ph='approach' if (r['t_lift'] is None and r['dmin']>0.03) else 'grasp' if r['t_lift'] is None else 'transport' if e.get('drmin',9)>0.06 else 'place'
        row=dict(fam=fam,setting=sett,arm=arm,task=task,ep=r['ep'],unit=f'{fam}_{sett}_t{task}_e{r["ep"]}',ok=ok,t_ok=t_ok,t_end=r['t'],t_lift=r['t_lift'],phase=ph,holds=r['holds'],ninf=r['ninf'],dmin=r['dmin'],
            fired=e.get('fired'),disp_close=(e.get('disp_close') or {}).get('tgt'),disp_rec=e.get('disp_rec_mean'),disp_tgt=e.get('disp_tgt_mean'),drmin=e.get('drmin'),n_dec=e.get('n_dec'),dd=r.get('dd'),v=r.get('v'))
        for k,c in DL.items(): row['s'+k]=bool(ok and t_ok<=c)
        rows.append(row)
# seeds present in all arms of a (fam,setting)
cells={}
for r in rows: cells.setdefault((r['fam'],r['setting']),{}).setdefault(r['arm'],{})[(r['task'],r['ep'])]=r
dropped={}
for key,arms in cells.items():
    full=set.intersection(*[set(arms.get(a,{})) for a in ARMS]) if all(a in arms for a in ARMS) else set()
    exp=set((t,e) for t in range(A.ntask) for e in range(A.neps))
    dropped[key]=dict(expected=len(exp),kept=len(full&exp),dropped_seeds=sorted(exp-full)); 
    for a in ARMS:
        if a in arms: cells[key][a]={k:v for k,v in arms[a].items() if k in full}
with open(os.path.join(A.out,'per_unit.jsonl'),'w') as fo:
    for key,arms in cells.items():
        for a,u in arms.items():
            for k,r in u.items():
                for dl in DL: fo.write(json.dumps(dict(ran_on='sim',metric='success_'+dl,group=f"{r['fam']}_{r['setting']}|{a}",unit=r['unit'],value=float(r['s'+dl]),by=dict(family=r['fam'],setting=r['setting'],arm=a,task=str(r['task']))))+'\n')
with open(os.path.join(A.out,'outputs.jsonl'),'w') as fo:
    for key,arms in cells.items():
        for a,u in arms.items():
            for r in u.values(): fo.write(json.dumps(r)+'\n')
rng=np.random.RandomState(A.seed)
def bdiff(a,b,k='s20s'):
    ks=sorted(set(a)&set(b))
    if not ks: return None
    tasks=sorted(set(x[0] for x in ks)); s=np.array([sum(a[x][k]-b[x][k] for x in ks if x[0]==t) for t in tasks],float); n=np.array([sum(1 for x in ks if x[0]==t) for t in tasks],float)
    idx=rng.randint(0,len(tasks),size=(A.boot,len(tasks))); est=s[idx].sum(1)/n[idx].sum(1)
    return dict(diff=float(s.sum()/n.sum()),lo=float(np.percentile(est,2.5)),hi=float(np.percentile(est,97.5)),n_pairs=len(ks))
rate=lambda u,k:(float(np.mean([v[k] for v in u.values()])) if u else None)
S={}; 
for key,arms in sorted(cells.items()):
    rec=dict(rate={a:{dl:rate(arms[a],'s'+dl) for dl in DL} for a in arms if arms[a]},n={a:len(arms[a]) for a in arms},dropped=dropped[key])
    if 'OURS' in arms and 'TV' in arms:
        rec['OURS-TV_20s']=bdiff(arms['OURS'],arms['TV'],'s20s'); rec['OURS-TV_30s']=bdiff(arms['OURS'],arms['TV'],'s30s'); rec['OURS-TV_none']=bdiff(arms['OURS'],arms['TV'],'snone')
    if 'OURS' in arms and 'PI0' in arms: rec['OURS-PI0_20s']=bdiff(arms['OURS'],arms['PI0'],'s20s'); rec['OURS-PI0_none']=bdiff(arms['OURS'],arms['PI0'],'snone')
    S[f'{key[0]}_{key[1]}']=rec
prim=[(k,v['OURS-TV_20s']) for k,v in S.items() if v.get('OURS-TV_20s')]
go=[k for k,d in prim if d['diff']>=0.15 and d['lo']>0]; fut=len(prim)==2 and all(d['hi']<0.05 for k,d in prim)
dec='GO' if go else 'FUTILE' if fut else 'INCONCLUSIVE'
if len(prim)<2: dec='INCOMPLETE (a task has no OURS/TV pairs; the rule would give '+dec+')'
json.dump(dict(decision=dec,go_tasks=go,tasks=S),open(os.path.join(A.out,'stageS.json'),'w'),indent=1)
f=lambda x:'-' if x is None else f'{100*x:.1f}'; g=lambda d:'-' if not d else f"{100*d['diff']:+.1f} [{100*d['lo']:+.1f}, {100*d['hi']:+.1f}] (n={d['n_pairs']})"
L=[f'Stage-S decision: **{dec}**   (GO tasks: {go})','','| task | arm | n | success 20 s | 30 s | none (1200 steps) |','|---|---|---|---|---|---|']
for k,v in S.items():
    for a in ARMS:
        if a in v['rate']: L.append(f"| {k} | {a} | {v['n'][a]} | {f(v['rate'][a]['20s'])} | {f(v['rate'][a]['30s'])} | {f(v['rate'][a]['none'])} |")
L+=['','Paired differences, pp [95% CI], task-cluster bootstrap:','| task | OURS-TV 20 s (primary) | OURS-TV 30 s | OURS-TV none | OURS-PI0 20 s | OURS-PI0 none |','|---|---|---|---|---|---|']
for k,v in S.items(): L.append(f"| {k} | {g(v.get('OURS-TV_20s'))} | {g(v.get('OURS-TV_30s'))} | {g(v.get('OURS-TV_none'))} | {g(v.get('OURS-PI0_20s'))} | {g(v.get('OURS-PI0_none'))} |")
L+=['','Dropped seeds (missing in some arm):']+[f"- {k[0]}_{k[1]}: expected {d['expected']}, kept {d['kept']}, dropped {d['dropped_seeds']}" for k,d in dropped.items()]
L+=['','Time to success (s, successes only) and failure phase (failures at 1200 steps / none):','| task | arm | n succ | t_ok median | p25 | p75 | max | fail approach | grasp | transport | place | disp at close tgt (cm, mean) | mean holds | mean ninf |','|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
for (fam,sett),arms in sorted(cells.items()):
    for a in ARMS:
        if a not in arms or not arms[a]: continue
        R=list(arms[a].values()); T=np.array([r['t_ok']*0.05 for r in R if r['ok']]); fl=[r for r in R if not r['ok']]; dc=[r['disp_close'] for r in R if r['disp_close'] is not None]
        q=lambda p:f'{np.percentile(T,p):.1f}' if len(T) else '-'
        L.append(f"| {fam}_{sett} | {a} | {len(T)} | {q(50)} | {q(25)} | {q(75)} | {('%.1f'%T.max()) if len(T) else '-'} | "+' | '.join(str(sum(r['phase']==p for r in fl)) for p in ('approach','grasp','transport','place'))+f" | {('-' if not dc else '%.2f'%(100*np.mean(dc)))} | {np.mean([r['holds'] for r in R]):.0f} | {np.mean([r['ninf'] for r in R]):.0f} |")
L+=['','Per LIBERO task, success 20 s / none (%, n per cell in the cluster):','| task | arm | '+' | '.join(f't{t}' for t in range(A.ntask))+' |','|---|---|'+'---|'*A.ntask]
for (fam,sett),arms in sorted(cells.items()):
    for a in ARMS:
        if a not in arms: continue
        cs=[]
        for t in range(A.ntask):
            v=[x for k,x in arms[a].items() if k[0]==t]; cs.append(f"{100*np.mean([x['s20s'] for x in v]):.0f}/{100*np.mean([x['snone'] for x in v]):.0f}[{len(v)}]" if v else '-')
        L.append(f'| {fam}_{sett} | {a} | '+' | '.join(cs)+' |')
L+=['','Paired trajectories (success within 20 s in one arm only; first 3 each way, by (task, ep)):']
for (fam,sett),arms in sorted(cells.items()):
    if 'OURS' not in arms or 'TV' not in arms: continue
    a_=sorted(k for k in arms['OURS'] if k in arms['TV'] and arms['OURS'][k]['s20s'] and not arms['TV'][k]['s20s']); b_=sorted(k for k in arms['OURS'] if k in arms['TV'] and arms['TV'][k]['s20s'] and not arms['OURS'][k]['s20s'])
    L.append(f'- {fam}_{sett}: OURS-only {len(a_)}, TV-only {len(b_)}')
    for nm,ks,x,y in (('OURS-only',a_,'OURS','TV'),('TV-only',b_,'TV','OURS')):
        for k in ks[:3]: L.append(f"    {nm} {k}: {x} t_ok={arms[x][k]['t_ok']} | {y} ok={arms[y][k]['ok']} t_ok={arms[y][k]['t_ok']} phase={arms[y][k]['phase']} t_lift={arms[y][k]['t_lift']} dmin={arms[y][k]['dmin']:.3f} disp_close={arms[y][k]['disp_close']}")
open(os.path.join(A.out,'stageS.md'),'w').write('\n'.join(L)+'\n')
json.dump(dict(n_units=len(rows),decision=dec,**{f'{k}_OURS_minus_TV_20s':(v['OURS-TV_20s']['diff'] if v.get('OURS-TV_20s') else None) for k,v in S.items()}),open(os.path.join(A.out,'metrics.json'),'w'))
print('\n'.join(L))
