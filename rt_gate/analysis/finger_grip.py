# Q9 step 1: does the finger opening at the lift separate slide-out drops from successes? Rule fixed in QUEUE.md Q9.
#   python finger_grip.py '/SSD/dl_imp_vla/rt/g61/*.json'
import json,glob,sys,re,collections,numpy as np
sys.path.insert(0,__file__.rsplit('/',1)[0]); from grasp_failures import classify
X=collections.defaultdict(list)   # seed -> (opening mm, slide 0/1)
for f in sorted(glob.glob(sys.argv[1])):
    sd=int(re.search(r'tr_s(\d)',f).group(1))
    for r in json.load(open(f))['rows']:
        if r['t_lift'] is not None and r['t_lift']<30: continue
        k=classify(r)[0]
        if k not in ('success','drop'): continue
        T=np.array(r['tr'],dtype=float); o=T[:,1:4]; g=T[:,7]; z0=o[0,2]; L=np.where(o[:,2]-z0>=0.03)[0]
        if not len(L): continue
        tl=int(L[0]); fo=1000*(abs(T[tl,10])+abs(T[tl,11]))
        if k=='drop':
            tp=tl+int(np.argmax(o[tl:,2])); fall=np.where(o[tp:,2]<o[tp,2]-0.01)[0]; tf=tp+int(fall[0]) if len(fall) else len(o)-1
            if (g[tl:tf+1]<=0).any(): continue   # release, not slide-out
        X[sd].append((fo,int(k=='drop')))
def auc(A):
    A=np.array(A); p=A[A[:,1]==1,0]; n=A[A[:,1]==0,0]
    return np.mean([(x>y)+0.5*(x==y) for x in p for y in n]) if len(p) and len(n) else np.nan
allA=[x for s in X for x in X[s]]; a=auc(allA); A=np.array(allA)
print(f'pooled: slide-outs {int(A[:,1].sum())}, successes {int((A[:,1]==0).sum())}, AUC {a:.3f} (either direction {max(a,1-a):.3f})')
for c in (0,1): print('  opening at lift, mm, %s: median %.2f IQR [%.2f, %.2f]'%(('success','slide-out')[c],*np.percentile(A[A[:,1]==c,0],[50,25,75])))
tr=X[0]+X[1]; up=auc(tr)>=0.5; h=auc(X[2]); h=h if up else 1-h
print(f'direction from seeds 0-1: slide-outs have {"larger" if up else "smaller"} opening; held-out seed 2 AUC {h:.3f}')
