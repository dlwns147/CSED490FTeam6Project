# Control: same ResNet-50, but keep the 7x7 spatial map (PCA to 64 channels). The current NPU binary cannot output this.
import av,glob,numpy as np,torch,open_clip,os,time
S='/SSD/dl_imp_vla/data/lerobot_libero'; OUT='/SSD/dl_imp_vla/feat'; dev='cuda:1'
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); m.eval(); v=m.visual
mean=torch.tensor([0.48145466,0.4578275,0.40821073],device=dev).view(1,3,1,1); std=torch.tensor([0.26862954,0.26130258,0.27577711],device=dev).view(1,3,1,1)
def fmap(buf):
    x=torch.from_numpy(np.stack(buf)).to(dev).permute(0,3,1,2).float()/255
    x=torch.nn.functional.interpolate(x,size=(224,224),mode='bicubic',align_corners=False,antialias=True).clamp(0,1); x=(x-mean)/std
    with torch.no_grad(),torch.autocast('cuda'):
        h=v.stem(x) if hasattr(v,'stem') else None
        h=v.layer4(v.layer3(v.layer2(v.layer1(h)))); return h.float()
keys=['observation.images.image','observation.images.image2']; files={k:sorted(glob.glob(f'{S}/videos/{k}/chunk-*/file-*.mp4')) for k in keys}
# PCA from every 200th frame of a few files
X=[]
for k in keys:
    for f in files[k][::4]:
        c=av.open(f); buf=[]
        for i,fr in enumerate(c.decode(video=0)):
            if i%200==0: buf.append(fr.to_ndarray(format='rgb24'))
        c.close(); X.append(fmap(buf).permute(0,2,3,1).reshape(-1,2048).cpu())
X=torch.cat(X).double(); mu=X.mean(0); U,Sg,Vt=torch.pca_lowrank(X-mu,q=64,center=False,niter=4); P=Vt.float().to(dev); mu=mu.float().to(dev); print('pca var frac',(Sg**2).sum().item()/((X-X.mean(0))**2).sum().item(),X.shape,flush=True)
np.savez(f'{OUT}/rn50sp_pca.npz',P=P.cpu().numpy(),mu=mu.cpu().numpy())
for k in keys:
    A=np.lib.format.open_memmap(f'{OUT}/rn50sp_{k.split(".")[-1]}.npy',mode='w+',dtype=np.float16,shape=(273465,49,64)); n=0; buf=[]; t0=time.time()
    def fl(buf):
        global n
        h=fmap(buf).permute(0,2,3,1).reshape(len(buf),49,2048); A[n:n+len(buf)]=(((h-mu)@P).cpu().numpy()).astype(np.float16); n+=len(buf)
    for f in files[k]:
        c=av.open(f); c.streams.video[0].thread_type='AUTO'
        for fr in c.decode(video=0):
            buf.append(fr.to_ndarray(format='rgb24'))
            if len(buf)==512: fl(buf); buf=[]
        c.close()
    if buf: fl(buf)
    A.flush(); print(k,n,round(time.time()-t0),flush=True)
