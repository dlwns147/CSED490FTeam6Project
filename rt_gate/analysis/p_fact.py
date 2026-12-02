# E-0012 analysis (prereg experiments/E-0012): FACT (BCall speed x ExpertP heading, BCall z/rot/grip) vs SPEEDCTL (same planar, ExpertP z/rot/grip)
# vs frozen BCall. Primary: Delta_1A = FACT - SPEEDCTL unconditional named-first-lift rate on 1A, paired by (task, reset), task-cluster bootstrap.
import json,glob,sys,numpy as np,collections
G=sys.argv[1] if len(sys.argv)>1 else '/SSD/dl_imp_vla/rt/g365'; R={}
for f in glob.glob(f'{G}/*_s*_t*.json'):
    a,cell=f.split('/')[-1].split('_')[:2]; d=json.load(open(f)); t=d['args']['task']
    for r in d['rows']: R[(a,cell,t,r['ep'])]=r
print('rows',collections.Counter(k[0] for k in R))
named=lambda r:r['xinst']['A'] if r['xinst']['instr']=='A' else r['xinst']['B']
hit=lambda r:float(r['xinst']['first_lift']==named(r))
def inb(r):
    f=r['xinst']['fin']; b=f['basket_1']; p=f[named(r)]; return float(np.hypot(p[0]-b[0],p[1]-b[1])<0.07 and p[2]>b[2])
tasks=sorted({k[2] for k in R}); eps=sorted({k[3] for k in R}); rng=np.random.default_rng(20261201); draws=[rng.choice(len(tasks),len(tasks)) for _ in range(20000)]
def per(a,cell,fn): return {t:[fn(R[(a,cell,t,e)]) for e in eps if (a,cell,t,e) in R] for t in tasks}
def ci(A,B=None):
    f=lambda idx:np.mean(sum((A[tasks[i]] for i in idx),[]))-(np.mean(sum((B[tasks[i]] for i in idx),[])) if B else 0)
    return round(float(f(range(len(tasks)))),3),np.round(np.percentile([f(d) for d in draws],[2.5,97.5]),3).tolist()
for a in ('fact','spd','bc'):
    print(a,{c:ci(per(a,c,hit))[0] for c in ('s0A','s0B','s1A','s1B')},'named first lift | placement',{c:ci(per(a,c,inb))[0] for c in ('s0A','s0B','s1A','s1B')},
          '| no lift',sum(r['xinst']['first_lift'] is None for k,r in R.items() if k[0]==a),'| nominal-A env success',ci(per(a,'s0A',lambda r:float(r['ok']))))
f1=ci(per('fact','s1A',hit)); d1=ci(per('fact','s1A',hit),per('spd','s1A',hit)); dn=ci(per('fact','s0A',lambda r:float(r['ok'])),per('bc','s0A',lambda r:float(r['ok'])))
print('FACT 1A named first lift',f1,'| Delta_1A FACT-SPEEDCTL',d1,'| nominal-A FACT-BCall',dn)
print('PASS',f1[0]>=0.60 and d1[0]>=0.15 and d1[1][0]>0 and dn[1][0]>-0.05,'| INVALIDATED',f1[1][1]<0.40 or d1[1][1]<0.10)
for a in ('fact','spd'):
    fc=[r['first_close']['d'][r['xinst']['first_lift'] or named(r)] for k,r in R.items() if k[0]==a and r.get('first_close') and (r['xinst']['first_lift'] or named(r)) in r['first_close']['d']]
    print(a,'first-close distance to (lifted or named) object median %.3f m'%np.median(fc),'| success-ep median length',np.median([r['t'] for k,r in R.items() if k[0]==a and r['ok']] or [np.nan]))
