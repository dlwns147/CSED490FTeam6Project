# Resolution-only interface test (2026-11-25): rn50x4 features at 448 px (14x14 grid) for the LIBERO-Spatial demo frames only, in the
# decode_spatial.py order (spatial_img.npy), with the same preprocessing as embed_enc.py (bicubic resize, CLIP normalisation) and a
# 64-channel PCA fitted on a sample of these frames. Writes feat/rn50x4h_pca.npz (read by rt_eval_exp.py) and turbo_ft/rn50x4h_spatial.npy.
#   python embed_x4h_spatial.py cuda:N
import sys,time,numpy as np,torch
from enc import trunk,MEAN,STD
dev=sys.argv[1]; S='/SSD/dl_imp_vla'; f,size,G,_=trunk('rn50x4h',dev); assert (size,G)==(448,14)
mean=torch.tensor(MEAN,device=dev).view(1,3,1,1); std=torch.tensor(STD,device=dev).view(1,3,1,1)
IMG=np.load(f'{S}/turbo_ft/spatial_img.npy',mmap_mode='r'); N=len(IMG); print('frames',N,flush=True)
def fmap(u8):
    x=torch.from_numpy(np.ascontiguousarray(u8)).to(dev).permute(0,3,1,2).float()/255
    x=torch.nn.functional.interpolate(x,size=(size,size),mode='bicubic',align_corners=False,antialias=True).clamp(0,1); x=(x-mean)/std
    with torch.no_grad(),torch.autocast('cuda'): h=f(x)
    return h.float().permute(0,2,3,1).reshape(len(u8),G*G,-1)
rng=np.random.default_rng(0); samp=np.sort(rng.choice(N,600,replace=False)); X=[]
for c in (0,1):
    for i in range(0,len(samp),100): X.append(fmap(IMG[samp[i:i+100],c]).reshape(-1,2560).cpu())
X=torch.cat(X).double(); mu=X.mean(0); U,Sg,Vt=torch.pca_lowrank(X-mu,q=64,center=False,niter=4); P=Vt.float().to(dev); mu=mu.float().to(dev)
print('pca var frac',(Sg**2).sum().item()/((X-mu.double().cpu())**2).sum().item(),flush=True)
np.savez(f'{S}/feat/rn50x4h_pca.npz',P=P.cpu().numpy(),mu=mu.cpu().numpy())
A=np.lib.format.open_memmap(f'{S}/turbo_ft/rn50x4h_spatial.npy',mode='w+',dtype=np.float16,shape=(N,2,G*G,64)); t0=time.time()
for i in range(0,N,128):
    for c in (0,1): A[i:i+128,c]=((fmap(IMG[i:i+128,c])-mu)@P).cpu().numpy().astype(np.float16)
    if i%(128*50)==0: print(i,N,round(time.time()-t0),flush=True)
A.flush(); print('saved',A.shape,flush=True)
