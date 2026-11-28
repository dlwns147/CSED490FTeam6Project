# T2 (perception vs. control decomposition): pi0.5's image features for the LIBERO-Spatial demo frames, in our policy's input format.
# pi0.5 vision path exactly as the model uses it (resize_with_pad to 224, [-1, 1], SigLIP + projector -> 256 tokens x 2048), then
# 16x16 -> 7x7 average pool (our grid) and PCA to 64 channels (fit on a 20k-token sample; same shape as our x4dn3 / rn50x4 features).
#   PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site python extract_pi05_feat.py cuda:N  ->  /SSD/dl_imp_vla/turbo_ft/pi05feat_spatial.npz
import sys,numpy as np,torch
from lerobot.policies.pi05.modeling_pi05 import PI05Policy,resize_with_pad_torch
DEV=sys.argv[1] if len(sys.argv)>1 else 'cuda:1'; CK='/SSD/huggingface/lerobot/pi05_libero_finetuned'
pol=PI05Policy.from_pretrained(CK).to(DEV).eval(); pwe=pol.model.paligemma_with_expert; res=tuple(pol.config.image_resolution)
IMG=np.load('/SSD/dl_imp_vla/turbo_ft/spatial_img.npy',mmap_mode='r'); N=len(IMG); print('frames',N,'res',res,flush=True)
def feats(u8):  # u8: (B, 256, 256, 3) uint8 -> (B, 49, 2048)
    x=torch.from_numpy(np.ascontiguousarray(u8)).to(DEV).float()/255.0      # B H W C in [0, 1]
    x=resize_with_pad_torch(x,*res)*2.0-1.0; x=x.permute(0,3,1,2)
    with torch.no_grad(), torch.autocast('cuda',dtype=torch.bfloat16): t=pwe.embed_image(x)
    t=t.float(); B,T,C=t.shape; g=int(T**0.5); t=t.reshape(B,g,g,C).permute(0,3,1,2)
    return torch.nn.functional.adaptive_avg_pool2d(t,7).flatten(2).transpose(1,2)   # B, 49, C
out=None; bs=64
for i in range(0,N,bs):
    f=torch.stack([feats(IMG[i:i+bs,c]) for c in (0,1)],1).half().cpu()   # B, 2, 49, 2048
    if out is None: out=torch.empty((N,)+tuple(f.shape[1:]),dtype=torch.float16); print('feature shape',tuple(f.shape[1:]),flush=True)
    out[i:i+bs]=f
    if i%(bs*100)==0: print(i,N,flush=True)
X=out.float(); rng=np.random.default_rng(0); samp=X.reshape(-1,X.shape[-1])[rng.choice(X.shape[0]*2*49,20000,replace=False)]
mu=samp.mean(0); U,S,V=torch.pca_lowrank(samp-mu,q=64,center=False); P=V[:,:64]
Y=((X-mu)@P).half().numpy()
np.savez('/SSD/dl_imp_vla/turbo_ft/pi05feat_spatial.npz',F=Y,mu=mu.numpy(),P=P.numpy(),evr=float((S[:64]**2).sum()/((samp-mu)**2).sum()))
print('saved',Y.shape,'variance kept by 64 PCs',float((S[:64]**2).sum()/((samp-mu)**2).sum()),flush=True)
