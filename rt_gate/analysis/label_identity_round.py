# Per-round label identity on swaps (2026-11-29): for each round separately, on its own discriminative pre-grasp frames (same criteria as
# teacher_identity.py), the share of teacher labels whose first-8-step xy motion points at the target (T) vs. the swapped-in object (O).
#   python label_identity_round.py ROUND [ROUND ...]   (dirs under /SSD/dl_imp_vla/turbo_ft; only files present in every round are used)
import numpy as np,json,glob,sys,os
D='/SSD/dl_imp_vla/turbo_ft'; rounds=sys.argv[1:]
common=sorted(set.intersection(*[{os.path.basename(f) for f in glob.glob(f'{D}/{r}/*.npz')} for r in rounds]))
def cls(d,ut,uo):
    n=np.linalg.norm(d)
    if n<0.05: return 'N'
    ct,co=d@ut/n,d@uo/n
    return 'T' if ct>0.7 and ct>co+0.2 else 'O' if co>0.7 and co>ct+0.2 else 'N'
for r in rounds:
    C={'T':0,'O':0,'N':0}
    for b in common:
        z=np.load(f'{D}/{r}/{b}'); j=json.load(open(f'{D}/{r}/{b[:-4]}.json')); e=z['ep']
        for k,row in enumerate(j['rows']):
            sw=row.get('swap'); tr=np.array(row['tr']); ix=np.where(e==k)[0]
            if not sw: continue
            po=np.array(sw['p_target']); cl=np.where(tr[:,7]>0)[0]; tc=cl[0] if len(cl) else len(tr)
            for t in range(min(tc,len(tr),len(ix))):
                h=tr[t,4:6]; vt,vo=tr[t,1:3]-h,po-h
                if min(np.linalg.norm(vt),np.linalg.norm(vo))<0.04: continue
                ut,uo=vt/np.linalg.norm(vt),vo/np.linalg.norm(vo)
                if ut@uo>np.cos(np.deg2rad(30)): continue
                C[cls(z['lbl'][ix[t],:8,:2].sum(0),ut,uo)]+=1
    n=sum(C.values()); print(r,'files',len(common),'frames',n,' '.join(f'{k} {v/n:.3f}' for k,v in C.items()))
