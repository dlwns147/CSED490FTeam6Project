# E-0039 p1 fixtures: 200 simulated panels each on the real layout (manifest/panel.json). usage: python fixtures39.py [nboot] [npanels]
import json,sys,collections,numpy as np
sys.path.insert(0,'experiments/E-0039/code'); import score39 as S
nb=int(sys.argv[1]) if len(sys.argv)>1 else 20000; NP=int(sys.argv[2]) if len(sys.argv)>2 else 200
P=json.load(open('experiments/E-0039/manifest/panel.json'))['scenes']; N=len(P); base=[s['base_task'] for s in P]
def rows_from(Y):  # Y[(arm,pair)] -> array of N outcomes
    return [{'family':s['family'],'task':s['task'],'init':s['init'],'arm':a,'pair':p,'success':int(Y[(a,p)][i])} for (a,p) in Y for i,s in enumerate(P)]
def gen_noise(rng):  # base outcome per scene (rate .7), each execution flips w.p. .05 independently, same in both arms: V=0
    b=rng.random(N)<.7; return {(a,p):b^(rng.random(N)<.05) for a in('hef','float') for p in(1,2)}, 0.0
def gen_shift(rng):  # every scene p_float=.9, p_hef=.7: constant d=-.2, V=0
    return {(a,p):rng.random(N)<(.9 if a=='float' else .7) for a in('hef','float') for p in(1,2)}, 0.0
def gen_diffuse(rng):  # d_i=+-sqrt(.08) balanced within each base task (V=.08 exactly), p_float=.5 +- so p_hef in [0.217,0.783]
    d=np.zeros(N)
    for g in set(base):
        ix=[i for i in range(N) if base[i]==g]; s=np.array([1,-1]*(len(ix)//2+1))[:len(ix)]; rng.shuffle(s); d[ix]=s*np.sqrt(.08)
    pf=.5; ph=pf+d; return {(a,p):rng.random(N)<(pf if a=='float' else ph) for a in('hef','float') for p in(1,2)}, float(np.var(d))
def gen_conc(rng):  # 17 deterministic flips in one task (9 HEF-only successes, 8 float-only), all other scenes deterministic equal outcome 1
    g=sorted(set(base))[0]; ix=[i for i in range(N) if base[i]==g]; assert len(ix)>=17
    yh=np.ones(N,bool); yf=np.ones(N,bool)
    for j,i in enumerate(ix[:17]):
        if j<9: yh[i]=True; yf[i]=False
        else: yh[i]=False; yf[i]=True
    d=yh.astype(float)-yf; return {(a,p):(yh if a=='hef' else yf) for a in('hef','float') for p in(1,2)}, float(np.var(d))
def gen_zero(rng): return {(a,p):np.ones(N,bool) for a in('hef','float') for p in(1,2)}, 0.0
out={}
for name,gen in [('homogeneous_noise_0.05_V0',gen_noise),('constant_shift_-0.2_V0',gen_shift),('diffuse_V0.08',gen_diffuse),('concentrated_V0.08_17flips',gen_conc),('all_zero',gen_zero)]:
    rng=np.random.default_rng(20261213); dec=collections.Counter(); cov=0; ests=[]; los=[]; his=[]; trueV=None; cl=0
    for k in range(NP):
        Y,trueV=gen(rng); r=S.score(rows_from(Y),P,nb=nb); dec[r['decision']]+=1; lo,hi=r['ci95_stratified']; cov+=lo<=trueV<=hi; ests.append(r['V_hat']); los.append(lo); his.append(hi)
        c=r['ci95_task_cluster_secondary']; cl+=c[0]<=trueV<=c[1]
    out[name]={'true_V':trueV,'panels':NP,'decisions':dict(dec),'coverage_stratified':cov/NP,'coverage_task_cluster_secondary':cl/NP,'V_hat_mean':float(np.mean(ests)),'V_hat_sd':float(np.std(ests)),'ci_lo_mean':float(np.mean(los)),'ci_hi_mean':float(np.mean(his))}
    print(name,out[name],flush=True)
# unit cases and decision boundary / incomplete
u=lambda d1,d2: float(S.vhat(np.array([d1],float),np.array([d2],float)))  # single scene: mean(D1D2)-mean D1 mean D2 = 0 -> use uncentered product
unit={'product(+1,-1)':float(1*-1),'product(+1,0)':float(1*0),'centered_single_scene_always_0':u(1,-1)}
# panel-level unit cases: scenes with (+1,-1) in 10 scenes, rest 0 -> D1D2 mean -10/210 ; uncentered negative product, V_hat = -10/210 - (0)(..)
D1=np.zeros(N); D2=np.zeros(N); D1[:10]=1; D2[:10]=-1; unit['panel_10_scenes_(+1,-1)_V_hat']=S.vhat(D1,D2)
D2b=np.zeros(N); unit['panel_10_scenes_(+1,0)_V_hat']=S.vhat(D1,D2b)
out['unit_cases']=unit
Y,_=gen_noise(np.random.default_rng(1)); R=rows_from(Y); inc=S.score(R[:-1],P,nb=100); out['incomplete_data']={'rows_given':len(R)-1,'decision':inc['decision'],'n_missing':inc['n_missing']}
out['boundary']={'lo=0.04,hi=0.06':S.decide(.04,.06),'lo=0.02,hi=0.04':S.decide(.02,.04),'lo=0.0401,hi=0.07':S.decide(.0401,.07),'lo=0.01,hi=0.0399':S.decide(.01,.0399),'degenerate_n210':S.decide(0,0,True,210),'degenerate_n50':S.decide(0,0,True,50)}
json.dump(out,open('experiments/E-0039/results/probes/p1_fixtures.json','w'),indent=1); print(json.dumps({k:out[k] for k in ('unit_cases','incomplete_data','boundary')},indent=1))
