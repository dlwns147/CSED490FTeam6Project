# P-L1 (QUEUE 2026-11-26 21:37 UTC): fraction of first closes issued while |hand x - bowl x| > 1 cm (x approach unfinished), per arm,
# with a cluster bootstrap (scene seed x task) of student - teacher; and the lag from first |x gap| < 1 cm to the close (steps).
import json,glob,sys,numpy as np
def load(p):
    out=[]
    for f in sorted(glob.glob(f'/SSD/dl_imp_vla/rt/{p}_sc*.json')):
        d=json.load(open(f)); c=(d['args']['seed'],d['args']['task'])
        for r in d['rows']:
            if r['t_lift'] is not None and r['t_lift']<30: continue
            tr=np.array(r['tr'],float); k=np.where(tr[:,7]>0)[0]
            if not len(k): continue
            k=k[0]; gx=np.abs(tr[:k+1,4]-tr[:k+1,1]); inside=np.where(gx<0.01)[0]
            out.append((c,bool(r['ok']),gx[k]>0.01,(k-inside[0]) if len(inside) else np.nan))
    return out
S,T=load(sys.argv[1]),load(sys.argv[2])
for nm,L in (('student',S),('teacher',T)):
    for ok in (True,False):
        x=[r for r in L if r[1]==ok]; lag=[r[3] for r in x if r[3]==r[3]]
        print(f'{nm} {"success" if ok else "failure"} n={len(x)}: closes with x gap > 1 cm {100*np.mean([r[2] for r in x]):.1f}%; lag from x gap<1cm to close median {np.median(lag) if lag else float("nan"):.0f} steps')
fs,ft=np.mean([r[2] for r in S]),np.mean([r[2] for r in T]); cl=sorted({r[0] for r in S}&{r[0] for r in T}); rng=np.random.default_rng(0); B=[]
for _ in range(4000):
    cs=[cl[i] for i in rng.choice(len(cl),len(cl))]; a=[r[2] for c in cs for r in S if r[0]==c]; b=[r[2] for c in cs for r in T if r[0]==c]; B.append(np.mean(a)-np.mean(b))
print(f'all closes: student {100*fs:.1f}% vs teacher {100*ft:.1f}%, diff {100*(fs-ft):+.1f} [{np.percentile(B,2.5)*100:+.1f}, {np.percentile(B,97.5)*100:+.1f}]')
