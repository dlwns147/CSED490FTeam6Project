# P-MIX gate 2 (QUEUE 2026-12-02 01:34, Codex round 23): closed-loop sim P-XINST on pinned fresh resets init 50-54 (g356); round-20 rule. Derived from p_conf2.py.
# protocol at fresh resets init 40-44 (g352), plus frozen BCall on the nominal-A cells. Rule pre-registered before any g352 output was read.
import json,glob,sys,numpy as np,collections
G=sys.argv[1]; ARMS=sys.argv[2].split(',') if len(sys.argv)>2 else ['mxr1','mxu','bcall']; R1,R0=ARMS[0],ARMS[1]; R={}  # arms: control (rho=1), candidate, bcall
for a in ARMS:
    for f in glob.glob(f'{G}/{a}_s*_t*.json'):
        d=json.load(open(f)); t=d['args']['task']; cell=f.split('/')[-1].split('_')[1]
        for r in d['rows']: R[(a,t,cell,r['ep'])]=r
named=lambda r:r['xinst']['A'] if r['xinst']['instr']=='A' else r['xinst']['B']
def hit(r): return float(r['xinst']['first_lift']==named(r))
def inbasket(r,o):  # descriptive named placement: object's final xy within 7 cm of the basket and above the basket's base
    f=r['xinst']['fin']; b=f['basket_1']; p=f[o]; return float(np.hypot(p[0]-b[0],p[1]-b[1])<0.07 and p[2]>b[2])
tasks=sorted({k[1] for k in R}); eps=sorted({k[3] for k in R}); rng=np.random.default_rng(20261201); draws=[rng.choice(len(tasks),len(tasks)) for _ in range(20000)]
def H(a,t,lay): return [hit(R[(a,t,f's{lay}{n}',e)]) for n in 'AB' for e in eps if (a,t,f's{lay}{n}',e) in R]
def C(a,t): return [hit(R[(a,t,f's{lay}A',e)])*hit(R[(a,t,f's{lay}B',e)]) for lay in '01' for e in eps if (a,t,f's{lay}A',e) in R and (a,t,f's{lay}B',e) in R]
def NOM(a,t): return [float(R[(a,t,'s0A',e)]['ok']) for e in eps if (a,t,'s0A',e) in R]
def NPL(a,t): return [inbasket(R[(a,t,c,e)],named(R[(a,t,c,e)])) for c in ('s0A','s0B','s1A','s1B') for e in eps if (a,t,c,e) in R]
def stat(fn,a,b=None):
    A={t:fn(a,t) for t in tasks}; Bv={t:fn(b,t) for t in tasks} if b else None
    pt=np.mean(sum(A.values(),[]))-(np.mean(sum(Bv.values(),[])) if b else 0)
    bs=[np.mean(sum((A[tasks[i]] for i in dr),[]))-(np.mean(sum((Bv[tasks[i]] for i in dr),[])) if b else 0) for dr in draws]
    return round(float(pt),3),np.round(np.percentile(bs,[2.5,97.5]),3).tolist()
print('rows',collections.Counter(k[0] for k in R))
for a in ARMS:
    print(a,'H orig',stat(lambda x,t:H(x,t,'0'),a),'H swap',stat(lambda x,t:H(x,t,'1'),a),'C',stat(C,a),'named placement',stat(NPL,a))
    print(a,'nominal-A success',stat(NOM,a))
    for c in ('s0A','s0B','s1A','s1B'):
        rs=[r for k,r in R.items() if k[0]==a and k[2]==c]
        if not rs: continue
        fl=collections.Counter('none' if r['xinst']['first_lift'] is None else 'A' if r['xinst']['first_lift']==r['xinst']['A'] else 'B' if r['xinst']['first_lift']==r['xinst']['B'] else 'other' for r in rs)
        slot=np.mean([r['xinst']['first_lift']==(r['xinst']['A'] if c[1]=='0' else r['xinst']['B']) for r in rs])  # trained-slot occupant: A's nominal slot holds A in layout 0, B in layout 1
        print('   %s n %d first lift %s | trained-slot occupant %.2f | named placement %.2f'%(c,len(rs),dict(fl),slot,np.mean([inbasket(r,named(r)) for r in rs])))
# calibration of the descriptive placement score against the environment flag on instruction-A rows
cal=[(inbasket(r,r['xinst']['A']),float(r['ok'])) for k,r in R.items() if r['xinst']['instr']=='A']; print('placement score vs env flag on A rows: agree %d/%d'%(sum(x==y for x,y in cal),len(cal)))
if all(any(k[0]==a for k in R) for a in (R1,R0,'bcall')):
    c1,c0=stat(C,R1)[0],stat(C,R0)[0]; dC=stat(C,R0,R1); dN=stat(NOM,R0,'bcall')
    H00,H01=stat(lambda x,t:H(x,t,'0'),R0),stat(lambda x,t:H(x,t,'1'),R0)
    adv=dC[0]>=0.15 and dC[1][0]>0 and c0>=0.60 and H00[0]>=0.75 and H00[1][0]>0.5 and H01[0]>=0.75 and H01[1][0]>0.5 and dN[1][0]>-0.05
    dN1=stat(NOM,R1,'bcall'); comp=dN[1][0]>-0.05 and dN1[1][0]>-0.05  # registered prerequisite: nominal competence retained in BOTH trained arms
    print('C1 %.3f C0 %.3f | C0-C1 %s | nominal-A candidate-bcall %s, control-bcall %s | ADVANCE %s | nominal competence retained in both arms %s | material-benefit excluded %s'%(c1,c0,dC,dN,dN1,adv,comp,comp and dC[1][1]<0.10))
    for a in ARMS: print('   no certified first lift',a,sum(R[k]['xinst']['first_lift'] is None for k in R if k[0]==a),'of',sum(k[0]==a for k in R))
