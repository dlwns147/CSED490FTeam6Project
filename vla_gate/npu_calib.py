# Sends LIBERO frames through the real NPU and compares with the PyTorch weights the policy was trained on.
import av,glob,numpy as np,torch,open_clip,time,sys,os
sys.path.insert(0,os.path.dirname(__file__)); from npu_client import NPU
S='/SSD/dl_imp_vla/data/lerobot_libero'; dev='cuda:1'; npu=NPU()
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); m.eval()
mean=torch.tensor([0.48145466,0.4578275,0.40821073],device=dev).view(1,3,1,1); std=torch.tensor([0.26862954,0.26130258,0.27577711],device=dev).view(1,3,1,1)
En,Et=[],[]; t0=time.time(); n=0
for k in ['observation.images.image','observation.images.image2']:
    for f in sorted(glob.glob(f'{S}/videos/{k}/chunk-*/file-*.mp4')):
        c=av.open(f); buf=[]
        for i,fr in enumerate(c.decode(video=0)):
            if i%300==7: buf.append(fr.to_ndarray(format='rgb24'))
        c.close()
        if not buf: continue
        x=torch.from_numpy(np.stack(buf)).to(dev).permute(0,3,1,2).float()/255; x=torch.nn.functional.interpolate(x,size=(224,224),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)
        with torch.no_grad(): Et.append(m.encode_image((x-mean)/std).float().cpu().numpy())
        u8=(x*255).round().byte().permute(0,2,3,1).cpu().numpy()
        for a in u8: En.append(npu.embed(a)); n+=1
        print(k[-6:],n,round(time.time()-t0),flush=True)
En=np.stack(En); Et=np.concatenate(Et); np.savez('/SSD/dl_imp_vla/npu_calib.npz',En=En,Et=Et)
nz=lambda v:v/np.linalg.norm(v,axis=-1,keepdims=True)
print('frames',len(En),'norm npu/torch',np.linalg.norm(En,axis=1).mean(),np.linalg.norm(Et,axis=1).mean(),'cos raw',(nz(En)*nz(Et)).sum(1).mean())
rng=np.random.RandomState(0); ix=rng.permutation(len(En)); a,b=ix[:len(ix)*4//5],ix[len(ix)*4//5:]
Sd=En[a].std(0)+1e-6; mE,mT=En[a].mean(0),Et[a].mean(0)
for lam in [1,10,100,1000]:
    A=(En[a]-mE)/Sd; W=np.linalg.solve(A.T@A+lam*len(a)/100*np.eye(A.shape[1]),A.T@(Et[a]-mT)); P=((En[b]-mE)/Sd)@W+mT
    print('ridge',lam,'test cos',round(float((nz(P)*nz(Et[b])).sum(1).mean()),4),'mse/var',round(float(((P-Et[b])**2).mean()/Et[b].var()),4),'before',round(float((((En[b]-mE)/Sd*Et[a].std(0)+mT-Et[b])**2).mean()/Et[b].var()),4))
