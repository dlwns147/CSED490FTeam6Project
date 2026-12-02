# E-0016 scorer (prereg experiments/E-0016): named first lift H (orig -> bowl_1, cf -> bowl_2), C (both on the same reset), named placement
# on the plate (fin_all), nominal success; accepted tasks primary (1,3,5,6,7,9), rejected (0,2,4,8) = transfer; task-cluster bootstrap 20k.
import json,glob,numpy as np,collections
G='/SSD/dl_imp_vla/rt/g371'; ACC=[1,3,5,6,7,9]; TR=[0,2,4,8]; R={}
for f in glob.glob(f'{G}/*_*_t*.json'):
    a,ins,t=f.split('/')[-1][:-5].split('_'); t=int(t[1:])
    for r in json.load(open(f))['rows']: R[(a,ins,t,r['ep'])]=r
tgt=lambda ins:'akita_black_bowl_1' if ins=='orig' else 'akita_black_bowl_2'
def first(r):
    rise=r['rise']; top=max(rise,key=rise.get); return top if rise[top]>0.02 else None
def placed(r,o):
    fa=r['fin_all']; b=np.array(fa[o]); p=np.array(fa['plate_1']); return float(np.hypot(*(b[:2]-p[:2]))<0.07 and b[2]>p[2])
rng=np.random.default_rng(20261201)
def ci(per,tasks,b=None):
    f=lambda idx:np.mean(sum((per[tasks[i]] for i in idx),[]))-(np.mean(sum((b[tasks[i]] for i in idx),[])) if b else 0)
    d=[rng.choice(len(tasks),len(tasks)) for _ in range(20000)]; return round(float(f(range(len(tasks)))),3),np.round(np.percentile([f(x) for x in d],[2.5,97.5]),3).tolist()
eps=sorted({k[3] for k in R})
def H(a,ins,t): return [float(first(R[(a,ins,t,e)])==tgt(ins)) for e in eps if (a,ins,t,e) in R]
def C(a,t): return [float(first(R[(a,'orig',t,e)])==tgt('orig') and first(R[(a,'cf',t,e)])==tgt('cf')) for e in eps if (a,'orig',t,e) in R and (a,'cf',t,e) in R]
def N(a,t): return [float(R[(a,'orig',t,e)]['ok']) for e in eps if (a,'orig',t,e) in R]
def PL(a,ins,t): return [placed(R[(a,ins,t,e)],tgt(ins)) for e in eps if (a,ins,t,e) in R]
for grp,T in (('accepted',ACC),('transfer',TR)):
    print('==',grp)
    for a in ('x0','x1','bc'):
        print(a,'C',ci({t:C(a,t) for t in T},T),'H orig',ci({t:H(a,'orig',t) for t in T},T)[0],'H cf',ci({t:H(a,'cf',t) for t in T},T)[0],'placed cf',ci({t:PL(a,'cf',t) for t in T},T)[0],'nominal',ci({t:N(a,t) for t in T},T)[0],
              'cf first lifts',dict(collections.Counter(str(first(R[k])) for k in R if k[0]==a and k[1]=='cf' and k[2] in T)))
T=ACC; c0=ci({t:C('x0',t) for t in T},T); d=ci({t:C('x0',t) for t in T},T,{t:C('x1',t) for t in T}); ho=ci({t:H('x0','orig',t) for t in T},T); hc=ci({t:H('x0','cf',t) for t in T},T); dn=ci({t:N('x0',t) for t in T},T,{t:N('bc',t) for t in T})
print('C0',c0,'C0-C1',d,'H orig',ho,'H cf',hc,'nominal x0-BCall',dn)
print('QUALIFIES',c0[0]>=0.60 and d[0]>=0.15 and d[1][0]>0 and ho[0]>=0.75 and ho[1][0]>0.5 and hc[0]>=0.75 and hc[1][0]>0.5 and dn[1][0]>-0.05)
