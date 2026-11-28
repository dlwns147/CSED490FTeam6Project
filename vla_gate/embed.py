# Encodes every LIBERO frame with the CLIP encoders available as NPU binaries (global embedding only).
import av,glob,numpy as np,torch,open_clip,sys,os,pandas as pd,time
S='/SSD/dl_imp_vla/data/lerobot_libero'; OUT='/SSD/dl_imp_vla/feat'; os.makedirs(OUT,exist_ok=True)
name,size=sys.argv[1],int(sys.argv[2]); dev='cuda'
m,_,_=open_clip.create_model_and_transforms(name,pretrained='openai',device=dev); m.eval()
mean=torch.tensor([0.48145466,0.4578275,0.40821073],device=dev).view(1,3,1,1); std=torch.tensor([0.26862954,0.26130258,0.27577711],device=dev).view(1,3,1,1)
def flush(buf):
    x=torch.from_numpy(np.stack(buf)).to(dev).permute(0,3,1,2).float()/255
    x=torch.nn.functional.interpolate(x,size=(size,size),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)
    with torch.no_grad(),torch.autocast('cuda'): return m.encode_image((x-mean)/std).float().cpu().numpy()
for key in ['observation.images.image','observation.images.image2']:
    E=[];buf=[];t0=time.time();n=0
    for f in sorted(glob.glob(f'{S}/videos/{key}/chunk-*/file-*.mp4')):
        c=av.open(f); c.streams.video[0].thread_type='AUTO'
        for fr in c.decode(video=0):
            buf.append(fr.to_ndarray(format='rgb24')); n+=1
            if len(buf)==512: E.append(flush(buf)); buf=[]
        c.close(); print(key,f[-20:],n,round(time.time()-t0),flush=True)
    if buf: E.append(flush(buf))
    E=np.concatenate(E); print(key,E.shape); np.save(f'{OUT}/{name}_{key.split(".")[-1]}.npy',E)
