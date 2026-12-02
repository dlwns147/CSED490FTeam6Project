# P-DCAD gate (QUEUE 2026-12-01 20:39, Codex round 18): delay-compensated labels (treatment = pi0.5 chunk at o_{t+2}) vs. control (at o_t),
# same frames; fresh moving-belt Spatial cells (10 tasks x 10 resets, seed 9100, init 0-9) at delay 0 and delay 2 (g351).
import json,glob,numpy as np
G='/SSD/dl_imp_vla/rt/g351'; R={}
for f in glob.glob(f'{G}/*_d*_sc*_t*.json'):
    b=f.split('/')[-1].split('_'); arm,d=b[0],b[1]; dd=json.load(open(f)); t=dd['args']['task']
    for r in dd['rows']: R[(arm,d,t,r['ep'])]=r
tasks=sorted({k[2] for k in R}); eps=sorted({k[3] for k in R}); rng=np.random.default_rng(20261201); draws=[rng.choice(len(tasks),len(tasks)) for _ in range(20000)]
S=lambda arm,d,t:np.mean([float(R[(arm,d,t,e)]['ok']) for e in eps if (arm,d,t,e) in R])
def per(fn): return np.array([fn(t) for t in tasks])
D0=per(lambda t:S('trt','d0',t)-S('ctl','d0',t)); D2=per(lambda t:S('trt','d2',t)-S('ctl','d2',t)); I=D2-D0
def ci(x): return round(float(x.mean()),3),np.round(np.percentile([x[dr].mean() for dr in draws],[2.5,97.5]),3).tolist()
print('rows',len(R))
for arm in ('ctl','trt'):
    for d in ('d0','d2'):
        rs=[R[k] for k in R if k[0]==arm and k[1]==d]
        lift=[r for r in rs if r.get('t_lift') is not None]; fc=[r['first_close']['d'].get(r['target']) for r in rs if r.get('first_close') and r['first_close'].get('d') and r.get('target') in r['first_close']['d']]
        print(f'{arm} {d}: success {sum(r["ok"] for r in rs)}/{len(rs)} | lifted {len(lift)} | success|lift {sum(r["ok"] for r in lift)}/{len(lift)} | first-close target dist median {np.median(fc)*100:.1f} cm (n {len(fc)}) | success median steps {np.median([r["t"] for r in rs if r["ok"]]) if any(r["ok"] for r in rs) else None}')
d0,d2,ii=ci(D0),ci(D2),ci(I); print('Delta0',d0,'Delta2',d2,'interaction',ii)
print('ADVANCE',d2[0]>=0.08 and d2[1][0]>0 and ii[1][0]>0 and d0[1][0]>-0.05)
# discordant pairs at d2
for d in ('d0','d2'):
    w=sum(1 for t in tasks for e in eps if (('trt',d,t,e) in R and ('ctl',d,t,e) in R) and R[('trt',d,t,e)]['ok'] and not R[('ctl',d,t,e)]['ok'])
    l=sum(1 for t in tasks for e in eps if (('trt',d,t,e) in R and ('ctl',d,t,e) in R) and not R[('trt',d,t,e)]['ok'] and R[('ctl',d,t,e)]['ok'])
    print(d,'discordant trt-only',w,'ctl-only',l)
