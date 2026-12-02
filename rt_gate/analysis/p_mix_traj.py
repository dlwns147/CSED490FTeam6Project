# P-MIX closed-loop trajectories (descriptive, after the gate): where does the gripper head in successive 8-step windows before the first close?
# Margin m = cos(d, u_named) - cos(d, u_other) of the executed EE xy displacement d per window, u from the window's start EE to each object's reset
# position (g357 reset dumps of the same pinned resets). Positive = toward the named object.
import json,glob,numpy as np,collections
G='/SSD/dl_imp_vla/rt/g356'; D='/SSD/dl_imp_vla/rt/g357'
cos=lambda u,v:float(u@v/(np.linalg.norm(u)*np.linalg.norm(v)+1e-12))
out=collections.defaultdict(list)
for f in glob.glob(f'{G}/*_s*_t*.json'):
    arm,cell=f.split('/')[-1].split('_')[:2]; d=json.load(open(f)); t=d['args']['task']
    for r in d['rows']:
        z=np.load(f'{D}/use_s{cell[1]}_t{t}_ep{r["ep"]}.npz'); names=list(z['names']); pos={n:z['pos'][i][:2] for i,n in enumerate(names)}
        A,B=r['xinst']['A'],r['xinst']['B']; nm,ot=(A,B) if cell[2]=='A' else (B,A)
        tr=np.array([x[:8] for x in r['tr']],float); ee=tr[:,4:6]; tc=r['first_close']['t'] if r.get('first_close') else len(tr)
        ms=[]
        for w in range(6):
            a,b=8*w,8*w+8
            if b>min(tc,len(ee)-1): ms.append(np.nan); continue
            dd=ee[b]-ee[a]; ms.append(cos(dd,pos[nm]-ee[a])-cos(dd,pos[ot]-ee[a]) if np.linalg.norm(dd)>0.002 else 0.0)
        out[(arm,'crossed' if cell[1:] in ('0B','1A') else 'consistent')].append(ms)
for k in sorted(out):
    M=np.array(out[k]); print('%-6s %-10s n %3d  window margins (steps 0-8, 8-16, ...): %s  | share toward named per window: %s'%(k[0],k[1],len(M),np.round(np.nanmean(M,0),2),np.round(np.nanmean(M>0,0),2)))
