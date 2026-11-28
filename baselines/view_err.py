# P-VP clue: how the dagger2 head's actions diverge from pi0.5's canonical-view labels as the camera rotates (dagger_pv1 records:
# features from the rotated view, labels from the canonical view). First-action |error| per dimension, binned by |theta|.
import os,sys,glob,json,numpy as np,torch,torch.nn as nn
os.environ['MODE']='flow'; sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate')
from train_sp import SpPolicy; import open_clip
dev=sys.argv[1]; S='/SSD/dl_imp_vla'; C=torch.load(f'{S}/ckpt/t2_ours_dagger2.pt',weights_only=False,map_location='cpu'); p=SpPolicy(H=16,w=1024,blocks=4).eval(); p.load_state_dict(C['sd']); p.to(dev)
sm,ss,amin,amax=[torch.as_tensor(np.asarray(C[k]),dtype=torch.float32) for k in ('smean','sstd','amin','amax')]; Is=float(C['Is'])
LOC={int(k):v for k,v in json.load(open('/NAS/SJ/POSTECH/dl_imp/project/baselines/data/spatial_instructions.json')).items()}
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); tok=open_clip.get_tokenizer('RN50'); torch.manual_seed(0)
TH=[];E=[];G=[]
for f in sorted(glob.glob(f'{S}/turbo_ft/dagger_pv1/*.npz')):
    js=f[:-4]+'.json'
    if not os.path.exists(js): continue
    rows=json.load(open(js))['rows']; th={r['ep']:abs(r['camth']) for r in rows}
    z=np.load(f); e=z['ep']; idx=np.arange(len(e)); prev=np.array([i-1 if i>0 and e[i-1]==e[i] else i for i in idx]); e0=e.min()
    with torch.no_grad(): txt=nn.functional.normalize(m.encode_text(tok([LOC[int(z['task'])]]).to(dev)).float(),dim=-1)
    Fz=torch.tensor(z['F'],dtype=torch.float32); St=(torch.tensor(z['st'])-sm)/ss
    for b in range(0,len(e),256):
        ii=idx[b:b+256]; h=np.stack([ii,prev[ii]],1)
        a=p.act((Fz[h]/Is).to(dev),St[h].to(dev),txt.repeat(len(ii),1),steps=4).cpu()[:,0]; a=(a+1)/2*(amax-amin)+amin
        E.append((a-torch.tensor(z['lbl'][ii,0])).abs().numpy()); TH.append(np.array([th[x-e0] if (x-e0) in th else th.get(x,np.nan) for x in e[ii]]))
E,TH=np.concatenate(E),np.concatenate(TH)
for lo,hi in ((0,10),(10,20),(20,30.1)):
    s=(TH>=lo)&(TH<hi); print(f'|theta| {lo}-{hi}: n {s.sum()} | first-action |a - pi0.5 canonical| xyz {np.round(E[s,:3].mean(0),4)} rot {np.round(E[s,3:6].mean(0),4)} grip {E[s,6].mean():.4f}')
