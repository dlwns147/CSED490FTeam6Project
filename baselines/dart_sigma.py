# DART noise level (Laskey et al. 2017: the optimal injected noise matches the student's own action error): per-dimension std of
# (student first action - pi0.5 label first action) in env units, on held-out dagger_r3 states driven by t2_ours_dagger2.pt.
#   python dart_sigma.py cuda:N  -> /SSD/dl_imp_vla/turbo_ft/dart_sigma_dagger2.npy (7,)
import os,sys,glob,json,numpy as np,torch,torch.nn as nn
os.environ['MODE']='flow'; sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate')
from train_sp import SpPolicy; import open_clip
dev=sys.argv[1]; S='/SSD/dl_imp_vla'; torch.manual_seed(0)
C=torch.load(f'{S}/ckpt/t2_ours_dagger2.pt',weights_only=False,map_location='cpu')
p=SpPolicy(H=16,w=1024,blocks=4).eval(); p.load_state_dict(C['sd']); p.to(dev)
sm,ss,amin,amax=[torch.as_tensor(np.asarray(C[k]),dtype=torch.float32) for k in ('smean','sstd','amin','amax')]; Is=float(C['Is'])
LOC={int(k):v for k,v in json.load(open('/NAS/SJ/POSTECH/dl_imp/project/baselines/data/spatial_instructions.json')).items()}
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); tok=open_clip.get_tokenizer('RN50')
R=[]
for f in sorted(glob.glob(f'{S}/turbo_ft/dagger_r3/*.npz')):
    z=np.load(f); e=z['ep']; n=len(e); idx=np.arange(n); prev=np.array([i-1 if i>0 and e[i-1]==e[i] else i for i in idx])
    with torch.no_grad(): txt=nn.functional.normalize(m.encode_text(tok([LOC[int(z['task'])]]).to(dev)).float(),dim=-1)
    Fz=torch.tensor(z['F'],dtype=torch.float32); St=(torch.tensor(z['st'])-sm)/ss
    for b in range(0,n,256):
        ii=idx[b:b+256]; h=np.stack([ii,prev[ii]],1)
        a=p.act((Fz[h]/Is).to(dev),St[h].to(dev),txt.repeat(len(ii),1),steps=4).cpu()[:,0]
        a=(a+1)/2*(amax-amin)+amin; R.append((a-torch.tensor(z['lbl'][ii,0])).numpy())
R=np.concatenate(R); sd=R.std(0); print('records',len(R),'per-dim std (env units)',np.round(sd,4)); np.save(f'{S}/turbo_ft/dart_sigma_dagger2.npy',sd.astype(np.float32))
