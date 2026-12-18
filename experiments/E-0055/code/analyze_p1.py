# usage: python code/analyze_p1.py RAWDIR OUT_PREFIX   (RAWDIR holds e_p<id>.json from the instrumented run)
import json,glob,sys,os,numpy as np
raw,out=sys.argv[1],sys.argv[2]; base_dir='../E-0032/results/eval/base/' if os.path.isdir('../E-0032') else 'experiments/E-0032/results/eval/base/'
pu={}
for l in open(base_dir+'../../per_unit.jsonl'):
    d=json.loads(l)
    if d['group']=='base' and d.get('split')=='plus': pu[int(d['unit'].split('_')[0][1:])]=d['by']['task']
def phase(tr,z0,t0):
    st='approach'; trel=None; res={}
    for r in tr:
        t,oz,g=r[0],r[3],r[7]
        if st=='approach' and g>0: st='grasp'
        elif st=='grasp' and g<=0: st='approach'
        if st=='grasp' and oz>z0+0.02: st='transport'
        elif st=='transport' and g<=0: st='release'; trel=t
        elif st=='release' and t-trel>20: st='later'
        res[t]=st
    return res.get(t0,'?')
C=[]
for f in sorted(glob.glob(raw+'/e_p*.json')):
    t=int(f.split('e_p')[1][:-5]); d=json.load(open(f)); r=d['rows'][0]; e=r['e45']; b=json.load(open(base_dir+f'e_p{t}.json'))['rows'][0]
    pl=e['plans']; ph=phase(r['tr'],r['z0'],e['first'][0]) if e['first'] else None
    fd=None
    if e['first']:
        for p in pl: pass
    C.append(dict(cell=t,task=pu[t],ok=bool(r['ok']),base_ok=bool(b['ok']),same_t=(r['t']==b['t']),same_ninf=(r['ninf']==b['ninf']),t=r['t'],ninf=r['ninf'],ticks=e['ticks'],ndiff=len(e['diff']),nplans_diff=sum(1 for p in pl if p['ndiffH']>0),first=e['first'],phase=ph,first_vals=(e['diff'][0] if e['diff'] else None),
        ident_all=all(p['ident_equal'] and p['arm_kept'] for p in pl),natdec_ne=e['nat_ne'],replay_all=all(p['replay_equal'] for p in pl if 'replay_equal' in p),replay_n=sum(1 for p in pl if 'replay_equal' in p),
        ms_n=float(np.mean([p['ms_n'] for p in pl])),ms_a=float(np.mean([p['ms_a'] for p in pl])),nplans=len(pl)))
with open(out+'_cells.jsonl','w') as fo:
    for c in C: fo.write(json.dumps(c)+'\n')
n=len(C); S=[c for c in C if c['ok']]; X=[c for c in S if c['ndiff']>0]; X3=[c for c in S if c['ndiff']>=3]
from math import comb
def cp_upper(k,n,a=0.05):   # one-sided 95% Clopper-Pearson upper bound
    if k>=n: return 1.0
    lo,hi=k/n,1.0
    for _ in range(100):
        m=(lo+hi)/2; cdf=sum(comb(n,i)*m**i*(1-m)**(n-i) for i in range(k+1))
        if cdf>a: lo=m
        else: hi=m
    return hi
tasks=sorted(set(c['task'] for c in C)); rng=np.random.RandomState(20261201)
def boot(sel):
    cnt={t:sum(1 for c in sel if c['task']==t) for t in tasks}; cells={t:sum(1 for c in C if c['task']==t) for t in tasks}
    v=[]
    for _ in range(20000):
        dr=rng.choice(tasks,len(tasks)); v.append(sum(cnt[t] for t in dr)/sum(cells[t] for t in dr))
    return float(np.percentile(v,95))
res=dict(n_cells=n,native_succ=len(S),native_succ_base=sum(c['base_ok'] for c in C),exposed=len(X),exposed_ge3ticks=len(X3),
 by_task={str(t):dict(cells=sum(1 for c in C if c['task']==t),succ=sum(1 for c in S if c['task']==t),exposed=sum(1 for c in X if c['task']==t)) for t in tasks},
 cp_upper_E_over_n=cp_upper(len(X),n),cp_upper_cells=cp_upper(len(X),n)*n,boot_upper_E_over_n=boot(X),boot_upper_cells=boot(X)*n,
 cp_upper_ge3=cp_upper(len(X3),n)*n,
 phase_first={p:sum(1 for c in X if c['phase']==p) for p in sorted(set(c['phase'] for c in X))},
 repro_ok_same=sum(1 for c in C if c['ok']==c['base_ok']),repro_t_same=sum(1 for c in C if c['same_t']),repro_ninf_same=sum(1 for c in C if c['same_ninf']),
 ident_all=all(c['ident_all'] for c in C),natdec_ne=sum(c['natdec_ne'] for c in C),replay_checked=sum(c['replay_n'] for c in C),replay_all=all(c['replay_all'] for c in C),
 ms_native=float(np.mean([c['ms_n'] for c in C])),ms_alt=float(np.mean([c['ms_a'] for c in C])),
 ticks_succ=int(sum(c['ticks'] for c in S)),diff_ticks_succ=int(sum(c['ndiff'] for c in S)))
json.dump(res,open(out+'_summary.json','w'),indent=1); print(json.dumps(res,indent=1))
