# Corruption-augmentation baseline (2026-11-25; the mainstream robustness baseline, cf. StableVLA 2605.18287): features of the
# LIBERO-Spatial demo frames from the Pi's own encoder (x4dn3), after the SAME camera degradation the harness applies (camfx:
# separable Gaussian blur sigma=1.5 px at the 256-px frame, then additive pixel noise std 0.02, clamp), then the harness resize /
# CLIP normalisation and x4dn3 PCA. Output is in the raw units the DAgger --rec files use ((h-mu)@P, before dividing by Is).
#   python embed_x4dn3_aug.py cuda:N [blur] [noise]
import sys,time,numpy as np,torch
from enc import trunk,MEAN,STD
dev=sys.argv[1]; BL=float(sys.argv[2]) if len(sys.argv)>2 else 1.5; NZ=float(sys.argv[3]) if len(sys.argv)>3 else 0.02; S='/SSD/dl_imp_vla'
f,size,G,_=trunk('x4dn3',dev); Z=np.load(f'{S}/feat/x4dn3_pca.npz'); P=torch.tensor(Z['P'],device=dev); mu=torch.tensor(Z['mu'],device=dev)
mean=torch.tensor(MEAN,device=dev).view(1,3,1,1); std=torch.tensor(STD,device=dev).view(1,3,1,1); torch.manual_seed(0)
r=int(3*BL)+1; g=torch.exp(-torch.arange(-r,r+1,dtype=torch.float32,device=dev)**2/(2*BL**2)); g=g/g.sum()
def camfx(x):  # identical to rt_eval_exp.camfx for --pblur BL --pnoise NZ
    C_=x.shape[1]
    x=torch.nn.functional.conv2d(torch.nn.functional.pad(x,(r,r,0,0),mode='replicate'),g.view(1,1,1,-1).repeat(C_,1,1,1),groups=C_)
    x=torch.nn.functional.conv2d(torch.nn.functional.pad(x,(0,0,r,r),mode='replicate'),g.view(1,1,-1,1).repeat(C_,1,1,1),groups=C_)
    return (x+NZ*torch.randn_like(x)).clamp(0,1)
IMG=np.load(f'{S}/turbo_ft/spatial_img.npy',mmap_mode='r'); N=len(IMG)
A=np.lib.format.open_memmap(f'{S}/turbo_ft/x4dn3aug_spatial.npy',mode='w+',dtype=np.float16,shape=(N,2,G*G,64)); t0=time.time()
for i in range(0,N,256):
    for c in (0,1):
        x=torch.from_numpy(np.ascontiguousarray(IMG[i:i+256,c])).to(dev).permute(0,3,1,2).float()/255
        x=camfx(x); x=(torch.nn.functional.interpolate(x,size=(size,size),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)-mean)/std
        with torch.no_grad(): h=f(x).float().permute(0,2,3,1).reshape(len(x),G*G,-1)
        A[i:i+256,c]=((h-mu)@P).cpu().numpy().astype(np.float16)
    if i%(256*40)==0: print(i,N,round(time.time()-t0),flush=True)
A.flush(); print('saved',A.shape,flush=True)
