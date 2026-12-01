# P-CONF gate (QUEUE 2026-12-01, Codex round 18): sim P-XINST protocol on init 30-34 for heads r1 / r05 / r0 and deployed BCall (g349).
import json,glob,numpy as np,collections
G='/SSD/dl_imp_vla/rt/g349'; ARMS=['r1','r05','r0','bcall']; R={}
for a in ARMS:
    for f in glob.glob(f'{G}/{a}_s*_t*.json'):
        d=json.load(open(f)); t=d['args']['task']; cell=f.split('/')[-1].split('_')[1]
        for r in d['rows']: R[(a,t,cell,r['ep'])]=r
named=lambda r:r['xinst']['A'] if r['xinst']['instr']=='A' else r['xinst']['B']
def hit(r): return float(r['xinst']['first_lift']==named(r))
tasks=sorted({k[1] for k in R}); eps=sorted({k[3] for k in R}); rng=np.random.default_rng(20261201); draws=[rng.choice(len(tasks),len(tasks)) for _ in range(20000)]
def per_task(f):  # f(arm,t) -> list of values
    return lambda a:{t:f(a,t) for t in tasks}
def H(a,t,lay): return [hit(R[(a,t,f's{lay}{n}',e)]) for n in 'AB' for e in eps if (a,t,f's{lay}{n}',e) in R]
def C(a,t): return [hit(R[(a,t,f's{lay}A',e)])*hit(R[(a,t,f's{lay}B',e)]) for lay in '01' for e in eps if (a,t,f's{lay}A',e) in R and (a,t,f's{lay}B',e) in R]
def NOM(a,t): return [float(R[(a,t,'s0A',e)]['ok']) for e in eps if (a,t,'s0A',e) in R]
def stat(fn,a,b=None):
    A={t:fn(a,t) for t in tasks}; Bv={t:fn(b,t) for t in tasks} if b else None
    pt=np.mean(sum(A.values(),[]))-(np.mean(sum(Bv.values(),[])) if b else 0)
    bs=[np.mean(sum((A[tasks[i]] for i in dr),[]))-(np.mean(sum((Bv[tasks[i]] for i in dr),[])) if b else 0) for dr in draws]
    return round(float(pt),3),np.round(np.percentile(bs,[2.5,97.5]),3).tolist()
for a in ARMS:
    print(a,'H orig',stat(lambda x,t:H(x,t,'0'),a),'H swap',stat(lambda x,t:H(x,t,'1'),a),'C',stat(C,a),'nominal-A success',stat(NOM,a))
    fl=collections.Counter(('named' if hit(r) else ('none' if r['xinst']['first_lift'] is None else 'other')) for k,r in R.items() if k[0]==a); print('   first-lift outcomes',dict(fl))
c1,c05,c0=(stat(C,a)[0] for a in ('r1','r05','r0')); dC=stat(C,'r0','r1'); dN=stat(NOM,'r0','bcall')
H00,H01=stat(lambda x,t:H(x,t,'0'),'r0'),stat(lambda x,t:H(x,t,'1'),'r0')
ok=(c1<=c05<=c0) and dC[0]>=0.15 and dC[1][0]>0 and c0>=0.60 and H00[0]>=0.75 and H00[1][0]>0.5 and H01[0]>=0.75 and H01[1][0]>0.5 and dN[1][0]>-0.05
print('C1 %.3f C05 %.3f C0 %.3f | C0-C1 %s | nominal r0-bcall %s | ADVANCE %s'%(c1,c05,c0,dC,dN,ok))
