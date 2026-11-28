# Behavioural clues behind the Spatial gap (beyond success rate), from --trace rows (g218; same cells for student and teacher).
# Trace row: t, obj xyz, hand xyz, grip cmd, belt velocity (axis y, m/s), held, finger q (2).
# Per episode on the moving belt, at the FIRST close command (grip > 0):
#   lead  = (hand - obj)_y * sign(belt velocity over the 5 steps before)  [m; > 0 = hand ahead of the bowl in its direction of motion]
#   perp  = (hand - obj)_x  [m];  height = hand_z - obj_z  [m]
#   vmatch = mean hand y-velocity / mean belt velocity over the 8 steps before the close (1 = hand moves with the bowl)
#   t_close = step of the first close.
# Valid episodes only (no lift < 30 steps, the belt-collision class), split by outcome.
#   python close_geometry.py g218/dag2tr_rand_v10 g218/pi05tr_rand_v10
import json,glob,sys,numpy as np
def feats(r):
    tr=np.array(r['tr'],float)
    if r['t_lift'] is not None and r['t_lift']<30: return None
    c=np.where(tr[:,7]>0)[0]
    if not len(c): return dict(ok=r['ok'],close=False)
    k=c[0]; v=tr[max(k-5,0):k+1,8]; sg=np.sign(v.sum()) if abs(v.sum())>1e-9 else 0.0
    d=tr[k,4:7]-tr[k,1:4]; w=tr[max(k-8,0):k+1]
    hv=np.diff(w[:,5]).mean()/0.05 if len(w)>1 else np.nan; bv=w[1:,8].mean() if len(w)>1 else np.nan
    return dict(ok=r['ok'],close=True,lead=d[1]*sg if sg else np.nan,perp=d[0],height=d[2],vmatch=hv/bv if abs(bv)>1e-4 else np.nan,t_close=k,moving=sg!=0)
def load(p):
    out=[]
    for f in sorted(glob.glob(f'/SSD/dl_imp_vla/rt/{p}_sc*.json')):
        for r in json.load(open(f))['rows']:
            x=feats(r)
            if x is not None: out.append(x)
    return out
def q(a): a=np.array([x for x in a if x==x]); return f'{np.median(a)*100:6.2f} [{np.percentile(a,25)*100:6.2f},{np.percentile(a,75)*100:6.2f}] n={len(a)}' if len(a) else 'n=0'
for p in sys.argv[1:]:
    L=load(p); print(f'== {p}: valid {len(L)}, success {100*np.mean([x["ok"] for x in L]):.1f}%, never closed {100*np.mean([not x["close"] for x in L]):.1f}%')
    for nm,sel in (('success',lambda x:x['ok']),('failure',lambda x:not x['ok'])):
        S=[x for x in L if x['close'] and x.get('moving') and sel(x)]
        print(f'  {nm:8s} lead cm {q([x["lead"] for x in S])} | perp cm {q([x["perp"] for x in S])} | height cm {q([x["height"] for x in S])}')
        print(f'  {"":8s} vmatch x100 {q([x["vmatch"] for x in S])} | t_close {np.median([x["t_close"] for x in S]) if S else float("nan"):.0f}')
