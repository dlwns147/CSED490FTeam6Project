# P-L0 (QUEUE 2026-11-26 21:17 UTC): is the positive sideways (x) offset at the first close a perception bias (motion-independent)?
# For every traced episode (moving or still): x offset = hand_x - bowl_x at the first close command; bowl x at that moment.
# Rule: perception bias if still-bowl failures have a positive x offset with lower quartile > 0 AND x offset correlates with bowl x
# (Spearman p < 0.05 over all closes).
#   python lateral_bias.py g224/dag2still_tri_v0 [g218/dag2tr_rand_v10 ...]
import json,glob,sys,numpy as np
from scipy.stats import spearmanr
for p in sys.argv[1:]:
    X=[];B=[];OK=[]
    for f in sorted(glob.glob(f'/SSD/dl_imp_vla/rt/{p}_sc*.json')):
        for r in json.load(open(f))['rows']:
            if r['t_lift'] is not None and r['t_lift']<30: continue
            tr=np.array(r['tr'],float); c=np.where(tr[:,7]>0)[0]
            if not len(c): continue
            k=c[0]; X.append(tr[k,4]-tr[k,1]); B.append(tr[k,1]); OK.append(r['ok'])
    X,B,OK=np.array(X)*100,np.array(B)*100,np.array(OK,bool); rho,pv=spearmanr(B,X)
    q=lambda a:f'median {np.median(a):+.2f} [{np.percentile(a,25):+.2f}, {np.percentile(a,75):+.2f}] n={len(a)}' if len(a) else 'n=0'
    print(f'== {p}: success {100*OK.mean():.1f}%  x-offset (cm) success {q(X[OK])} | failure {q(X[~OK])}')
    print(f'   Spearman(bowl x, x-offset) rho {rho:+.3f} p {pv:.3g}; bowl x range {B.min():.1f}..{B.max():.1f} cm; |offset| > 2 cm: success {100*np.mean(abs(X[OK])>2):.1f}% failure {100*np.mean(abs(X[~OK])>2):.1f}%')
