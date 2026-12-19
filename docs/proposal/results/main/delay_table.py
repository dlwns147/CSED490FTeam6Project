# Delay swap: both policies at 50 ms and 1.2 s with identical execution (12 actions, then wait). Same starts as speed_table.py (object, lan; rounds 0-1; 60 tasks x 2).
# TurboVLA at 1.2 s is turbo_* of the speed sweep. Paired 95% intervals from resampling the 60 tasks, 20,000 draws. usage: delay_table.py PRO_FINAL
import sys,glob,os,json,random,statistics as S
P=sys.argv[1]; SP=(0,5,10,15); OLD={0:'v0',5:'v5',10:'gpu',15:'v15'}; D={}
def load(pat,key):
    for f in glob.glob(pat):
        n=os.path.basename(f)[:-5]; a,q=n.split('_',1)
        if '_swap_' in n: continue
        r=json.load(open(f))['rows'][0]; D.setdefault(key,{})[q]=(int(r['ok']),(r['t_ok'] or 0)/20)
for v in SP:
    for a,k in(('ofast',('ours','fast')),('oslow',('ours','slow')),('tfast',('turbo','fast'))): load(f'{P}/d{v}/{a}_*_r[01].json',k+(v,))
    load(f'{P}/{OLD[v]}/turbo_*_r[01].json',('turbo','slow',v))
for a in('ours','turbo'):
    for d in('fast','slow'):
        for v in SP:
            x=D[a,d,v]; ok=[x[q][1] for q in x if x[q][0]]; print(f'{a:5s} {d} {v:2d} cm/s {len(ok):3d}/{len(x)} {100*len(ok)/len(x):5.1f}%  median {S.median(ok) if ok else float("nan"):.1f} s')
T=sorted({q[:-3] for q in D['ours','fast',0]}); random.seed(20261220); B=[random.choices(T,k=len(T)) for _ in range(20000)]
def ci(nm,g):
    W={t:g(t) for t in T}; m=100*sum(W.values())/len(T); x=sorted(100*sum(W[t] for t in b)/len(T) for b in B); print(f'{nm:52s} {m:+.1f} pp [{x[500]:+.1f}, {x[19499]:+.1f}]')
M=lambda a,d,v:(lambda t:sum(D[a,d,v][f'{t}_r{r}'][0] for r in(0,1))/2)
mv=lambda f:(lambda t:sum(f(v)(t) for v in(5,10,15))/3)
for d in('fast','slow'):
    for v in SP: ci(f'ours - TurboVLA, both {d}, {v} cm/s',lambda t:M('ours',d,v)(t)-M('turbo',d,v)(t))
    ci(f'ours - TurboVLA, both {d}, mean moving',mv(lambda v:lambda t:M('ours',d,v)(t)-M('turbo',d,v)(t)))
for a in('ours','turbo'):
    for v in SP: ci(f'{a}: slow - fast, {v} cm/s',lambda t:M(a,'slow',v)(t)-M(a,'fast',v)(t))
    ci(f'{a}: (slow - fast) mean moving - still  [prereg]',lambda t:mv(lambda v:lambda t:M(a,'slow',v)(t)-M(a,'fast',v)(t))(t)-M(a,'slow',0)(t)+M(a,'fast',0)(t))
ci('both: (slow - fast) mean moving - still  [prereg]',lambda t:sum(mv(lambda v:lambda t:M(a,'slow',v)(t)-M(a,'fast',v)(t))(t)-M(a,'slow',0)(t)+M(a,'fast',0)(t) for a in('ours','turbo'))/2)
