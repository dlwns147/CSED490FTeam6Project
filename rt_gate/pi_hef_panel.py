# E-0013 (HEF replay of the P-REACH panel, Codex rounds 25/27): real Hailo-8L (HEF x4dn3) features of ALL g345 reset frames, both views, via npu_server
import glob,sys,numpy as np,torch
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); from npu_client import NPU
G=sys.argv[1]; OUT=sys.argv[2]; Is=float(torch.load('/SSD/dl_imp_vla/ckpt/t2_obj_dagger3bcall.pt',weights_only=False,map_location='cpu')['Is'])
npu=NPU(n=49*64*4); keep=[]
for f in sorted(glob.glob(f'{G}/use_s*_t*_ep*.npz')):
    z=np.load(f); names=list(z['names']); lbl=z['lbl']; A,B=str(z['A']),str(z['B']); npx={n:int((lbl==i).sum()) for i,n in enumerate(names)}
    M=z['masks']
    H=[]
    for im in (z['rgb'],z['rgb2']):
        x=torch.tensor(im).permute(2,0,1)[None].float()/255; x=torch.nn.functional.interpolate(x,size=(224,224),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)
        u=(x*255).round().byte().permute(0,2,3,1).numpy()[0]; H.append(npu.embed(u).reshape(49,64)/Is)
    keep.append(dict(f=f,F_hef=np.stack(H).astype(np.float32)))
np.savez(OUT,files=np.array([k['f'] for k in keep]),F_hef=np.stack([k['F_hef'] for k in keep]) if keep else np.zeros((0,2,49,64),np.float32)); print('HEF frames',len(keep))
