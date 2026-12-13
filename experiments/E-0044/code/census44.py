# census of C failures on the 105 Plus cells from the per-tick logs (ptrace). usage: census44.py DIR_WITH_e_p*.pt.json.gz OUT_PREFIX
import sys,json,gzip,glob,os,collections,numpy as np
D,OUT=sys.argv[1],sys.argv[2]
W=10; MOVE=0.002   # stable window (ticks) and max displacement over it (m)
STATIC=('table','floor','wall','world')
def contacts_at(cev,T):   # contact pair set per tick from change events
    out=[];i=0;cur=[]
    for t in range(T):
        while i<len(cev) and cev[i][0]<=t: cur=cev[i][1]; i+=1
        out.append(set(tuple(p.split('|')) for p in cur))
    return out
def isstatic(n): return any(s in n for s in STATIC)
def analyse(d):
    T=len(d['ticks']); names=d['names']; pose=np.array(d['pose']); pred=d['pred']; goals=d['goals']; C=contacts_at(d['cev'],T)
    res=dict(goals=[' '.join(g) for g in goals],T=T,ok=d['rows'][0]['ok'])
    best=None; why={}
    for gi,g in enumerate(goals):
        if g[0] not in ('on','in','ontop'): continue
        o=g[1]
        if o not in names: why[gi]='object not tracked'; continue
        oi=names.index(o); p=[x[gi] for x in pred]; pos=pose[:,oi,:3]; st=None; reason='predicate never true'
        for t in range(T-W):
            if not all(p[t:t+W]): continue
            reason='true but robot touches/unsettled'
            if any(('robot0_base',o) in C[k] or (o,'robot0_base') in C[k] for k in range(t,t+W)): continue
            if np.abs(pos[t:t+W]-pos[t]).max()>MOVE: continue
            st=t; break
        if st is None: why[gi]=reason; continue
        if best is None or st<best[0]: best=(st,gi,o)
    if best is None: res['stable']=None; res['why']={res['goals'][k]:v for k,v in why.items()}; return res
    tau,gi,o=best; res.update(stable=dict(tick=tau,goal=res['goals'][gi],obj=o))
    others=[k for k in range(len(goals)) if k!=gi]
    res['other_goals_true_at_end']=[bool(pred[-1][k]) for k in others]
    res['pred_stays_true']=all(x[gi] for x in pred[tau:])
    res['pred_true_at_end']=bool(pred[-1][gi])
    S=set()
    for k in range(tau,tau+W):   # supports = non-robot bodies touching the object anywhere in the stable window
        for a,b in C[k]:
            if o in (a,b):
                x=b if a==o else a
                if x!='robot0_base': S.add(x)
    res['supports']=sorted(S); Sdyn={s for s in S if not isstatic(s)}
    direct=[];indirect=[]
    for t in range(tau+W,T):
        for a,b in C[t]:
            if o in (a,b):
                x=b if a==o else a
                if x not in S: direct.append((t,x))
            else:
                for s in Sdyn:
                    if s in (a,b):
                        y=b if a==s else a
                        if y!=o and not isstatic(y): indirect.append((t,s,y))
    res['direct_first']=direct[0] if direct else None; res['n_direct']=len(direct)
    res['indirect_first']=indirect[0] if indirect else None; res['n_indirect']=len(indirect)
    res['exposed_direct']=bool(direct); res['exposed_any']=bool(direct or indirect)
    return res
if __name__=='__main__':
    R={}
    for f in sorted(glob.glob(D+'/e_p*.pt.json.gz')):
        cell=os.path.basename(f)[2:].split('.')[0]; R[cell]=analyse(json.load(gzip.open(f,'rt')))
    json.dump(R,open(OUT+'_census.json','w'),indent=0); print(len(R),'cells')
