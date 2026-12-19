# Success by target speed on the same starts (object, lan; rounds 0-1; SmolVLA round 0). Paired 95% intervals from resampling the 60 tasks, 20,000 draws. usage: speed_table.py PRO_FINAL
import sys,glob,os,json,random,statistics as S
P=sys.argv[1]; V=[(0,'v0'),(5,'v5'),(10,'gpu'),(15,'v15')]; D={}
for v,d in V:
    for f in glob.glob(f'{P}/{d}/*_r[01].json'):
        n=os.path.basename(f)[:-5]; a,q=n.split('_',1)
        if '_swap_' in n: continue
        r=json.load(open(f))['rows'][0]; D.setdefault((a,v),{})[q]=(int(r['ok']),(r['t_ok'] or 0)/20)
for a in('ours','turbo','smol'):
    for v,_ in V:
        x=D[a,v]; c=[q for q in x if a!='smol' or q.endswith('r0')]; ok=[x[q][1] for q in c if x[q][0]]; print(f'{a:5s} {v:2d} cm/s {len(ok):3d}/{len(c)} {100*len(ok)/len(c):5.1f}%  median {S.median(ok) if ok else float("nan"):.1f} s')
T=sorted({q[:-3] for q in D['ours',0]}); random.seed(20261220); B=[random.choices(T,k=len(T)) for _ in range(20000)]
def ci(nm,g):
    W={t:g(t) for t in T}; m=100*sum(W.values())/len(T); x=sorted(100*sum(W[t] for t in b)/len(T) for b in B); print(f'{nm:44s} {m:+.1f} pp [{x[500]:+.1f}, {x[19499]:+.1f}]')
M=lambda a,v:(lambda t:sum(D[a,v][f'{t}_r{r}'][0] for r in(0,1))/2)
for v,_ in V: ci(f'ours - TurboVLA at {v} cm/s',lambda t:M('ours',v)(t)-M('turbo',v)(t))
for a in('ours','turbo'):
    for v in(5,10,15): ci(f'{a}: {v} cm/s - still',lambda t:M(a,v)(t)-M(a,0)(t))
for v in(5,10,15): ci(f'(ours - TurboVLA) at {v} cm/s - same, still',lambda t:M('ours',v)(t)-M('turbo',v)(t)-M('ours',0)(t)+M('turbo',0)(t))
ci('(ours - TurboVLA), mean of 5, 10, 15 cm/s',lambda t:sum(M('ours',v)(t)-M('turbo',v)(t) for v in(5,10,15))/3)
ci('  same, minus still',lambda t:sum(M('ours',v)(t)-M('turbo',v)(t) for v in(5,10,15))/3-M('ours',0)(t)+M('turbo',0)(t))
