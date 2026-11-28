# Teacher-student action divergence on held-out states (beyond success rate): for each head, the error of its first 5 actions (mean of
# 4 flow samples) against pi0.5's label chunk, per action dimension, in env units, on the dagger_r3 states (driven by t2_ours_dagger2.pt;
# never used to train any P-V2 arm). Also the head's own 4-sample spread. Heads may use either action space (amin / amax from the ckpt).
#   python heldout_err.py cuda:N ckpt1 ckpt2 ...
import os,sys,glob,json,numpy as np,torch,torch.nn as nn
os.environ['MODE']='flow'; sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate')
from train_sp import SpPolicy; import open_clip
dev=sys.argv[1]; S='/SSD/dl_imp_vla'; LOC={int(k):v for k,v in json.load(open('/NAS/SJ/POSTECH/dl_imp/project/baselines/data/spatial_instructions.json')).items()}
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); tok=open_clip.get_tokenizer('RN50')
files=sorted(glob.glob(f'{S}/turbo_ft/dagger_r3/*.npz'))[::4]   # every 4th file (10 of 40) keeps it quick
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/rt_gate')
for spec in sys.argv[2:]:
    # 'ckpt.pt' or 'ckpt.pt:fq' (P-Q: fake int8 head with ckpt[:-3]_fq.npz scales)
    ck=spec.split(':')[0]; torch.manual_seed(0); C=torch.load(f'{S}/ckpt/{ck}',weights_only=False,map_location='cpu'); p=SpPolicy(H=16,w=C.get('w',1024),blocks=C.get('blocks',4)).eval(); p.load_state_dict(C['sd']); p.to(dev)
    if spec.endswith(':fq'):
        from fq_head import apply_fq; _z=np.load(f'{S}/ckpt/{ck[:-3]}_fq.npz'); apply_fq(p,{k:_z[k] for k in _z.files})
    sm,ss,amin,amax=[torch.as_tensor(np.asarray(C[k]),dtype=torch.float32) for k in ('smean','sstd','amin','amax')]; Is=float(C['Is']); E=[];U=[]
    for f in files:
        z=np.load(f); e=z['ep']; idx=np.arange(len(e)); prev=np.array([i-1 if i>0 and e[i-1]==e[i] else i for i in idx])
        with torch.no_grad(): txt=nn.functional.normalize(m.encode_text(tok([LOC[int(z['task'])]]).to(dev)).float(),dim=-1)
        Fz=torch.tensor(z['F'],dtype=torch.float32); St=(torch.tensor(z['st'])-sm)/ss
        for b in range(0,len(e),256):
            ii=idx[b:b+256]; h=np.stack([ii,prev[ii]],1); im=(Fz[h]/Is).to(dev); st=St[h].to(dev); tx=txt.repeat(len(ii),1)
            A=torch.stack([p.act(im,st,tx,steps=4) for _ in range(4)]).cpu(); A=(A+1)/2*(amax-amin)+amin
            E.append((A.mean(0)[:,:5]-torch.tensor(z['lbl'][ii,:5])).abs().mean(1).numpy()); U.append(A[:,:,:5].std(0).mean(1).numpy())
    E,U=np.concatenate(E),np.concatenate(U)
    print(f'{spec:32s} n {len(E)} | |a - pi0.5| per dim (env units) {np.round(E.mean(0),4)} | mean {E.mean():.4f} | sample spread {U.mean():.4f}',flush=True)
