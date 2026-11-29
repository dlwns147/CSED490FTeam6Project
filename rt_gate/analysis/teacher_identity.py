# Teacher identity under position swaps (2026-11-29): the P-SWAP round (sw1) and its P-GND re-collection (sw1g) visit identical states
# (same student, seeds, scenes; F and st bit-identical), so every frame carries two independent pi0.5 label samples.
# For each discriminative pre-grasp frame, the direction of the label's first 8 xy actions (action xy = world xy, checked: corr .82 / .98)
# is classified as toward the target (T), toward the swapped-in object (O) or neither (N). Reported: shares, sample-sample agreement and
# the intra-frame correlation of 'T' (ICC: 1 = each frame's label identity is fixed, 0 = an independent coin per sample).
import numpy as np,json,glob,sys
D='/SSD/dl_imp_vla/turbo_ft'; R=[]
def cls(d,ut,uo):
    n=np.linalg.norm(d)
    if n<0.05: return 'N'
    ct,co=d@ut/n,d@uo/n
    return 'T' if ct>0.7 and ct>co+0.2 else 'O' if co>0.7 and co>ct+0.2 else 'N'
# optional: python teacher_identity.py ROUND_A ROUND_B (rounds over identical states; default sw1g vs. sw1)
RA,RB=(sys.argv[1],sys.argv[2]) if len(sys.argv)>2 else ('dagger_obj_sw1g','dagger_obj_sw1')
for f in sorted(glob.glob(f'{D}/{RA}/*.npz')):
    a=np.load(f); b=np.load(f.replace(RA,RB)); j=json.load(open(f.replace(RA,RB).replace('.npz','.json'))); e=a['ep']
    assert np.array_equal(a['st'],b['st'])
    for k,r in enumerate(j['rows']):
        tr=np.array(r['tr']); ix=np.where(e==k)[0]; sw=r['swap']
        if sw is None: continue
        po=np.array(sw['p_target']); closed=np.where(tr[:,7]>0)[0]; tc=closed[0] if len(closed) else len(tr)
        for i,t in enumerate(range(min(tc,len(tr)))):
            h=tr[t,4:6]; pt=tr[t,1:3]; vt,vo=pt-h,po-h
            if min(np.linalg.norm(vt),np.linalg.norm(vo))<0.04: continue
            ut,uo=vt/np.linalg.norm(vt),vo/np.linalg.norm(vo)
            if ut@uo>np.cos(np.deg2rad(30)): continue   # target and swapped-in object in the same direction: not discriminative
            R.append((f,k,t,cls(a['lbl'][ix[t],:8,:2].sum(0),ut,uo),cls(b['lbl'][ix[t],:8,:2].sum(0),ut,uo),int(r['ok'])))
A=np.array([x[3] for x in R]); B=np.array([x[4] for x in R]); ep=np.array([hash((x[0],x[1])) for x in R]); t=np.array([x[2] for x in R])
print('files',len({x[0] for x in R}),'episodes',len(set(ep)),'discriminative pre-grasp frames',len(R))
for nm,m in [('all',np.ones(len(R),bool)),('first 40 steps',t<40)]:
    a,b=A[m],B[m]; pT=((a=='T').mean()+(b=='T').mean())/2; pO=((a=='O').mean()+(b=='O').mean())/2
    pTT=((a=='T')&(b=='T')).mean(); icc=(pTT-pT**2)/max(pT*(1-pT),1e-9)
    print(f"[{nm}] n {m.sum()} | sample shares T {pT:.3f} O {pO:.3f} N {1-pT-pO:.3f} | both T {pTT:.3f} both O {((a=='O')&(b=='O')).mean():.3f} T/O split {(((a=='T')&(b=='O'))|((a=='O')&(b=='T'))).mean():.3f} | ICC(T) {icc:.2f}")
# episode level: share of an episode's discriminative frames labelled T, per sample; does the teacher pick one object per episode?
E={}
for (f,k,tt,x,y,ok) in R: E.setdefault((f,k),[]).append((x,y))
fr=np.array([[np.mean([x=='T' for x,_ in v]),np.mean([y=='T' for _,y in v]),np.mean([x=='O' for x,_ in v])] for v in E.values() if len(v)>=10])
print('episodes with >=10 frames',len(fr),'| per-episode T share: median %.2f; corr(sample A, sample B) across episodes %.2f; episodes mostly-O (>50%% O, sample A) %.2f'%(np.median(fr[:,0]),np.corrcoef(fr[:,0],fr[:,1])[0,1],(fr[:,2]>0.5).mean()))
