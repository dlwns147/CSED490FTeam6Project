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
# P-GR clue (2026-11-27): the same divergence, split by grasp phase. Phase from the executed gripper command (act[:,6] > 0 = close):
# t_c = first close of the episode; approach (< t_c - 5), pre-close (t_c - 5 .. t_c - 1), closing (t_c .. t_c + 9), carry (>= t_c + 10).
# Per phase: mean |student - pi0.5| of the first 5 actions per dim (x, y, z, rx, ry, rz, grip), and the 4-sample spread.
ck=sys.argv[2]; torch.manual_seed(0); C=torch.load(f'{S}/ckpt/{ck}',weights_only=False,map_location='cpu'); p=SpPolicy(H=16,w=C.get('w',1024),blocks=C.get('blocks',4)).eval(); p.load_state_dict(C['sd']); p.to(dev)
sm,ss,amin,amax=[torch.as_tensor(np.asarray(C[k]),dtype=torch.float32) for k in ('smean','sstd','amin','amax')]; Is=float(C['Is'])
R={k:[[],[],[]] for k in ('approach','pre-close','closing','carry')}
for f in files:
    z=np.load(f); e=z['ep']; idx=np.arange(len(e)); prev=np.array([i-1 if i>0 and e[i-1]==e[i] else i for i in idx]); act=z['act']
    ph=np.array(['none']*len(e),dtype=object)
    for ep in np.unique(e):
        ii=np.where(e==ep)[0]; cl=ii[act[ii,6]>0]
        if not len(cl): continue
        tc=cl[0]
        for i in ii: d=i-tc; ph[i]='approach' if d<-5 else 'pre-close' if d<0 else 'closing' if d<10 else 'carry'
    with torch.no_grad(): txt=nn.functional.normalize(m.encode_text(tok([LOC[int(z['task'])]]).to(dev)).float(),dim=-1)
    Fz=torch.tensor(z['F'],dtype=torch.float32); St=(torch.tensor(z['st'])-sm)/ss
    for b in range(0,len(e),256):
        ii=idx[b:b+256]; h=np.stack([ii,prev[ii]],1); im=(Fz[h]/Is).to(dev); st=St[h].to(dev); tx=txt.repeat(len(ii),1)
        with torch.no_grad(): A=torch.stack([p.act(im,st,tx,steps=4) for _ in range(4)]).cpu()
        A=(A+1)/2*(amax-amin)+amin; L_=torch.tensor(z['lbl'][ii,:5]); err=(A.mean(0)[:,:5]-L_).abs().mean(1).numpy(); sp=A[:,:,:5].std(0).mean(1).numpy()
        # gripper sign over the first 5 steps: early release = student open (<0) where pi0.5 keeps closed (>0); late = the reverse
        gs=np.sign(A.mean(0)[:,:5,6].numpy()); gt=np.sign(L_[:,:,6].numpy()); mm=np.stack([((gs<0)&(gt>0)).mean(1),((gs>0)&(gt<0)).mean(1)],1)
        for j,i in enumerate(ii):
            if ph[i] in R and np.isfinite(err[j]).all(): R[ph[i]][0].append(err[j]); R[ph[i]][1].append(sp[j]); R[ph[i]][2].append(mm[j])
print(ck,'| per phase: n, |err| x y z rx ry rz grip (env units), spread x y z grip')
for k,(E,U,M) in R.items():
    E=np.array(E); U=np.array(U); M=np.array(M); print(f'{k:10s} n {len(E):6d} err '+' '.join(f'{x:.3f}' for x in E.mean(0))+' | spread '+' '.join(f'{U.mean(0)[d]:.3f}' for d in (0,1,2,6))+f' | grip steps: early release {100*M[:,0].mean():.1f}%, late {100*M[:,1].mean():.1f}%')
