import json,glob,os,re,collections,numpy as np
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','results')
def load(d,prefix):
    out={};dup=[]
    for f in sorted(glob.glob(f'{R}/{d}/{prefix}_*_sc5000_t*.json')):
        m=re.match(rf'{prefix}_(\w+?)_sc(\d+)_t(\d+)\.json',os.path.basename(f))
        fam,seed,t=m.group(1),int(m.group(2)),int(m.group(3))
        j=json.load(open(f)); r=j['rows']
        k=(fam,t,seed)
        if k in out: dup.append(k)
        r0=r[0] if len(r)==1 else None
        out[k]=dict(ok=bool(r0['ok']) if r0 else None,lift=(r0 or {}).get('t_lift') is not None,
            n=len(r),lat=[x[3] for x in j.get('pi_ms') or []])
    return out,dup
new,d1=load('g379','pt'); old,d2=load('ref_g339','pibcallSp')
lnew,_=load('ref_g378','pt'); lold,_=load('ref_g378','bc')
fams=sorted({k[0] for k in new})
cov=dict(new_cells=len(new),old_cells=len(old),dups_new=d1,dups_old=d2,
 only_new=sorted(set(new)-set(old)),only_old=sorted(set(old)-set(new)),
 bad_status=[k for k,v in list(new.items())+list(old.items()) if v['ok'] is None],
 per_family_new={f:sum(k[0]==f for k in new) for f in fams})
keys=sorted(set(new)&set(old))
rows=[]
for k in keys:
    rows.append(dict(metric='success',group=k[0],unit=f'{k[0]}_t{k[1]}_s{k[2]}',new=int(new[k]['ok']),bcall=int(old[k]['ok']),
      new_lift=new[k]['lift'],bcall_lift=old[k]['lift'],by={'family':k[0]}))
rng=np.random.default_rng(20261201)
byf={f:[r for r in rows if r['group']==f] for f in fams}
per={f:dict(n=len(v),new=sum(r['new'] for r in v),bcall=sum(r['bcall'] for r in v),net=sum(r['new']-r['bcall'] for r in v),
   new_only=[r['unit'] for r in v if r['new']>r['bcall']],bcall_only=[r['unit'] for r in v if r['new']<r['bcall']]) for f,v in byf.items()}
D={f:np.array([r['new']-r['bcall'] for r in v],float) for f,v in byf.items()}
pt=np.mean([D[f].mean() for f in fams])*100
bs=np.zeros(20000)
for f in fams:
    bs+=D[f][rng.integers(0,len(D[f]),(20000,len(D[f])))].mean(1)
bs=bs/len(fams)*100
lo,hi=np.percentile(bs,[2.5,97.5]); lo1=np.percentile(bs,5)
loss=[f for f in fams if f!='Langu' and per[f]['net']<=-4]
deployable=bool(lo>-5 and not loss); improved=bool(lo>0)
def fl(d,fam=None):
    v=[x for k,x in d.items() if fam is None or k[0]==fam]
    fails=[x for x in v if not x['ok']]
    return dict(n=len(v),succ=sum(x['ok'] for x in v),fail_before_lift=sum(not x['lift'] for x in fails),fail_after_lift=sum(x['lift'] for x in fails))
def lat(d):
    a=np.array([x for v in d.values() for x in v['lat']]);return dict(n=len(a),median=float(np.median(a)),p95=float(np.percentile(a,95)))
res=dict(coverage=cov,per_family=per,pooled_equal_family_diff_points=pt,ci95=[lo,hi],lower_bound_used=lo,lower_bound_onesided95=lo1,
 loss_families_ge4=loss,deployable=deployable,improved=improved,
 fail_split={'new':{f:fl(new,f) for f in fams},'bcall':{f:fl(old,f) for f in fams},'new_all':fl(new),'bcall_all':fl(old)},
 latency_ms={'new':lat(new),'bcall':lat(old),'note':'4th column of pi_ms = wall ms per policy call'},
 language_g378={'new_pt':sum(v['ok'] for v in lnew.values()),'bcall_bc':sum(v['ok'] for v in lold.values()),'n':len(lnew),'n_bc':len(lold)},
 language_g379=per['Langu']['new'],language_e0019_ref='29/30')
json.dump(res,open(f'{R}/metrics.json','w'),indent=1,default=str)
with open(f'{R}/per_unit.jsonl','w') as f:
    for r in rows: f.write(json.dumps(r)+'\n')
print(json.dumps(res,indent=1,default=str))
