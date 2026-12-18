# E-0059 p2 part 5 (runs on gs09): wall seconds per board episode of the adapted TurboVLA (g359, g304) and of our heads (g379 = head in use, g339 = BCall): consecutive output-file mtimes of the sequential job list (xargs -P 1), plus the logged steps / decisions.
import glob,json,os,numpy as np
out={}
for g in ('g359','g304','g379','g339'):
    fs=sorted(glob.glob(f'/SSD/dl_imp_vla/rt/{g}/*.json'),key=os.path.getmtime)
    if not fs: out[g]=None; continue
    m=[os.path.getmtime(f) for f in fs]; d=np.diff(m); rows=[]
    for f in fs:
        r=json.load(open(f))['rows'][0]; rows.append((r['ok'],r['t'],r.get('ninf')))
    out[g]=dict(n=len(fs),first=m[0],last=m[-1],span_s=m[-1]-m[0],per_ep_mean=float(d.mean()),per_ep_median=float(np.median(d)),p10=float(np.percentile(d,10)),p90=float(np.percentile(d,90)),max=float(d.max()),n_gap_gt1500=int((d>1500).sum()),
        by_ok_mean={str(k):float(np.mean([x for x,(o,_,_) in zip(np.r_[np.nan,d],rows) if bool(o)==k and x==x])) for k in (True,False)},steps_mean=float(np.mean([r[1] for r in rows])),ninf_mean=(float(np.mean([r[2] for r in rows if r[2] is not None])) if rows[0][2] is not None else None),diffs=d.round(0).tolist())
    out[g]['ep_steps']=[r[1] for r in rows]
json.dump(out,open('/SSD/dl_imp_vla/e59p2_times.json','w'))
for g,v in out.items():
    if v: print(g,{k:(round(x,1) if isinstance(x,float) else x) for k,x in v.items() if k not in ('diffs','ep_steps')})
