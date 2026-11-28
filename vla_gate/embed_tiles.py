# Compiler-free spatial detail: run the same global encoder on four overlapping crops of the agent camera.
import av,glob,numpy as np,torch,open_clip,time
S='/SSD/dl_imp_vla/data/lerobot_libero'; OUT='/SSD/dl_imp_vla/feat'; dev='cuda:1'; C=160
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); m.eval()
mean=torch.tensor([0.48145466,0.4578275,0.40821073],device=dev).view(1,3,1,1); std=torch.tensor([0.26862954,0.26130258,0.27577711],device=dev).view(1,3,1,1)
A=np.lib.format.open_memmap(f'{OUT}/RN50_tiles.npy',mode='w+',dtype=np.float32,shape=(273465,4,1024)); n=0; buf=[]; t0=time.time()
def fl(buf):
    global n
    x=torch.from_numpy(np.stack(buf)).to(dev).permute(0,3,1,2).float()/255; W=x.shape[-1]; o=W-C; cs=[x[...,y:y+C,z:z+C] for y in (0,o) for z in (0,o)]
    B=len(buf); v=torch.cat(cs); v=torch.nn.functional.interpolate(v,size=(224,224),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)
    with torch.no_grad(),torch.autocast('cuda'): e=m.encode_image((v-mean)/std).float()
    A[n:n+B]=e.reshape(4,B,1024).permute(1,0,2).cpu().numpy(); n+=B
for f in sorted(glob.glob(f'{S}/videos/observation.images.image/chunk-*/file-*.mp4')):
    c=av.open(f); c.streams.video[0].thread_type='AUTO'
    for fr in c.decode(video=0):
        buf.append(fr.to_ndarray(format='rgb24'))
        if len(buf)==256: fl(buf); buf=[]
    c.close(); print(n,round(time.time()-t0),flush=True)
if buf: fl(buf)
A.flush(); print('done',n)
