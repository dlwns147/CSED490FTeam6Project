# E-0038 p2: D_ir = Y_HEF - Y_float per cell and pair; repeat product; task-cluster bootstrap (10 base tasks, 20k, seed 20261201); projection; timing; repro test
import json,glob,os,numpy as np,collections
R='results/raw/p2'; cells=json.load(open(f'{R}/p2_cells.json')); order=json.load(open(f'{R}/p2_order.json'))
fam={f'{f}_t{t}':(f,b) for f,t,b in cells}; keys=list(fam)
Y={};T={};rows=[]
for arm,r in order:
    for k in keys:
        p=f'{R}/out/p2m_{arm}_p{r}/{k}.json'
        if not os.path.exists(p): continue
        j=json.load(open(p)); x=j['rows'][0]; Y[(arm,r,k)]=int(bool(x['ok'])); T[(arm,r,k)]=x['t']
        rows.append(dict(metric='success',arm=arm,pair=r,cell=k,family=fam[k][0],task=fam[k][1],value=Y[(arm,r,k)],steps=x['t'],ninf=x['ninf'],chain_pos=[i for i,(a,rr) in enumerate(order) if (a,rr)==(arm,r)][0]))
open('results/outputs_p2.jsonl','w').write('\n'.join(json.dumps(x) for x in rows)+'\n')
ok=[k for k in keys if all((a,r,k) in Y for a in('hef','float') for r in(1,2))]
D={(k,r):Y[('hef',r,k)]-Y[('float',r,k)] for k in ok for r in(1,2)}; P={k:D[(k,1)]*D[(k,2)] for k in ok}
out=[f'## p2: {len(ok)} cells complete of {len(keys)}; chain order (randomized) {order}']
out.append('| arm | pair | success | mean steps |\n|---|---|---|---|')
for a,r in order:
    v=[k for k in ok]; out.append(f"| {a} | {r} | {sum(Y[(a,r,k)] for k in v)}/{len(v)} | {np.mean([T[(a,r,k)] for k in v]):.1f} |")
tasks=sorted({fam[k][1] for k in ok}); rng=np.random.default_rng(20261201)
def stat(ks): return np.mean([P[k] for k in ks])
tk={t:[k for k in ok if fam[k][1]==t] for t in tasks}
est=stat(ok); bs=[]
for _ in range(20000):
    ch=rng.integers(0,len(tasks),len(tasks)); ks=[k for c in ch for k in tk[tasks[c]]]; bs.append(stat(ks))
lo,hi=np.percentile(bs,[2.5,97.5]); out.append(f'\nV_hat = mean(D1*D2) = {est:.4f}; task-cluster bootstrap (10 tasks, 20k, seed 20261201) 95% [{lo:.4f}, {hi:.4f}], half-width {(hi-lo)/2:.4f}; bootstrap SE {np.std(bs):.4f}')
out.append(f'mean D by pair: pair1 {np.mean([D[(k,1)] for k in ok]):+.3f}, pair2 {np.mean([D[(k,2)] for k in ok]):+.3f}; mean(D^2) {np.mean([D[(k,r)]**2 for k in ok for r in(1,2)]):.3f}; cells with any nonzero D {sum(1 for k in ok if D[(k,1)] or D[(k,2)])}; cells with both nonzero {sum(1 for k in ok if P[k]!=0)}; product +1 {sum(P[k]==1 for k in ok)}, -1 {sum(P[k]==-1 for k in ok)}')
out.append('\n### per family\n| family | cells | V_hat | mean D1 | mean D2 | nonzero-D cells |\n|---|---|---|---|---|---|')
for f in sorted({fam[k][0] for k in ok}):
    v=[k for k in ok if fam[k][0]==f]; out.append(f"| {f} | {len(v)} | {np.mean([P[k] for k in v]):+.3f} | {np.mean([D[(k,1)] for k in v]):+.2f} | {np.mean([D[(k,2)] for k in v]):+.2f} | {sum(1 for k in v if D[(k,1)] or D[(k,2)])} |")
out.append('\n### per task (cluster)\n| base task | cells | V_hat | mean D1 | mean D2 |\n|---|---|---|---|---|')
for t in tasks: v=tk[t]; out.append(f"| {t} | {len(v)} | {np.mean([P[k] for k in v]):+.3f} | {np.mean([D[(k,1)] for k in v]):+.2f} | {np.mean([D[(k,2)] for k in v]):+.2f} |")
out.append('\n### every cell with a nonzero D (Y: HEF p1, float p1, HEF p2, float p2; steps)\n| cell | task | Y_hef1 | Y_flt1 | Y_hef2 | Y_flt2 | D1 | D2 | steps h1/f1/h2/f2 |\n|---|---|---|---|---|---|---|---|---|')
for k in ok:
    if D[(k,1)] or D[(k,2)]: out.append(f"| {k} | {fam[k][1]} | {Y[('hef',1,k)]} | {Y[('float',1,k)]} | {Y[('hef',2,k)]} | {Y[('float',2,k)]} | {D[(k,1)]:+d} | {D[(k,2)]:+d} | {T[('hef',1,k)]}/{T[('float',1,k)]}/{T[('hef',2,k)]}/{T[('float',2,k)]} |")
# discordance within arm across pairs (pure noise flips) vs across arm
fl=lambda a,b: sum(Y[(a[0],a[1],k)]!=Y[(b[0],b[1],k)] for k in ok)
out.append(f"\noutcome flips (cells of {len(ok)}): HEF p1 vs HEF p2 {fl(('hef',1),('hef',2))}; float p1 vs float p2 {fl(('float',1),('float',2))}; HEF vs float same pair p1 {fl(('hef',1),('float',1))}, p2 {fl(('hef',2),('float',2))}")
# projection: one-way random effects over tasks for the cell product; n_k=3 dev cells per task
K=len(tasks); nk=np.array([len(tk[t]) for t in tasks]); m=np.array([np.mean([P[k] for k in tk[t]]) for t in tasks]); N=nk.sum()
MSB=float(np.sum(nk*(m-est)**2)/(K-1)); MSW=float(sum((P[k]-m[i])**2 for i,t in enumerate(tasks) for k in tk[t])/(N-K)); n0=(N-np.sum(nk**2)/N)/(K-1)
sb=max(0.0,(MSB-MSW)/n0); sw=MSW; n=21
se210=np.sqrt(sb/K+sw/(K*n)); se_nob=np.sqrt(sw/(K*n)); se30=np.sqrt(sb/K+sw/(K*3))
out.append(f'\n### projection (variance components of the cell product P=D1*D2 over 10 task clusters): between-task var {sb:.4f}, within-task var {sw:.4f} (MSB {MSB:.4f}, MSW {MSW:.4f})')
out.append(f'- dev 30 cells (3 per task): model SE {se30:.4f} (bootstrap SE {np.std(bs):.4f})')
out.append(f'- 210 fresh cells (21 per task): clustered 95% half-width {1.96*se210:.4f} (with the between-task component {sb:.4f}); {1.96*se_nob:.4f} if the between-task component is 0 (within-cell noise only); upper bound if between-task var were as large as the largest-plausible (MSB/n0 = {MSB/n0:.4f}): {1.96*np.sqrt(MSB/n0/K+sw/(K*n)):.4f}')
out.append(f'- under V=0 with independent D1, D2: SD(P) = E[D^2] = {np.mean([D[(k,r)]**2 for k in ok for r in (1,2)]):.3f}; SE over 210 cells ignoring clustering {np.mean([D[(k,r)]**2 for k in ok for r in (1,2)])/np.sqrt(210):.4f}, half-width {1.96*np.mean([D[(k,r)]**2 for k in ok for r in (1,2)])/np.sqrt(210):.4f}')
out.append(f'- V is bounded by the rate of cells where both pairs show D!=0 (E[D1*D2]=E[d_i^2]<=P(both nonzero) when |D|<=1): observed 0/{len(ok)}; one-sided 95% upper bound on that rate (rule of three) {3/len(ok):.3f}; the bootstrap interval is degenerate (every cell product is 0), so it carries no information beyond this')
# timing
def cw(tag): return float(open(f'{R}/out/{tag}/chain_wall.txt').read().split()[1])
tm={}
for a,r in order: tm[(a,r)]=cw(f'p2m_{a}_p{r}')/len(keys)
out.append('\n### timing (s per execution)\n| chain | wall / execution |\n|---|---|')
for k,v in tm.items(): out.append(f'| 5-client screening chain {k[0]} pair {k[1]} | {v:.2f} |')
sh={a:None for a in('hef','float')}
for a in sh:
    fs=glob.glob(f'{R}/out/p2s_{a}/*.json')
    if fs: sh[a]=(cw(f'p2s_{a}')/len(fs),len(fs),np.mean([float(open(f[:-5]+'.log.t').read().split()[1])-float(open(f[:-5]+'.log.t').read().split()[0]) for f in fs]),np.mean([json.load(open(f))['rows'][0]['t'] for f in fs]))
for a,v in sh.items():
    if v: out.append(f'| single-client {a} ({v[1]} episodes, chain wall incl. startup / n; in-process episode mean {v[2]:.1f} s; mean steps {v[3]:.0f}) | {v[0]:.1f} |')
tH=np.mean([v for (a,r),v in tm.items() if a=='hef']); tF=np.mean([v for (a,r),v in tm.items() if a=='float'])
out.append(f'\nboard-h for 1,380 executions (900 HEF-type: 210x2 HEF + 420 calibrated arm + 60 dev; 480 float: 210x2 + 60 dev), screening chain: {(900*tH+480*tF)/3600:.2f} h  (HEF {tH:.2f} s, float {tF:.2f} s per execution; excludes per-chain startup ~1-1.5 min)')
if all(sh.values()):
    s1=(900*sh['hef'][2]+480*sh['float'][2])/3600; s2=(900*sh['hef'][0]+480*sh['float'][0])/3600
    out.append(f'single-client chain: {s2:.2f} h with chain wall / n (includes per-chain startup spread over 3 episodes); {s1:.2f} h with in-process episode time (no startup)')
open('results/probes/p2_tables.md','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
