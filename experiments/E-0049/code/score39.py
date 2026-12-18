# E-0039 analyzer. Input: per-execution rows (jsonl) {"family","task","init","arm":"hef|float","pair":1|2,"success":0|1 [,"cap":0|1]}
# Output: results/verdict_record.json.  usage: python score39.py --rows results/executions.jsonl --panel manifest/panel.json --out results/verdict_record.json
import json,sys,argparse,collections
import numpy as np
SEED_BOOT=20261201; NBOOT=20000; THR=0.04; BOUND=3/210
def vhat(D1,D2): return float(np.mean(D1*D2)-np.mean(D1)*np.mean(D2))
def boot_strat(D1,D2,strata,nb=NBOOT,seed=SEED_BOOT):
    """scenes resampled within base task (all four outcomes of a scene together); both terms recomputed per draw"""
    rng=np.random.default_rng(seed); N=len(D1); S=np.zeros(nb); A=np.zeros(nb); Bm=np.zeros(nb)
    for g in sorted(set(strata)):
        ix=np.array([i for i in range(N) if strata[i]==g]); k=len(ix)
        r=ix[rng.integers(0,k,size=(nb,k))]
        S+=(D1[r]*D2[r]).sum(1); A+=D1[r].sum(1); Bm+=D2[r].sum(1)
    return S/N-(A/N)*(Bm/N)
def boot_cluster(D1,D2,strata,nb=NBOOT,seed=SEED_BOOT):
    """secondary: resample base tasks with replacement (population over tasks); scenes of a task move together"""
    rng=np.random.default_rng(seed+1); gs=sorted(set(strata)); G=len(gs)
    sP=np.array([sum(D1[i]*D2[i] for i in range(len(D1)) if strata[i]==g) for g in gs]); s1=np.array([sum(D1[i] for i in range(len(D1)) if strata[i]==g) for g in gs])
    s2=np.array([sum(D2[i] for i in range(len(D1)) if strata[i]==g) for g in gs]); n=np.array([sum(strata[i]==g for i in range(len(D1))) for g in gs],float)
    ix=rng.integers(0,G,size=(nb,G)); N=n[ix].sum(1)
    return sP[ix].sum(1)/N-(s1[ix].sum(1)/N)*(s2[ix].sum(1)/N)
def decide(lo,hi,degenerate=False,n=210):
    """WIN: lo>0.04; KILL: hi<0.04, or degenerate (all scene products 0) and 3/n<0.04; else inconclusive (touching 0.04 counts as inconclusive)"""
    if degenerate: return 'KILL' if 3/n<THR else 'inconclusive'
    if lo>THR: return 'WIN'
    if hi<THR: return 'KILL'
    return 'inconclusive'
def dispatch_faults(rows,scenes):
    """review 2 issue 1: per (scene,pair) HEF and float applied-tick lists identical over the common prefix; every applied tick = request tick + 2. rows carry 'decl' = [[request,applied,origin,next],...]. Returns list of faults."""
    sc={(s['task'],s['init']) for s in scenes}; D={}
    for r in rows:
        if (r['task'],r['init']) in sc: D[(r['task'],r['init'],r['arm'],int(r['pair']))]=r.get('decl')
    F=[]
    for (t,i) in sorted(sc):
        for p in (1,2):
            L={}
            for a in ('hef','float'):
                d=D.get((t,i,a,p))
                if not d: F.append([t,i,p,a,'no DECL log']); continue
                L[a]=d
                if any(x[1]!=x[0]+2 for x in d): F.append([t,i,p,a,'applied tick != request tick + 2'])
            if len(L)==2:
                n=min(len(L['hef']),len(L['float']))
                if [x[1] for x in L['hef'][:n]]!=[x[1] for x in L['float'][:n]]: F.append([t,i,p,'both','applied ticks differ across arms over common prefix'])
    return F
def score(rows,scenes,nb=NBOOT,secondary=True,check_dispatch=False):
    """rows: list of dicts; scenes: list of {family,task,init,base_task}. Returns the verdict record."""
    sc={(s['task'],s['init']):s for s in scenes}; Y={}
    for r in rows:
        k=(r['task'],r['init'],r['arm'],int(r['pair']))
        if (r['task'],r['init']) not in sc: continue
        Y.setdefault(k,[]).append(int(r['success']))
    need=[(t,i,a,p) for (t,i) in sc for a in ('hef','float') for p in (1,2)]
    missing=[k for k in need if k not in Y]; dup=[k for k,v in Y.items() if len(v)>1]
    rec={'n_scenes':len(scenes),'expected_keys':len(need),'present_keys':len(need)-len(missing),'missing':[list(k) for k in missing][:50],'n_missing':len(missing),'duplicates':[list(k) for k in dup][:20]}
    if missing or dup:
        rec.update(decision='no verdict (incomplete)' if missing else 'no verdict (duplicate rows)'); return rec
    if check_dispatch:
        F=dispatch_faults(rows,scenes); rec['n_dispatch_faults']=len(F); rec['dispatch_faults']=F[:100]
        if F: rec.update(decision='no verdict (dispatch fault)'); return rec
    keys=list(sc); D1=np.array([Y[(t,i,'hef',1)][0]-Y[(t,i,'float',1)][0] for t,i in keys],float); D2=np.array([Y[(t,i,'hef',2)][0]-Y[(t,i,'float',2)][0] for t,i in keys],float)
    st=[sc[k]['base_task'] for k in keys]; fam=[sc[k]['family'] for k in keys]
    V=vhat(D1,D2); b=boot_strat(D1,D2,st,nb); lo,hi=[float(x) for x in np.percentile(b,[2.5,97.5])]
    degen=bool(np.all(D1*D2==0)); dec=decide(lo,hi,degen,len(keys))
    rec.update(V_hat=V,mean_D1=float(D1.mean()),mean_D2=float(D2.mean()),mean_DD=float(np.mean(D1*D2)),ci95_stratified=[lo,hi],boot_se=float(b.std()),n_boot=nb,boot_seed=SEED_BOOT,
        degenerate_all_products_zero=degen,degenerate_bound=BOUND if degen else None,decision=dec,
        n_both_nonzero=int(np.sum((D1!=0)&(D2!=0))),n_both_nonzero_same_sign=int(np.sum((D1*D2)>0)),n_product_neg=int(np.sum(D1*D2<0)),
        rate_both_nonzero=float(np.mean((D1!=0)&(D2!=0))),rate_both_nonzero_same_sign=float(np.mean(D1*D2>0)))
    if secondary:
        c=boot_cluster(D1,D2,st,nb); rec['ci95_task_cluster_secondary']=[float(x) for x in np.percentile(c,[2.5,97.5])]
    def grp(lab):
        out={}
        for g in sorted(set(lab)):
            m=np.array([l==g for l in lab]); out[g]={'n':int(m.sum()),'V_hat':vhat(D1[m],D2[m]),'mean_D1':float(D1[m].mean()),'mean_D2':float(D2[m].mean()),'nonzero_D_scenes':int(np.sum((D1[m]!=0)|(D2[m]!=0)))}
        return out
    rec['per_family']=grp(fam); rec['per_base_task']=grp(st)
    ym={a:{p:float(np.mean([Y[(t,i,a,p)][0] for t,i in keys])) for p in (1,2)} for a in ('hef','float')}; rec['success']=ym
    rec['aggregate_hef_minus_float']=float(np.mean([ym['hef'][p]-ym['float'][p] for p in (1,2)]))
    rec['within_arm_flip_rate']={a:float(np.mean([Y[(t,i,a,1)][0]!=Y[(t,i,a,2)][0] for t,i in keys])) for a in ('hef','float')}
    if any('cap' in r for r in rows): rec['cap_terminations']={a:int(sum(1 for r in rows if r['arm']==a and r.get('cap'))) for a in ('hef','float')}
    return rec
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--rows'); ap.add_argument('--panel',default='manifest/panel.json'); ap.add_argument('--out',default='results/verdict_record.json'); a=ap.parse_args()
    rows=[json.loads(l) for l in open(a.rows)]; P=json.load(open(a.panel)); r=score(rows,P['scenes'],check_dispatch=True); json.dump(r,open(a.out,'w'),indent=1); print(r['decision'],r.get('V_hat'),r.get('ci95_stratified'))
