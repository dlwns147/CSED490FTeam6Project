# Q5: classify why episodes fail, from rt_eval.py --trace 1 rows (rules fixed in QUEUE.md Q5 before the batch ran).
#   python grasp_failures.py '/SSD/dl_imp_vla/rt/g59/*.json'
import json,glob,sys,collections,numpy as np
def classify(r):
    T=np.array(r['tr'],dtype=float); o=T[:,1:4]; h=T[:,4:7]; g=T[:,7]; z0=o[0,2]
    d=np.linalg.norm((h-o)[:,:2],axis=1); rel=(o-h)[:,:2]
    plate=[v for k,v in r['poi'].items() if 'plate' in k]
    lifted=np.where(o[:,2]-z0>=0.03)[0]
    near_close=np.where((g>0)&(d<0.05))[0]; tc=int(near_close[0]) if len(near_close) else None
    info=dict(off=float(d[tc]) if tc is not None else None)
    if r['ok']: return 'success',info
    if len(lifted)==0:
        if d.min()>0.03: return 'missed reach',info
        if tc is None: return 'other: never closed near object',info
        if d[tc]>0.02: return 'off-centre close',info
        if np.linalg.norm(rel[tc:]-rel[tc],axis=1).max()>0.015: return 'slip while closing',info
        return 'other: centred close, no lift',info
    tl=int(lifted[0]); endp=np.linalg.norm(o[-1,:2]-np.array(plate[0][:2])) if plate else np.inf
    if (o[tl:,2]-z0<0.01).any() and endp>0.05: return 'drop',info
    if endp>0.05: return 'misplaced',info
    return 'other: lifted, ends near plate',info
if __name__=='__main__':
    C=collections.defaultdict(collections.Counter); OFF=collections.defaultdict(list); N=collections.Counter()
    for f in sorted(glob.glob(sys.argv[1])):
        cell=('still' if 'tri_v0' in f else 'back-and-forth 5' if 'tri_v5' in f else 'random 10')
        for r in json.load(open(f))['rows']:
            if r['t_lift'] is not None and r['t_lift']<30: continue
            k,i=classify(r); C[cell][k]+=1; N[cell]+=1
            if i['off'] is not None: OFF[(cell,'success' if k=='success' else 'fail')].append(i['off'])
    keys=['success','missed reach','off-centre close','slip while closing','other: never closed near object','other: centred close, no lift','drop','misplaced','other: lifted, ends near plate']
    for cell in ['still','back-and-forth 5','random 10']:
        print(f'{cell:17} n={N[cell]:3d} '+'  '.join(f'{k}: {100*C[cell][k]/N[cell]:.1f}' for k in keys if C[cell][k]))
    for cell in ['still','back-and-forth 5','random 10']:
        print(cell,'hand-object offset at first close (cm), median: success',round(100*np.median(OFF[(cell,'success')]),2),'fail',round(100*np.median(OFF[(cell,'fail')]),2) if OFF[(cell,'fail')] else '-')
