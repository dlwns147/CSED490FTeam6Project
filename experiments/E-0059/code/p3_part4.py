# E-0059 p3 part 4: one action count for both runners, applied to the two recorded 210-cell runs (g359 adapted TurboVLA, g379 ours), from p3_ext_g359_g379.json
import json,collections,numpy as np
P='experiments/E-0059/results/probes/'; d=json.load(open(P+'inputs/p3_ext_g359_g379.json')); out=[]; pr=lambda *a: out.append(' '.join(str(x) for x in a))
R={r:{x['task']:x for x in d.values() if x['run']==r} for r in ('g359','g379')}
res={}
for r,name in (('g359','adapted TurboVLA (rival)'),('g379','ours')):
    v=list(R[r].values()); ok=[x for x in v if x['ok']]; bad=[x for x in v if not x['ok']]
    A=np.array([x['acts'] for x in v]); H=np.array([x['holds'] for x in v]); T=np.array([x['t'] for x in v])
    pr(f'## {name} ({r}): runner args {v[0]["args"]}')
    pr(f'- episodes {len(v)}; ok {len(ok)}; t = acts + holds in {sum(x["t"]==x["acts"]+x["holds"] for x in v)} of {len(v)}; max acts {A.max()}; max ticks {T.max()}')
    pr(f'- successes: acts min/median/max {min(x["acts"] for x in ok)}/{int(np.median([x["acts"] for x in ok]))}/{max(x["acts"] for x in ok)}; ticks median {int(np.median([x["t"] for x in ok]))} (holds median {int(np.median([x["holds"] for x in ok]))}); success with acts >= 280: {sum(x["acts"]>=280 for x in ok)}; success with t_ok != t: {sum(x["t_ok"]!=x["t"] for x in ok)}')
    pr(f'- failures: acts == 280: {sum(x["acts"]==280 for x in bad)} of {len(bad)}; ticks min/median/max {min(x["t"] for x in bad)}/{int(np.median([x["t"] for x in bad]))}/{max(x["t"] for x in bad)}; failures with acts < 280: {sum(x["acts"]<280 for x in bad)}')
    pr(f'- ticks per executed action: mean {float((T.sum()/A.sum())):.2f}; holds per decision (holds/ninf) mean {float(H.sum()/sum(x["ninf"] for x in v)):.2f}')
    res[r]=dict(ok_acts=[x['acts'] for x in ok],ok_ticks=[x['t_ok'] for x in ok])
    for cap in (280,):
        pr(f'- rescored: success = ok and executed actions <= {cap}: {sum(x["ok"] and x["acts"]<=cap for x in v)} (recorded {len(ok)}); success = ok and ticks <= 282: {sum(x["ok"] and x["t"]<=282 for x in v)}; ok and ticks <= 880: {sum(x["ok"] and x["t"]<=880 for x in v)}')
# paired outcome table under each rule
for rule,f in (('recorded / executed actions <= 280',lambda x:x['ok'] and x['acts']<=280),('ticks <= 282',lambda x:x['ok'] and x['t']<=282)):
    a={t:f(x) for t,x in R['g379'].items()}; b={t:f(x) for t,x in R['g359'].items()}; ks=sorted(a)
    c=collections.Counter((a[t],b[t]) for t in ks); pr(f'- rule "{rule}": ours {sum(a.values())}, rival {sum(b.values())}, both {c[(True,True)]}, only ours {c[(True,False)]}, only rival {c[(False,True)]}, neither {c[(False,False)]}, lead {100*(sum(a.values())-sum(b.values()))/len(ks):+.1f} points')
# time to success on cells both solve: ticks and executed actions
both=[t for t in R['g379'] if R['g379'][t]['ok'] and R['g359'][t]['ok']]
pr(f'- cells both solve ({len(both)}): median executed actions ours {np.median([R["g379"][t]["acts"] for t in both]):.0f}, rival {np.median([R["g359"][t]["acts"] for t in both]):.0f}; median ticks ours {np.median([R["g379"][t]["t"] for t in both]):.0f}, rival {np.median([R["g359"][t]["t"] for t in both]):.0f}; median first-success ticks ours {np.median([R["g379"][t]["t_ok"] for t in both]):.0f}, rival {np.median([R["g359"][t]["t_ok"] for t in both]):.0f}')
# decisions: executed actions per decision
for r in ('g359','g379'):
    v=list(R[r].values()); pr(f'- {r}: decisions per episode median {np.median([x["ninf"] for x in v]):.0f}; executed actions per decision median {np.median([x["acts"]/x["ninf"] for x in v]):.1f}; stored delay (steps) mean {np.mean([np.mean(x["dd"]) for x in v]):.2f}')
open(P+'p3_part4.md','w').write('\n'.join(out)); print('\n'.join(out))
