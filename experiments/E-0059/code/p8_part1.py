# E-0059 p8 part 1: success within a tick limit on the archived 210-cell pair (g379 ours, g359 rival) from inputs/p3_ext_g359_g379.json; t_ok = tick count at the first success flag (acts + holds, 1-based).
# labels family/base from inputs/universe.json. Weights: cell (all cells equal), family-equal (mean of 7 family means), base-equal (mean of 10 base means). Output: p8/part1.json, p8/part1.md
import json,collections,numpy as np
P='experiments/E-0059/results/probes/'; I=P+'inputs/'; d=json.load(open(I+'p3_ext_g359_g379.json')); U={v['task']:v for v in json.load(open(I+'universe.json'))['V']}
R={a:{v['task']:v for v in d.values() if v['run']==r} for a,r in (('ours','g379'),('rival','g359'))}
T=sorted(R['ours']); assert T==sorted(R['rival']) and len(T)==210
F=sorted({U[t]['family'] for t in T}); B=sorted({U[t]['base'] for t in T}); L=[]; pr=lambda *a: L.append(' '.join(str(x) for x in a)); res={}
LIM=[200,240,280,320,400,600,None]
def s(a,t,lim): v=R[a][t]; return int(bool(v['ok']) and (lim is None or v['t_ok']<=lim))
def w3(x):  # x: dict task->value ; returns cell, family-equal, base-equal means (percent)
    c=np.mean([x[t] for t in T]); f=np.mean([np.mean([x[t] for t in T if U[t]['family']==g]) for g in F]); b=np.mean([np.mean([x[t] for t in T if U[t]['base']==g]) for g in B]); return 100*c,100*f,100*b
# sanity: archive's t_ok vs acts/holds
for a in R:
    v=R[a].values(); ok=[x for x in v if x['ok']]
    assert all(x['t_ok'] is not None for x in ok) and all(x['t_ok']<=x['t'] for x in ok)
    pr(f'- {a}: ok {len(ok)}; t_ok = t in {sum(x["t_ok"]==x["t"] for x in ok)} of {len(ok)}; t = acts + holds in {sum(x["t"]==x["acts"]+x["holds"] for x in v)} of 210; max acts {max(x["acts"] for x in v)}; t_ok min/median/max {min(x["t_ok"] for x in ok)}/{int(np.median([x["t_ok"] for x in ok]))}/{max(x["t_ok"] for x in ok)}')
pr('\n## success by tick limit (ours / rival / lead, percent), three weightings; 14 s = 280 ticks of 50 ms')
pr('| limit (ticks) | ours n | rival n | only ours | only rival | both | neither | ours cell | rival cell | lead cell | lead family-equal | lead base-equal |\n|---|---|---|---|---|---|---|---|---|---|---|---|')
for lim in LIM:
    o={t:s('ours',t,lim) for t in T}; r={t:s('rival',t,lim) for t in T}; c=collections.Counter((o[t],r[t]) for t in T)
    wo,wr=w3(o),w3(r); res[str(lim)]=dict(ours=sum(o.values()),rival=sum(r.values()),only_ours=c[(1,0)],only_rival=c[(0,1)],both=c[(1,1)],neither=c[(0,0)],ours_w=wo,rival_w=wr,lead_w=[x-y for x,y in zip(wo,wr)])
    pr(f'| {lim if lim else "none (run cap 280 actions)"} | {sum(o.values())} | {sum(r.values())} | {c[(1,0)]} | {c[(0,1)]} | {c[(1,1)]} | {c[(0,0)]} | {wo[0]:.1f} | {wr[0]:.1f} | {wo[0]-wr[0]:.1f} | {wo[1]-wr[1]:.1f} | {wo[2]-wr[2]:.1f} |')
pr('\nNote: the run cap is 280 executed actions, so "none" and 600 / 400 for the rival are bounded by that cap (the rival hits 880 ticks at most).')
for lim in (280,None):
    pr(f'\n## by family and by base task at limit {lim if lim else "none"}: ours % / rival % / only ours / only rival (n per cell group)')
    pr('| group | n | ours % | rival % | only ours | only rival |\n|---|---|---|---|---|---|')
    for nm,G in [(g,[t for t in T if U[t]['family']==g]) for g in F]+[(g,[t for t in T if U[t]['base']==g]) for g in B]:
        o=[s('ours',t,lim) for t in G]; r=[s('rival',t,lim) for t in G]
        pr(f'| {nm} | {len(G)} | {100*np.mean(o):.1f} | {100*np.mean(r):.1f} | {sum(a>b for a,b in zip(o,r))} | {sum(a<b for a,b in zip(o,r))} |')
# where the rival's time goes
rv=list(R['rival'].values()); A=np.array([x['acts'] for x in rv]); H=np.array([x['holds'] for x in rv]); N=np.array([x['ninf'] for x in rv]); Tt=np.array([x['t'] for x in rv])
ov=list(R['ours'].values()); A2=np.array([x['acts'] for x in ov]); H2=np.array([x['holds'] for x in ov]); N2=np.array([x['ninf'] for x in ov])
pr(f'\n## where the time goes (all 210 episodes): rival actions {A.sum()}, holds {H.sum()} (share of ticks that are holds {H.sum()/(A.sum()+H.sum()):.3f}), decisions {N.sum()}, holds per decision {H.sum()/N.sum():.2f}, ticks per action {Tt.sum()/A.sum():.2f}; ours actions {A2.sum()}, holds {H2.sum()} (share {H2.sum()/(A2.sum()+H2.sum()):.3f}), holds per decision {H2.sum()/N2.sum():.2f}')
# rival misses at 280 and what happens later
tk=[x for x in rv if x['ok'] and x['t_ok']>280]; miss=[x for x in rv if not (x['ok'] and x['t_ok']<=280)]
pr(f'- rival misses at tick 280: {len(miss)}; of them success later (t_ok > 280): {len(tk)} (t_ok median {int(np.median([x["t_ok"] for x in tk]))}, min {min(x["t_ok"] for x in tk)}, max {max(x["t_ok"] for x in tk)}); never: {len(miss)-len(tk)}')
for lim in (320,400,600,800):
    pr(f'  - rival successes with t_ok in (280, {lim}]: {sum(1 for x in tk if x["t_ok"]<=lim)}')
pr(f'- rival successes at tick <= 280 only {sum(1 for x in rv if x["ok"] and x["t_ok"]<=280)}; t_ok of those: {sorted(x["t_ok"] for x in rv if x["ok"] and x["t_ok"]<=280)}')
pr(f'- rival ticks needed per success: median {int(np.median([x["t_ok"] for x in rv if x["ok"]]))} ticks = {np.median([x["t_ok"] for x in rv if x["ok"]])*0.05:.1f} s of robot time; ours median {int(np.median([x["t_ok"] for x in ov if x["ok"]]))} ticks = {np.median([x["t_ok"] for x in ov if x["ok"]])*0.05:.1f} s')
pr(f'- ours misses at tick 280: {sum(1 for x in ov if not (x["ok"] and x["t_ok"]<=280))}; success after tick 280: {sum(1 for x in ov if x["ok"] and x["t_ok"]>280)} (ours t_ok max {max(x["t_ok"] for x in ov if x["ok"])})')
# cells where the 280-tick and the 280-action scores differ (ours)
for a in R:
    pr(f'- {a}: score(ok, any tick) {sum(x["ok"] for x in R[a].values())}, score(t_ok<=280) {sum(s(a,t,280) for t in T)}; difference {sum(x["ok"] for x in R[a].values())-sum(s(a,t,280) for t in T)}')
# 14 s with tick convention: success at tick 279/280/281 contained
for a in R:
    tl=collections.Counter(x['t_ok'] for x in R[a].values() if x['ok'] and 270<=x['t_ok']<=290); pr(f'- {a}: successes with t_ok in 270..290: {dict(sorted(tl.items()))}')
json.dump(res,open(P+'p8/part1.json','w'),indent=1); open(P+'p8/part1.md','w').write('\n'.join(L)); print('\n'.join(L))
