# Q8: why do lifted bowls drop? release (gripper opens before the fall) vs. slide-out (closed throughout). Rule fixed in QUEUE.md Q8.
#   python drop_mechanism.py '/SSD/dl_imp_vla/rt/g59/*.json'
import json,glob,sys,collections,numpy as np
sys.path.insert(0,__file__.rsplit('/',1)[0]); from grasp_failures import classify
R=collections.defaultdict(list)
for f in sorted(glob.glob(sys.argv[1])):
    cell=('still' if 'tri_v0' in f else 'back-and-forth 5' if 'tri_v5' in f else 'random 10')
    for r in json.load(open(f))['rows']:
        if r['t_lift'] is not None and r['t_lift']<30: continue
        if classify(r)[0]!='drop': continue
        T=np.array(r['tr'],dtype=float); o=T[:,1:4]; h=T[:,4:7]; g=T[:,7]; v=T[:,8]; z0=o[0,2]
        tl=int(np.where(o[:,2]-z0>=0.03)[0][0]); tp=tl+int(np.argmax(o[tl:,2])); fall=np.where(o[tp:,2]<o[tp,2]-0.01)[0]; tf=tp+int(fall[0]) if len(fall) else len(o)-1
        opn=np.where(g[tl:tf+1]<=0)[0]; kind='release' if len(opn) else 'slide-out'
        lead=(tf-(tl+int(opn[0]))) if len(opn) else None    # steps from first open command to fall start
        hz=(h[tf,2]-o[tf,2]); dxy=np.linalg.norm((h-o)[tf,:2]); peak=o[tp,2]-z0
        # where the fall starts relative to the plate, and what the hand was doing (moving toward plate = carrying)
        plate=[x for k,x in r['poi'].items() if 'plate' in k]; dpl=np.linalg.norm(o[tf,:2]-np.array(plate[0][:2])) if plate else np.nan
        R[cell].append(dict(kind=kind,lead=lead,hz=hz,dxy=dxy,peak=peak,dpl=dpl,tcarry=tf-tl,v=v[:tl].max() if tl else 0))
allk=collections.Counter()
for cell in ['still','back-and-forth 5','random 10']:
    L=R[cell]; c=collections.Counter(x['kind'] for x in L); allk.update(c)
    print(f'{cell:17} drops={len(L):3d}',dict(c))
    for k in ['release','slide-out']:
        S=[x for x in L if x['kind']==k]
        if S: print(f'   {k:10} n={len(S):2d} median: carried {np.median([x["tcarry"] for x in S]):.0f} steps, peak lift {100*np.median([x["peak"] for x in S]):.1f} cm, hand-bowl xy at fall {100*np.median([x["dxy"] for x in S]):.1f} cm, fall {100*np.median([x["dpl"] for x in S]):.1f} cm from plate'+(f', open {np.median([x["lead"] for x in S]):.0f} steps before fall' if k=='release' else ''))
n=sum(allk.values()); print('pooled',dict(allk),{k:round(100*v/n,1) for k,v in allk.items()})
