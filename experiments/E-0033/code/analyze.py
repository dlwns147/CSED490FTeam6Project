# E-0033 analysis: per-unit table, selection rule, mechanism table.
# Usage: python analyze.py RESULT_DIR OUT_DIR [--pi05 pi05_ref.json]    (RESULT_DIR = per-job json files named FAM_SETTING_ARM_tTASK.json)
# Writes OUT_DIR/per_unit.jsonl, OUT_DIR/outputs.jsonl, OUT_DIR/selection.json, OUT_DIR/selection.md, OUT_DIR/mechanism.md, OUT_DIR/metrics.json
import sys,os,json,glob,re,argparse,numpy as np
ap=argparse.ArgumentParser(); ap.add_argument('res'); ap.add_argument('out'); ap.add_argument('--pi05',default=''); ap.add_argument('--boot',type=int,default=20000); ap.add_argument('--seed',type=int,default=20261201); A=ap.parse_args()
os.makedirs(A.out,exist_ok=True)
rows=[]   # one per episode
for f in sorted(glob.glob(os.path.join(A.res,'*.json'))):
    m=re.match(r'(F\d)_(.+)_(L0|L1|L2|SAT|PI0|TV)_t(\d+)\.json$',os.path.basename(f))
    if not m: continue
    fam,sett,arm,task=m.group(1),m.group(2),m.group(3),int(m.group(4)); d=json.load(open(f))
    for r in d['rows']:
        e=r.get('e33') or {}; ok=bool(r['ok']) if fam!='F4' else bool(e.get('ok_new'))   # F4 success = the instructed (switched-to) object ends in the basket
        # failure phase: approach (never within 3 cm of the target), grasp (close but never lifted), transport (lifted, never within 6 cm of the receptacle), place (near the receptacle, not success)
        ph=None
        if not ok:
            if fam=='F4' and e.get('sw_t') is None: ph='no_switch'
            elif r.get('t_lift') is None: ph='approach' if r['dmin']>0.03 else 'grasp'
            elif e.get('drmin',9)>0.06 and fam!='F4': ph='transport'
            else: ph='place'
        rows.append(dict(fam=fam,setting=sett,arm=arm,task=task,ep=r['ep'],unit=f'{fam}_{sett}_t{task}_e{r["ep"]}',ok=ok,ok_env=bool(r['ok']),phase=ph,t=r['t'],t_lift=r['t_lift'],t_ok=r['t_ok'],holds=r['holds'],ninf=r['ninf'],dmin=r['dmin'],
            fired=e.get('fired'),geom_orig=e.get('geom_orig'),disp_tgt=e.get('disp_tgt_mean'),disp_rec=e.get('disp_rec_mean'),disp_close=e.get('disp_close'),zrise=e.get('zrise'),drmin=e.get('drmin'),sw_t=e.get('sw_t'),sw_obj=e.get('sw_obj'),n_dec=e.get('n_dec'),dd=r.get('dd'),v=r.get('v')))
with open(os.path.join(A.out,'per_unit.jsonl'),'w') as fo:
    for r in rows: fo.write(json.dumps(dict(ran_on='sim',metric='success',group=f"{r['fam']}|{r['setting']}|{r['arm']}",unit=r['unit'],value=float(r['ok']),by=dict(family=r['fam'],setting=r['setting'],arm=r['arm'],task=str(r['task']))))+'\n')
with open(os.path.join(A.out,'outputs.jsonl'),'w') as fo:
    for r in rows: fo.write(json.dumps(r)+'\n')
rng=np.random.RandomState(A.seed)
def cells():
    c={}
    for r in rows: c.setdefault((r['fam'],r['setting']),{}).setdefault(r['arm'],{})[(r['task'],r['ep'])]=r
    return c
def boot_diff(a,b,cl):  # paired by unit, cluster = task; returns mean diff, lo, hi (percentile 95%) over A.boot draws
    ks=sorted(set(a)&set(b)); 
    if not ks: return None
    tasks=sorted(set(k[0] for k in ks)); by={t:[k for k in ks if k[0]==t] for t in tasks}
    d_t=np.array([[a[k]['ok']-b[k]['ok'] for k in by[t]] for t in tasks],dtype=object)
    s=np.array([sum(a[k]['ok']-b[k]['ok'] for k in by[t]) for t in tasks],float); n=np.array([len(by[t]) for t in tasks],float)
    idx=rng.randint(0,len(tasks),size=(A.boot,len(tasks))); est=s[idx].sum(1)/n[idx].sum(1)
    return float(s.sum()/n.sum()),float(np.percentile(est,2.5)),float(np.percentile(est,97.5)),len(ks)
def rate(a): return float(np.mean([v['ok'] for v in a.values()])) if a else None
sel=[]; C=cells(); pi=json.load(open(A.pi05)) if A.pi05 and os.path.exists(A.pi05) else {}
for (fam,sett),arms in sorted(C.items()):
    rec=dict(family=fam,setting=sett,n={k:len(v) for k,v in arms.items()},rate={k:rate(v) for k,v in arms.items()})
    if 'L0' in arms and 'L2' in arms:
        bd=boot_diff(arms['L0'],arms['L2'],None); rec['L0_minus_L2']=dict(zip(['diff','lo','hi','n_pairs'],bd))
        rec['speed_sensitive']=bool(bd[0]>=0.20 and bd[1]>0 and rec['rate']['L0']>=0.40)
    for other in ('L1','SAT','TV','PI0'):
        if 'L0' in arms and other in arms: rec[f'L0_minus_{other}']=dict(zip(['diff','lo','hi','n_pairs'],boot_diff(arms['L0'],arms[other],None)))
    k=f'{fam}|{sett}'
    if 'PI0' in arms and 'L0' in arms: rec['pi05_ok']=bool(rec['rate']['L0']>=rec['rate']['PI0']-0.10)   # sim arm run (call 2)
    elif k in pi: rec['pi05_ref']=pi[k]; rec['pi05_ok']=bool(pi[k]['rate']-rec['rate'].get('L0',0)<=0.10)
    else: rec['pi05_ok']=None   # reference not run in this call
    if 'TV' in arms and 'L0' in arms: rec['viable_vs_TV']=bool(rec['L0_minus_TV']['diff']>=0.10)
    sel.append(rec)
ss=[r for r in sel if r.get('speed_sensitive')]
q=[r for r in ss if r['pi05_ok'] is not False]; best=max(q,key=lambda r:r['L0_minus_L2']['diff']) if q else None
json.dump(dict(cells=sel,speed_sensitive=[(r['family'],r['setting']) for r in ss],e0034=(None if best is None else (best['family'],best['setting'])),pi05_reference_available=bool(pi)),open(os.path.join(A.out,'selection.json'),'w'),indent=1)
L=['| family | setting | n(L0/L1/L2/SAT) | L0 | L1 | L2 | SAT | L0-L2 [95% CI] | L0-L1 | L0-SAT | speed-sensitive | pi0.5 ref ok |','|---|---|---|---|---|---|---|---|---|---|---|---|']
f=lambda x:'-' if x is None else f'{100*x:.1f}'
g=lambda d:'-' if not d else f"{100*d['diff']:+.1f} [{100*d['lo']:+.1f}, {100*d['hi']:+.1f}]"
for r in sel:
    L.append(f"| {r['family']} | {r['setting']} | {'/'.join(str(r['n'].get(a,0)) for a in ('L0','L1','L2','SAT'))} | {f(r['rate'].get('L0'))} | {f(r['rate'].get('L1'))} | {f(r['rate'].get('L2'))} | {f(r['rate'].get('SAT'))} | {g(r.get('L0_minus_L2'))} | {g(r.get('L0_minus_L1'))} | {g(r.get('L0_minus_SAT'))} | {r.get('speed_sensitive')} | {r['pi05_ok']} |")
L.append(''); L.append(f"E-0034 task by the rule: {json.dumps(None if best is None else (best['family'],best['setting']))}  (pi0.5 reference {'available' if pi else 'NOT run: pi05_ok=None counts as not excluding'})")
# per-task breakdown of success rates
L+=['','Per task (success %, n episodes per cell in brackets):','| family | setting | arm | '+' | '.join(f't{t}' for t in range(10))+' |','|---|---|---|'+'---|'*10]
for (fam,sett),arms in sorted(C.items()):
    for arm in ('L0','L1','L2','SAT','PI0','TV'):
        if arm not in arms: continue
        cs=[]
        for t in range(10):
            v=[x['ok'] for k,x in arms[arm].items() if k[0]==t]; cs.append(f'{100*np.mean(v):.0f}[{len(v)}]' if v else '-')
        L.append(f'| {fam} | {sett} | {arm} | '+' | '.join(cs)+' |')
L+=['','Deployment contrasts (paired by (task, episode), task-cluster bootstrap, 20k draws, seed 20261201; pp, [95% CI]):','| family | setting | L0 | SAT | TV | PI0 | L0-SAT | L0-TV | L0-PI0 | SAT-TV | n pairs (L0/TV) |','|---|---|---|---|---|---|---|---|---|---|---|']
for r in sel:
    ar=C[(r['family'],r['setting'])]
    if 'TV' not in ar and 'PI0' not in ar: continue
    st=g(boot_diff(ar['SAT'],ar['TV'],None) and dict(zip(['diff','lo','hi'],boot_diff(ar['SAT'],ar['TV'],None)[:3]))) if 'SAT' in ar and 'TV' in ar else '-'
    L.append(f"| {r['family']} | {r['setting']} | {f(r['rate'].get('L0'))} | {f(r['rate'].get('SAT'))} | {f(r['rate'].get('TV'))} | {f(r['rate'].get('PI0'))} | {g(r.get('L0_minus_SAT'))} | {g(r.get('L0_minus_TV'))} | {g(r.get('L0_minus_PI0'))} | {st} | {r['n'].get('L0',0)}/{r['n'].get('TV',0)} |")
open(os.path.join(A.out,'selection.md'),'w').write('\n'.join(L)+'\n')
# mechanism: failure phases per arm; displacement between observation and action onset; paired seeds where L0 succeeds and L2 fails
M=['| family | setting | arm | n fail | approach | grasp | transport | place | no_switch | mean holds (steps) | mean disp tgt obs->act (cm) | mean disp rec (cm) | disp at close tgt (cm) | F2 fired |','|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
ex=[]
for (fam,sett),arms in sorted(C.items()):
    for arm in ('L0','L1','L2','SAT','PI0','TV'):
        if arm not in arms: continue
        R=list(arms[arm].values()); fl=[r for r in R if not r['ok']]; cnt={p:sum(r['phase']==p for r in fl) for p in ('approach','grasp','transport','place','no_switch')}
        mv=lambda key:(f"{100*np.mean([r[key] for r in R if r[key] is not None]):.2f}" if any(r[key] is not None for r in R) else '-')
        dcl=[r['disp_close']['tgt'] for r in R if r['disp_close']]; fr=[r['fired'] for r in R if r['fired'] is not None]
        M.append(f"| {fam} | {sett} | {arm} | {len(fl)}/{len(R)} | {cnt['approach']} | {cnt['grasp']} | {cnt['transport']} | {cnt['place']} | {cnt['no_switch']} | {np.mean([r['holds'] for r in R]):.1f} | {mv('disp_tgt')} | {mv('disp_rec')} | {('-' if not dcl else f'{100*np.mean(dcl):.2f}')} | {('-' if not fr else f'{sum(fr)}/{len(fr)}')} |")
    if 'L0' in arms and 'L2' in arms:   # paired seeds with L0 success and L2 failure: the first 5 by (task, ep)
        ks=sorted(k for k in arms['L0'] if k in arms['L2'] and arms['L0'][k]['ok'] and not arms['L2'][k]['ok'])
        ex.append(f'{fam} {sett}: {len(ks)} paired seeds with L0 success and L2 failure; first 5 (task,ep): {ks[:5]}')
        for k in ks[:5]: ex.append(f"   {k}: L0 t_ok={arms['L0'][k]['t_ok']} t_lift={arms['L0'][k]['t_lift']} | L2 phase={arms['L2'][k]['phase']} t_lift={arms['L2'][k]['t_lift']} dmin={arms['L2'][k]['dmin']:.3f} disp_close={arms['L2'][k]['disp_close']}")
for (fam,sett),arms in sorted(C.items()):
    for opp in ('SAT','TV'):
        if 'L0' in arms and opp in arms:
            a_=sorted(k for k in arms['L0'] if k in arms[opp] and arms['L0'][k]['ok'] and not arms[opp][k]['ok']); b_=sorted(k for k in arms['L0'] if k in arms[opp] and not arms['L0'][k]['ok'] and arms[opp][k]['ok'])
            ex.append(f'{fam} {sett} L0 vs {opp}: L0 ok & {opp} fail = {len(a_)} {a_[:6]} ; {opp} ok & L0 fail = {len(b_)} {b_[:6]}')
open(os.path.join(A.out,'mechanism.md'),'w').write('\n'.join(M)+'\n\nTrajectory seeds (full per-step traces of these seeds are in the job jsons rows[].tr):\n'+'\n'.join(ex)+'\n')
json.dump(dict(n_units=len(rows),cells=len(sel),speed_sensitive=len(ss)),open(os.path.join(A.out,'metrics.json'),'w'))
print(open(os.path.join(A.out,'selection.md')).read()); print(open(os.path.join(A.out,'mechanism.md')).read())
