# E-0032 arm sets under one teacher-compute cap. python build_sets.py POOL_DIR REC_DIR OUT_DIR MANIFEST(all.jobs order file list) 
# Teacher compute unit = pi0.5 label queries = labelled frames (pool: every frame of a student rollout is labelled once; recovery: every frame from the takeover step
# on of EVERY replay branch, successful or not, is a teacher query). Pool P = all collected frames in manifest order (jobs file order, then episode, then frame).
# R compute = common + recovery queries ; C compute = common + extra pool frames. Rc = recovery queries; common = first (N - Rc) pool frames; C extra = the last Rc pool frames.
# Outputs: OUT/C/dagger_E32_C/*.npz (all N pool frames), OUT/R/dagger_E32_R/*.npz (common + accepted recovery segments), OUT/sets.json (counts, per task).
import numpy as np,glob,os,sys,json,collections
pool,rec,out,man=sys.argv[1:5]
order=[os.path.basename(l.split('--out ')[1].strip())[:-5] for l in open(man) if '--out' in l]
keys=('F','st','act','lbl','tk')
def sub(z,m,tag):
    e=z['ep'][m]; u=np.unique(e); ne=np.searchsorted(u,e); d={k:z[k][m] for k in keys if k in z.files}
    oko=z['ok']; eo=np.unique(z['ep']); okm={x:oko[i] for i,x in enumerate(eo)}
    return dict(ep=ne,ok=np.array([okm[x] for x in u],bool),task=z['task'],desc=z['desc'],xinst=z['xinst'],**d)
P=[]; 
for nm in order:
    f=f'{pool}/{nm}.npz'
    if os.path.exists(f): z=np.load(f,allow_pickle=True); P.append((nm,z,len(z['ep'])))
N=sum(n for _,_,n in P)
# recovery
Rn=collections.Counter(); att=collections.Counter(); suc=collections.Counter(); sfr=collections.Counter(); RS=[]
for f in sorted(glob.glob(rec+'/r_*.npz')):
    z=np.load(f,allow_pickle=True); t=int(z['task']); tk=z['tk']; q=int(tk.sum()); Rn[t]+=q; att[t]+=1
    ok=bool(z['ok'][0]); 
    if ok and q>0: suc[t]+=1; sfr[t]+=q; RS.append((os.path.basename(f),sub(z,tk,'r')))
Rc=sum(Rn.values()); assert Rc<=N, ('recovery queries exceed pool',Rc,N)
common=N-Rc
for arm in ('C','R'): os.makedirs(f'{out}/{arm}/dagger_E32_{arm}',exist_ok=True)
pos=0; cf=collections.Counter(); xf=collections.Counter()
for nm,z,n in P:
    idx=np.arange(n)+pos; pos+=n; t=int(z['task'])
    m_c=idx<common; m_x=~m_c
    np.savez(f'{out}/C/dagger_E32_C/{nm}.npz',**sub(z,np.ones(n,bool),'c'))
    if m_c.any(): np.savez(f'{out}/R/dagger_E32_R/{nm}.npz',**sub(z,m_c,'c')); cf[t]+=int(m_c.sum())
    xf[t]+=int(m_x.sum())
for nm,d in RS: np.savez(f'{out}/R/dagger_E32_R/{nm}',**d)
tasks=sorted(set(Rn)|set(cf)|set(xf))
S=dict(pool_frames=N,pool_files=len(P),teacher_queries_recovery=Rc,common_frames=common,C_extra_frames=N-common,C_total_labels=N,R_total_labels=common+sum(sfr.values()),R_recovery_frames_accepted=sum(sfr.values()),
  recovery_attempts=sum(att.values()),recovery_successes=sum(suc.values()),tasks_with_accepted=len([t for t in suc if suc[t]>0]),
  per_task={int(t):dict(attempts=att[t],successes=suc[t],rec_queries=Rn[t],rec_frames_kept=sfr[t],common=cf[t],C_extra=xf[t]) for t in tasks})
json.dump(S,open(out+'/sets.json','w'),indent=1); print(json.dumps({k:v for k,v in S.items() if k!='per_task'}))
