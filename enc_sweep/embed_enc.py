# Features of every LIBERO frame for one encoder variant: fit PCA to 64 channels, then write (frames, G*G, 64) fp16.
#   python embed_enc.py rn50l3 cuda:2
import av,glob,sys,numpy as np,torch,time
from enc import trunk,MEAN,STD
N,dev=sys.argv[1],sys.argv[2]; S='/SSD/dl_imp_vla/data/lerobot_libero'; OUT='/SSD/dl_imp_vla/feat'
f,size,G,_=trunk(N,dev); mean=torch.tensor(MEAN,device=dev).view(1,3,1,1); std=torch.tensor(STD,device=dev).view(1,3,1,1)
def fmap(buf):
    x=torch.from_numpy(np.stack(buf)).to(dev).permute(0,3,1,2).float()/255
    x=torch.nn.functional.interpolate(x,size=(size,size),mode='bicubic',align_corners=False,antialias=True).clamp(0,1); x=(x-mean)/std
    with torch.no_grad(),torch.autocast('cuda'): h=f(x)
    return h.float()
keys=['observation.images.image','observation.images.image2']; files={k:sorted(glob.glob(f'{S}/videos/{k}/chunk-*/file-*.mp4')) for k in keys}
X=[]
for k in keys:
    for fn in files[k][::4]:
        c=av.open(fn); buf=[fr.to_ndarray(format='rgb24') for i,fr in enumerate(c.decode(video=0)) if i%200==0]; c.close(); h=fmap(buf); X.append(h.permute(0,2,3,1).reshape(-1,h.shape[1]).cpu())
X=torch.cat(X).double(); mu=X.mean(0); U,Sg,Vt=torch.pca_lowrank(X-mu,q=64,center=False,niter=4); P=Vt.float().to(dev); mu=mu.float().to(dev)
print('pca var frac',(Sg**2).sum().item()/((X-X.mean(0))**2).sum().item(),X.shape,flush=True); np.savez(f'{OUT}/{N}_pca.npz',P=P.cpu().numpy(),mu=mu.cpu().numpy())
for k in keys:
    A=np.lib.format.open_memmap(f'{OUT}/{N}_{k.split(".")[-1]}.npy',mode='w+',dtype=np.float16,shape=(273465,G*G,64)); n=0; buf=[]; t0=time.time()
    def fl(buf):
        global n
        h=fmap(buf); h=h.permute(0,2,3,1).reshape(len(buf),G*G,-1); A[n:n+len(buf)]=(((h-mu)@P).cpu().numpy()).astype(np.float16); n+=len(buf)
    for fn in files[k]:
        c=av.open(fn); c.streams.video[0].thread_type='AUTO'
        for fr in c.decode(video=0):
            buf.append(fr.to_ndarray(format='rgb24'))
            if len(buf)==512: fl(buf); buf=[]
        c.close()
    if buf: fl(buf); buf=[]
    A.flush(); print(k,n,round(time.time()-t0),flush=True)
