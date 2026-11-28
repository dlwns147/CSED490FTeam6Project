# Failure-phase split for --trace runs (g147). Trace row: t, obj xyz, hand xyz, grip cmd, belt v, held, finger q (2).
# Phases (fixed before looking at g147): among failures, 'no_close' = gripper never closed within 6 cm (xy) of the bowl;
# 'no_lift' = closed but the bowl never rose >= 3 cm; 'drop' = rose >= 3 cm, then fell back below 1.5 cm while the episode continued;
# 'place' = rose and stayed up (or was set down) but the task check failed. Also: xy hand-bowl offset when the bowl first rises 5 mm.
import json,glob,sys,numpy as np,collections
def phase(r):
    tr=np.array(r['tr'],float); z0=r['z0']; oz=tr[:,3]-z0; oxy=tr[:,1:3]; hxy=tr[:,4:6]; g=tr[:,7]
    d=np.linalg.norm(hxy-oxy,axis=1); cl=np.where((g>0)&(d<0.06))[0]
    # offset measured when the bowl first rises 5 mm (the first close is often early: the release belt stops at a close within 6 cm)
    r5=np.where(oz>=0.005)[0]; off=float(d[r5[0]]) if len(r5) else np.nan
    if r['ok']: return 'ok',off
    if not len(cl): return 'no_close',off
    up=np.where(oz>=0.03)[0]
    if not len(up): return 'no_lift',off
    if (oz[up[0]:]<0.015).any(): return 'drop',off
    return 'place',off
for pat in sys.argv[1:]:
    C=collections.Counter(); OFF=collections.defaultdict(list)
    for f in glob.glob(f'/SSD/dl_imp_vla/rt/{pat}_sc*.json'):
        for r in json.load(open(f))['rows']: p,o=phase(r); C[p]+=1; OFF[p].append(o)
    n=sum(C.values()); print(pat,n,' '.join(f'{k} {100*C[k]/n:.1f}' for k in ('ok','no_close','no_lift','drop','place')),
          '| median offset at first rise (cm): ok %.2f, failures %.2f'%(100*np.nanmedian(OFF['ok']),100*np.nanmedian(sum([OFF[k] for k in ('no_lift','drop','place')],[]) or [np.nan])))
