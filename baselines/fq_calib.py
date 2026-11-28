# P-Q calibration: max |input| of every Linear of a head over 2,048 held-out dagger_r3 states (4-step flow sampling, as deployed) -> scales npz
#   python fq_calib.py cuda:N ckpt.pt
import os,sys,glob,json,numpy as np,torch,torch.nn as nn
os.environ['MODE']='flow'; sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/rt_gate')
from train_sp import SpPolicy; import open_clip; from fq_head import calibrate
dev,ck=sys.argv[1],sys.argv[2]; S='/SSD/dl_imp_vla'; C=torch.load(f'{S}/ckpt/{ck}',weights_only=False,map_location='cpu')
p=SpPolicy(H=16,w=C.get('w',1024),blocks=C.get('blocks',4)).eval(); p.load_state_dict(C['sd']); p.to(dev)
sm,ss=[torch.as_tensor(np.asarray(C[k]),dtype=torch.float32) for k in ('smean','sstd')]; Is=float(C['Is'])
LOC={int(k):v for k,v in json.load(open('/NAS/SJ/POSTECH/dl_imp/project/baselines/data/spatial_instructions.json')).items()}
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); tok=open_clip.get_tokenizer('RN50'); torch.manual_seed(0)
def run():
    for f in sorted(glob.glob(f'{S}/turbo_ft/dagger_r3/*.npz'))[1::5][:8]:
        z=np.load(f); e=z['ep']; ii=np.arange(min(256,len(e))); prev=np.maximum(ii-1,0)
        txt=nn.functional.normalize(m.encode_text(tok([LOC[int(z['task'])]]).to(dev)).float(),dim=-1).repeat(len(ii),1)
        Fz=torch.tensor(z['F'],dtype=torch.float32); St=(torch.tensor(z['st'])-sm)/ss; h=np.stack([ii,prev],1)
        p.act((Fz[h]/Is).to(dev),St[h].to(dev),txt,steps=4)
mx=calibrate(p,run); np.savez(f'{S}/ckpt/{ck[:-3]}_fq.npz',**mx); print('layers',len(mx),'saved',f'{ck[:-3]}_fq.npz',{k:round(v,2) for k,v in list(mx.items())[:4]})
