# P-TANGENT-R (QUEUE 2026-12-01, Codex round 7): cross-fitted tangent discrepancy at grasp attempts (g330, --tangent 2).
# Per event and step size h: per axis a, D^X = (mean_+ - mean_-)/(2h) for split X in {A, B} (first 8 xyz actions); q = sum_a (D_S^A - D_T^A).(D_S^B - D_T^B);
# teacher reliability = sum_a D_T^A.D_T^B; teacher size consistency = cosine between the 0.5 cm and 1 cm teacher responses (A+B averaged).
# Per task: one failed and one lifted event, matched on hand-object distance (then step). Gate: (1) teacher split-half inner product CI > 0 in
# both outcome groups, (2) aggregate teacher cosine across sizes > 0.5, (3) paired q_failed - q_lifted CI lower bound > 0; at both sizes.
import json,glob,sys,numpy as np
G=sys.argv[1] if len(sys.argv)>1 else '/SSD/dl_imp_vla/rt/g330'
E=[]
for f in glob.glob(f'{G}/tanR_*.json'):
    d=json.load(open(f)); t=d['args']['task']
    for r in d['rows']:
        for e in r.get('tangent') or []:
            if 'lift' not in e or not e['D']: continue
            out=dict(t=t,lift=e['lift'],dist=e['dist'],step=e['t'])
            for h in (0.005,0.01):
                Dk=lambda who,ax:(np.array(e['D'][f'{ax}+@{h}'][who])-np.array(e['D'][f'{ax}-@{h}'][who])).ravel()/(2*h)
                q=sum(float((Dk('stuA',a)-Dk('teaA',a))@(Dk('stuB',a)-Dk('teaB',a))) for a in (0,1))
                rel=sum(float(Dk('teaA',a)@Dk('teaB',a)) for a in (0,1))
                out[h]=dict(q=q,rel=rel,T=np.concatenate([(Dk('teaA',a)+Dk('teaB',a))/2 for a in (0,1)]))
            E.append(out)
tasks=sorted({e['t'] for e in E}); pairs=[]
for t in tasks:
    F=[e for e in E if e['t']==t and not e['lift']]; L=[e for e in E if e['t']==t and e['lift']]
    if not F or not L: continue
    best=min(((f,l) for f in F for l in L),key=lambda p:(abs(p[0]['dist']-p[1]['dist']),abs(p[0]['step']-p[1]['step'])))
    pairs.append((t,)+best)
print('events',len(E),'tasks',len(tasks),'tasks with both outcomes',len(pairs))
rng=np.random.default_rng(20261201); res={}
def boot(v):
    v=np.asarray(v,float); bs=[v[rng.choice(len(v),len(v))].mean() for _ in range(20000)]; return float(v.mean()),np.percentile(bs,[2.5,97.5]).tolist()
ok=True
for h in (0.005,0.01):
    relF=boot([p[1][h]['rel'] for p in pairs]); relL=boot([p[2][h]['rel'] for p in pairs]); dq=boot([p[1][h]['q']-p[2][h]['q'] for p in pairs])
    res[h]=dict(rel_failed=relF,rel_lifted=relL,dq=dq); g1=relF[1][0]>0 and relL[1][0]>0; g3=dq[1][0]>0; ok&=g1 and g3
    print(f'h={h}: teacher split-half inner product failed {relF[0]:.2f} {np.round(relF[1],2)} lifted {relL[0]:.2f} {np.round(relL[1],2)} -> {g1}; q_failed-q_lifted {dq[0]:.2f} {np.round(dq[1],2)} -> {g3}')
Ta=np.concatenate([e[0.005]['T'] for e in E]); Tb=np.concatenate([e[0.01]['T'] for e in E]); cos=float(Ta@Tb/(np.linalg.norm(Ta)*np.linalg.norm(Tb)))
g2=cos>0.5; ok&=g2; print('teacher cosine across sizes %.3f -> %s'%(cos,g2)); print('GATE','PASS' if ok else 'FAIL')
json.dump(dict(res=res,cos=cos,passed=bool(ok),n_pairs=len(pairs)),open(f'{G}/p_tangent_r.json','w'),indent=1)
