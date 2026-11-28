# Compares NPU CLIP embeddings from the Pi with the same PyTorch weights on identical preprocessed pixels.
import numpy as np,torch,open_clip,os,glob,sys
from PIL import Image
RES='/NAS/SJ/POSTECH/dl_imp/project/cost_study/raw/results4/'; IM='/SSD/dl_imp_vla/data/inet300/'
CLS={'n01440764':'tench','n02102040':'English springer','n02979186':'cassette player','n03000684':'chain saw','n03028079':'church','n03394916':'French horn','n03417042':'garbage truck','n03425413':'gas pump','n03445777':'golf ball','n03888257':'parachute'}
for h,n,S in [('clip_resnet_50','RN50',224),('clip_resnet_50x4','RN50x4',288),('clip_vit_b_16','ViT-B-16',224)]:
    d=np.load(RES+f'embed_{h}.npz'); E=d['E']; names=[str(x) for x in d['names']]
    m,_,_=open_clip.create_model_and_transforms(n,pretrained='openai',device='cuda:0'); m.eval(); tok=open_clip.get_tokenizer(n)
    mean=torch.tensor([0.48145466,0.4578275,0.40821073]).view(1,3,1,1).cuda(); std=torch.tensor([0.26862954,0.26130258,0.27577711]).view(1,3,1,1).cuda()
    R=[]
    with torch.no_grad():
        for f in names:
            im=Image.open(IM+f).convert('RGB'); s=S/min(im.size); im=im.resize((round(im.width*s),round(im.height*s)),Image.BICUBIC); l,t=(im.width-S)//2,(im.height-S)//2
            a=torch.tensor(np.array(im.crop((l,t,l+S,t+S))),dtype=torch.float32).permute(2,0,1)[None].cuda()/255
            R.append(m.encode_image((a-mean)/std).cpu().numpy()[0])
        cl=sorted(CLS); T=m.encode_text(tok([f'a photo of a {CLS[c]}.' for c in cl]).cuda()).cpu().numpy()
    R=np.stack(R); y=np.array([cl.index(f.split('__')[0]) for f in names])
    nz=lambda x:x/np.linalg.norm(x,axis=-1,keepdims=True)
    En,Rn,Tn=nz(E),nz(R),nz(T)
    cos=(En*Rn).sum(1); pa=(En@Tn.T).argmax(1); pb=(Rn@Tn.T).argmax(1)
    mcE=(En-En.mean(0)); mcR=(Rn-Rn.mean(0)); r=(nz(mcE)*nz(mcR)).sum(1)
    print(h,'dim',E.shape[1],'cos mean/min',round(cos.mean(),4),round(cos.min(),4),'centered cos',round(r.mean(),4),'zero-shot NPU',round((pa==y).mean(),4),'torch',round((pb==y).mean(),4),'agree',round((pa==pb).mean(),4),'infer ms',round(float(np.median(d['infer_s']))*1e3,1),'unique vals',len(np.unique(E[0])))
