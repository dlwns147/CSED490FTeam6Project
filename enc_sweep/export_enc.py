# ONNX for one encoder variant (trunk + PCA as a 1x1 conv) and its float reference on the 512 held-out frames.
#   python export_enc.py rn50l3   -> handover/part1/{NAME_raw.onnx, NAME_test_ref.npy} (+ calib160/test160 for 160-px input)
import sys,numpy as np,torch
from enc import trunk,MEAN,STD
N=sys.argv[1]; H='/SSD/dl_imp_vla/handover/part1'; f,size,G,M=trunk(N,'cpu'); M.eval().requires_grad_(False); Z=np.load(f'/SSD/dl_imp_vla/feat/{N}_pca.npz'); P=torch.tensor(Z['P']); mu=torch.tensor(Z['mu'])
class Enc(torch.nn.Module):
    def __init__(s):
        super().__init__(); s.c=torch.nn.Conv2d(P.shape[0],64,1); s.c.weight.data=P.T[:,:,None,None].clone(); s.c.bias.data=-(mu@P)
    def forward(s,x): return s.c(f(x))
e=Enc().eval().requires_grad_(False)
with torch.no_grad(): torch.onnx.export(e,torch.zeros(1,3,size,size),f'{H}/{N}_raw.onnx',input_names=['input'],output_names=['output'],opset_version=13,dynamo=False)
sfx='' if size==224 else str(size); fr={}
for n in ('calib','test'):
    u=np.load(f'{H}/{n}.npy')
    if size!=224:
        t=torch.from_numpy(u).permute(0,3,1,2).float()/255; t=torch.nn.functional.interpolate(t,size=(size,size),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)
        u=(t*255).round().byte().permute(0,2,3,1).numpy(); np.save(f'{H}/{n}{sfx}.npy',u)
    fr[n]=u
mean=torch.tensor(MEAN).view(1,3,1,1); std=torch.tensor(STD).view(1,3,1,1); u=fr['test']
with torch.no_grad(): ref=torch.cat([e(((torch.from_numpy(u[i:i+64]).permute(0,3,1,2).float()/255)-mean)/std) for i in range(0,len(u),64)])
np.save(f'{H}/{N}_test_ref.npy',ref.permute(0,2,3,1).numpy()); print(N,'input',size,'out',tuple(ref.shape))
