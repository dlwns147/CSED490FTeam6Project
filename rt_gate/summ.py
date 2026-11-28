# Summarises real-time runs per condition: success, lift rate, closest approach, time, with Wilson 95% intervals.
import json,glob,sys,re,numpy as np,collections
D=sys.argv[1]; G=collections.defaultdict(list); T=collections.defaultdict(dict)
for f in sorted(sum([glob.glob(x+'/*.json') for x in sys.argv[1:]],[])):
    j=json.load(open(f)); a=j['args']; k=(a['policy']+('npu' if a.get('npu') else '')+('/r'+str(int(a.get('rel',.005)*1000)) if a.get('rel',.005)!=.005 else '')+('/'+a['belt'] if a.get('belt','tri')!='tri' else ''),a['E'],a['d'],a['mode'],a['v'],a.get('nfe',8),a.get('ckpt','')[:12]); G[k]+=j['rows']; T[k][a['task']]=np.mean([r['ok'] for r in j['rows']])
def wil(p,n,z=1.96):
    c=(p+z*z/2/n)/(1+z*z/n); h=z*((p*(1-p)/n+z*z/4/n/n)**.5)/(1+z*z/n); return c-h,c+h
print(f"{'policy':8}{'E':>3}{'d':>4} {'mode':6}{'v':>4}{'n':>5}{'succ':>7} {'95%':>12}{'lift':>7}{'dmin':>7}{'t_ok':>6}{'holds':>6}{'nfe':>4}  per-task")
for k in sorted(G,key=lambda k:(k[0],k[6],k[4],k[2],k[3],k[1])):
    R=G[k]; n=len(R); p=np.mean([r['ok'] for r in R]); l=np.mean([r['t_lift'] is not None for r in R]); t=[r['t_ok'] for r in R if r['t_ok']]; lo,hi=wil(p,n)
    print(f"{k[0]:8}{k[1]:>3}{k[2]:>4} {k[3]:6}{k[4]:>4}{n:>5}{p:>7.2f} [{lo:.2f},{hi:.2f}]{l:>7.2f}{np.mean([r['dmin'] for r in R]):>7.3f}{(np.mean(t) if t else 0):>6.0f}{np.mean([r['holds'] for r in R]):>6.0f}{k[5]:>4} {k[6]:12} "+' '.join(f"{T[k].get(i,-1)*10:.0f}" if i in T[k] else '-' for i in range(10)))
