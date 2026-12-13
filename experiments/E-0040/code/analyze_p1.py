import json,glob,numpy as np,collections
rows=[]
for f in sorted(glob.glob('results/raw/p1_t*.json')):
    J=json.load(open(f)); t=J['args']['task']
    for r in J['rows']: r['task']=t; rows.append(r)
by=collections.defaultdict(dict)
for r in rows: by[(r['task'],r['ep'])][r['mode']]=r
cells=sorted(by); n=len(cells); out=[]
elig=[c for c in cells if by[c]['a']['t_branch'] is not None]
def ok(c,m): return bool(by[c][m]['ok'])
Na=[c for c in cells if ok(c,'a')]
out.append(f"cells {n}; N(a) success {len(Na)}/{n}; eligible (branch point exists) {len(elig)}/{n}")
ea=[c for c in elig if not ok(c,'a')]; out.append(f"eligible: N continues to fail {len(ea)}, N recovers {len(elig)-len(ea)}")
nolift=[c for c in cells if c not in elig and not ok(c,'a')]; out.append(f"N fails without a branch point (no settled lifted release): {len(nolift)}; N success without branch point: {len([c for c in cells if c not in elig and ok(c,'a')])}")
# arms on eligible
A=len([c for c in elig if ok(c,'a')]);B=len([c for c in elig if ok(c,'b')]);C=len([c for c in elig if ok(c,'c')])
tb=[c for c in elig if ok(c,'b') and not ok(c,'a')]; na=[c for c in elig if ok(c,'a') and not ok(c,'b')]
out.append(f"eligible cells: a {A}, b(pi0.5) {B}, c(N replay) {C}; teacher-only completions {len(tb)}, N-only completions {len(na)}")
# whole-panel (40 cells) success of b-switched vs a: non-eligible cells identical in both
out.append(f"40-cell success: a {len(Na)}/{n}={len(Na)/n:.3f}; switched policy (b where eligible, a elsewhere) {len(Na)-A+B}/{n}={(len(Na)-A+B)/n:.3f}; diff {(B-A)/n*100:+.1f} pp")
# replay agreement
agree=[ok(c,'a')==ok(c,'c') for c in elig]; out.append(f"replay outcome agreement a vs c: {sum(agree)}/{len(agree)}")
dv=[]
for c in elig:
    la={t:a for t,a in by[c]['a']['actlog']}; lc={t:a for t,a in by[c]['c']['actlog']}
    ks=sorted(set(la)&set(lc)); d=[np.abs(np.array(la[k])-np.array(lc[k])).max() for k in ks]
    first=next((k for k,x in zip(ks,d) if x>1e-3),None)
    dv.append((c,len(la),len(lc),max(d) if d else None,first,by[c]['a']['t'],by[c]['c']['t'],by[c]['a']['t_ok'],by[c]['c']['t_ok']))
out.append("replay detail (cell, len a, len c, max|dact|, first step |dact|>1e-3, end t a, end t c, t_ok a, t_ok c):")
for x in dv: out.append("  "+str(x))
out.append("exact action replay in "+str(sum(1 for x in dv if x[3] is not None and x[3]<=1e-3))+f"/{len(dv)} cells")
# per task
out.append("per task: task, cells, eligible, a succ (elig), b succ (elig), c succ (elig), teacher-only, N-only")
for t in range(10):
    cs=[c for c in cells if c[0]==t]; e=[c for c in cs if c in elig]
    out.append(f"  {t}: {len(cs)}, {len(e)}, {sum(ok(c,'a') for c in e)}, {sum(ok(c,'b') for c in e)}, {sum(ok(c,'c') for c in e)}, {sum(ok(c,'b') and not ok(c,'a') for c in e)}, {sum(ok(c,'a') and not ok(c,'b') for c in e)}")
# costs
for m in 'abc':
    rr=[r for r in rows if r['mode']==m]; out.append(f"arm {m}: rows {len(rr)}, loop_s sum {sum(r['loop_s'] for r in rr):.0f}, mean {np.mean([r['loop_s'] for r in rr]):.1f}; mean queries after branch {np.mean([r['n_q_after'] for r in rr if r['n_q_after'] is not None] or [0]):.1f}")
tot=sum(r['loop_s'] for r in rows); out.append(f"total episode-loop wall (sum over arms, 4 lanes concurrent) {tot:.0f} s = {tot/3600:.2f} lane-h")
# branch points & ends
out.append("branch t: "+str(sorted(by[c]['a']['t_branch'] for c in elig)))
out.append("end reasons eligible a/b/c: t at end "+str([(by[c]['a']['t'],by[c]['b']['t'],by[c]['c']['t']) for c in elig][:12]))
# bootstrap-free CI: cluster by task, 20k draws seed 20261201
rng=np.random.default_rng(20261201); dif=np.array([sum((ok(c,'b')-ok(c,'a')) for c in cells if c[0]==t and c in elig) for t in range(10)])/4.0
bs=[dif[rng.integers(0,10,10)].mean()*100 for _ in range(20000)]
out.append(f"per-task diff (b-a, fraction of 4 cells): {dif.tolist()}; mean {dif.mean()*100:+.1f} pp; task-bootstrap 95% [{np.percentile(bs,2.5):+.1f}, {np.percentile(bs,97.5):+.1f}] (n=10 tasks, 4 cells each)")
sd=dif.std(ddof=1)*100; out.append(f"task-level SD of per-task diff {sd:.1f} pp -> projected 200-cell (20 cells/task) half-width ~ {1.96*sd/np.sqrt(10)*np.sqrt(4/20) if False else 1.96*sd/np.sqrt(10)*np.sqrt(1/5):.1f} pp if within-task variance scales (see md)")
# eligible upper bound: Clopper-Pearson 95% upper on elig/40 and on N-failure-eligible
from math import comb
def cp_up(k,n,a=0.025):
    lo,hi=0.0,1.0
    for _ in range(60):
        mid=(lo+hi)/2; cdf=sum(comb(n,i)*mid**i*(1-mid)**(n-i) for i in range(k+1))
        if cdf>a: lo=mid
        else: hi=mid
    return hi
out.append(f"eligible N-failure cells (branch exists, N does not succeed afterwards): {len(ea)}/{n} = {len(ea)/n:.3f}; Clopper-Pearson 95% upper {cp_up(len(ea),n):.3f}; eligible incl. recoveries {len(elig)}/{n}, upper {cp_up(len(elig),n):.3f}")
open('results/probes/p1_numbers.txt','w').write('\n'.join(out)); print('\n'.join(out))
