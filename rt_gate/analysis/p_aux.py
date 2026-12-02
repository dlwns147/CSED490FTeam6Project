# E-0014 decision rule (experiments/E-0014/prereg.md): closed-loop gates on the no-swap runs (ns_*), aux increment D_r = C_{r,on}-C_{r,off}
# with a joint task-cluster bootstrap (all arms, cells, resets kept together), and the step-16 branching gate (sw vs ns, same state before 16).
import json,glob,sys,numpy as np,collections
G='/SSD/dl_imp_vla/rt/g367'; R={}
for f in glob.glob(f'{G}/*_*_s*_t*.json'):
    c,a,cell=f.split('/')[-1].split('_')[:3]; d=json.load(open(f)); t=d['args']['task']
    for r in d['rows']: R[(c,a,cell,t,r['ep'])]=r
print('rows',collections.Counter((k[0],k[1]) for k in R))
named=lambda r:r['xinst']['A'] if r['xinst']['instr']=='A' else r['xinst']['B']
hit=lambda r:float(r['xinst']['first_lift']==named(r))
tasks=sorted({k[3] for k in R}); eps=sorted({k[4] for k in R}); rng=np.random.default_rng(20261201); draws=[rng.choice(len(tasks),len(tasks)) for _ in range(20000)]
def Ct(a,t): return [hit(R[('ns',a,f's{l}A',t,e)])*hit(R[('ns',a,f's{l}B',t,e)]) for l in '01' for e in eps if ('ns',a,f's{l}A',t,e) in R and ('ns',a,f's{l}B',t,e) in R]
def Ht(a,t,l): return [hit(R[('ns',a,f's{l}{n}',t,e)]) for n in 'AB' for e in eps if ('ns',a,f's{l}{n}',t,e) in R]
def Nt(a,t): return [float(R[('ns',a,'s0A',t,e)]['ok']) for e in eps if ('ns',a,'s0A',t,e) in R]
post=lambda r:r['xinst']['B'] if r['xinst']['instr']=='A' else r['xinst']['A']
def Rt(a,t,cells): 
    v=[]
    for c in cells:
        for e in eps:
            k=('sw',a,c,t,e); kn=('ns',a,c,t,e)
            if k in R and kn in R: o=post(R[k]); v.append(float(R[k]['xinst']['first_lift']==o)-float(R[kn]['xinst']['first_lift']==o))
    return v
M=lambda fn:{t:fn(t) for t in tasks}
def stat(expr):  # expr: dict name->per-task lists; returns point and CI of a callable combining means over a draw
    pass
def mean_over(dct,idx): return np.mean(sum((dct[tasks[i]] for i in idx),[]))
arms=['r0on','r0off','r1on','r1off','bcall']; C={a:M(lambda t,a=a:Ct(a,t)) for a in arms}; N={a:M(lambda t,a=a:Nt(a,t)) for a in arms}
H={(a,l):M(lambda t,a=a,l=l:Ht(a,t,l)) for a in arms for l in '01'}
def ci(f):
    pt=f(range(len(tasks))); bs=[f(d) for d in draws]; return round(float(pt),3),np.round(np.percentile(bs,[2.5,97.5]),3).tolist()
for a in arms:
    print(a,'C',ci(lambda i:mean_over(C[a],i)),'H L0',ci(lambda i:mean_over(H[(a,'0')],i))[0],'H L1',ci(lambda i:mean_over(H[(a,'1')],i))[0],'nominal-A',ci(lambda i:mean_over(N[a],i))[0],
          'no-lift',sum(r['xinst']['first_lift'] is None for k,r in R.items() if k[0]=='ns' and k[1]==a))
dC=ci(lambda i:mean_over(C['r0on'],i)-mean_over(C['r1on'],i)); dN=ci(lambda i:mean_over(N['r0on'],i)-mean_over(N['bcall'],i))
D0=ci(lambda i:mean_over(C['r0on'],i)-mean_over(C['r0off'],i)); D1=ci(lambda i:mean_over(C['r1on'],i)-mean_over(C['r1off'],i))
IX=ci(lambda i:(mean_over(C['r0on'],i)-mean_over(C['r0off'],i))-(mean_over(C['r1on'],i)-mean_over(C['r1off'],i)))
print('C r0on - r1on',dC,'| nominal r0on - BCall',dN,'| D0',D0,'| D1',D1,'| D0-D1',IX)
c0=ci(lambda i:mean_over(C['r0on'],i))[0]; h0=[ci(lambda i:mean_over(H[('r0on',l)],i)) for l in '01']
qual=c0>=0.60 and all(h[0]>=0.75 and h[1][0]>0.5 for h in h0) and dC[0]>=0.15 and dC[1][0]>0 and dN[1][0]>-0.05
print('closed-loop qualification',qual,'| aux increment (D0>=0.10 LB>0 and D0-D1 LB>0)',D0[0]>=0.10 and D0[1][0]>0 and IX[1][0]>0)
AW,TW=['s0A','s1B'],['s0B','s1A']
Ra={a:M(lambda t,a=a:Rt(a,t,AW)) for a in arms[:4]}; Rw={a:M(lambda t,a=a:Rt(a,t,TW)) for a in arms[:4]}
for a in arms[:4]: print(a,'R_away',ci(lambda i:mean_over(Ra[a],i)),'R_toward',ci(lambda i:mean_over(Rw[a],i)))
g1=ci(lambda i:mean_over(Ra['r0on'],i)-mean_over(Ra['r0off'],i)); g2=ci(lambda i:(mean_over(Ra['r0on'],i)-mean_over(Rw['r0on'],i))-(mean_over(Ra['r0off'],i)-mean_over(Rw['r0off'],i)))
print('step-16 gate rho0: aux on-off R_away',g1,'| aux on-off (R_away - R_toward)',g2,'| PASS',g1[1][0]>0 and g2[1][0]>0)
