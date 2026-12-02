# P-NCON data (QUEUE 2026-12-02, Codex round 22): from a reset-pinned expert bank (argv[1]; 10 tasks x 4 cells x resets 0-9), build two
# 200-episode sets with identical marginal counts (50/50/50/50, rho = 0):
#   ncon : each (task, reset) contributes ONE layout with BOTH names (even tasks resets 0-4 layout 0, 5-9 layout 1; odd tasks reversed)
#   unp  : the g352 rho=0 construction (slot-consistent pair 0A+1B at 5 resets, crossed pair 0B+1A at the other 5) -> one name per scene
# and checks that ncon pairs have identical policy-visible starts and how long their observations stay identical (ambiguous prefix).
import glob,os,sys,numpy as np
B=sys.argv[1]; SUF=sys.argv[2] if len(sys.argv)>2 else '2'; OUT='/SSD/dl_imp_vla/turbo_ft'; cnt={'ncon':{},'unp':{}}
for d in cnt: os.makedirs(f'{OUT}/dagger_obj_{d}{SUF}',exist_ok=True)
Z={}
for f in sorted(glob.glob(f'{B}/x*_t*.npz')):
    cell='s'+os.path.basename(f)[1:3]; t=int(f.split('_t')[1].split('.')[0]); z=np.load(f); Z[(cell,t)]=z
    e=z['ep']; idx=np.arange(len(e)); last=np.array([idx[e==x].max() for x in e]); lbl=z['act'][np.minimum(idx[:,None]+np.arange(16),last[:,None])].astype(np.float32)
    eps=sorted(np.unique(e)); first,second=eps[:5],eps[5:]; ev=(t%2==0); lay0=cell[1]=='0'; cons=cell in ('s0A','s1B')
    sel={'ncon':(first if ev else second) if lay0 else (second if ev else first),
         'unp':((first if ev else second) if cons else (second if ev else first))}
    for d,sl in sel.items():
        m=np.isin(e,sl); cnt[d][cell]=cnt[d].get(cell,0)+len(sl)
        np.savez(f'{OUT}/dagger_obj_{d}{SUF}/{cell}_t{t}.npz',**({'tg':z['tg'][m]} if 'tg' in z.files else {}),lbl=lbl[m],F=z['F'][m],st=z['st'][m],act=z['act'][m],ep=e[m],ok=z['ok'],task=z['task'],desc=z['desc'],tk=np.zeros(int(m.sum()),bool))
print(cnt)
# pair checks on the ncon pairs: identical start (features both views, state) and length of the identical-observation prefix
same0=[]; pre=[]; tot=[]; dirs=[]
for t in range(10):
    for lay in '01':
        a,b=Z[(f's{lay}A',t)],Z[(f's{lay}B',t)]; eps=sorted(np.unique(a['ep'])); ev=(t%2==0); sl=(eps[:5] if ev else eps[5:]) if lay=='0' else (eps[5:] if ev else eps[:5])
        for e in sl:
            Fa,Fb=a['F'][a['ep']==e].astype(np.float32),b['F'][b['ep']==e].astype(np.float32); Sa,Sb=a['st'][a['ep']==e],b['st'][b['ep']==e]
            same0.append(float(np.abs(Fa[0]-Fb[0]).max()+np.abs(Sa[0]-Sb[0]).max()))
            n=min(len(Fa),len(Fb)); k=0
            while k<n and np.abs(Fa[k]-Fb[k]).max()==0 and np.abs(Sa[k]-Sb[k]).max()==0: k+=1
            pre.append(k); tot.append(len(Fa)+len(Fb))
            da,db=a['act'][a['ep']==e][:8,:2].sum(0),b['act'][b['ep']==e][:8,:2].sum(0); dirs.append(float(da@db/(np.linalg.norm(da)*np.linalg.norm(db)+1e-9)))
print('ncon pairs',len(same0),'identical starts',sum(x==0 for x in same0),'| identical-observation prefix frames: median',np.median(pre),'min',min(pre),
      '| share of the pairs\' frames inside the ambiguous prefix %.3f'%(2*sum(pre)/sum(tot)),'| cos(expert first-8 xy, A vs B) median %.2f'%np.median(dirs))
