# C23: one round of self-imitation for TurboVLA, the same treatment our policy got. Fine-tune the official LIBERO checkpoint on
# its own successful moving-belt episodes (recorded with rt_eval_exp.py --rec_raw), mixed 50/50 with the LIBERO-Spatial demos.
# Loss, normalisation and image preprocessing are TurboVLA's own (masked L1 on 12-step chunks, libero_all4_no_noops stats,
# suite_policy._build_batch); the policy object is built exactly as the official evaluator builds it.
#   python ft_turbovla.py --si '/SSD/dl_imp_vla/turbo_ft/si_r1/*.npz' --out /SSD/dl_imp_vla/turbo_ft/turbo_si1.pth [--steps 3000]
import sys,glob,argparse,time,json,copy,numpy as np,torch
sys.path.insert(0,'/SSD/dl_imp_vla/baselines/turbovla')
from turbovla.evaluation.suite_policy import TurboVLAPolicy
a=argparse.ArgumentParser(); a.add_argument('--si',default=''); a.add_argument('--out'); a.add_argument('--steps',type=int,default=3000)
a.add_argument('--bs',type=int,default=32); a.add_argument('--lr',type=float,default=1e-5); a.add_argument('--warm',type=int,default=300)
a.add_argument('--mix',type=float,default=0.5); a.add_argument('--dev',default='cuda:0'); a.add_argument('--seed',type=int,default=0); a.add_argument('--probe_only',type=int,default=0)
A=a.parse_args(); torch.manual_seed(A.seed); rng=np.random.default_rng(A.seed); H=12
CK='/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth'
pol=TurboVLAPolicy(ckpt_path=CK,dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch',bert_path='/SSD/huggingface/google-bert/bert-base-uncased',device=A.dev,precision='fp32',verbose=False,
                   stats_path='/SSD/dl_imp_vla/baselines/turbovla/experiments/libero/configs/libero_all4_stats.json',stats_key='libero_all4_no_noops')
m=pol.model; amin,amax=pol.action_min.astype(np.float32),pol.action_max.astype(np.float32)
def norm_act(c):  # (H,7) env units -> TurboVLA targets: arm dims min/max to [-1, 1] (clamped), gripper stays +-1
    c=c.copy(); c[:,:6]=np.clip(2*(c[:,:6]-amin[:6])/(amax[:6]-amin[:6]+1e-6)-1,-1,1); return c
# --- data: demos (decoded LeRobot Spatial, decode_spatial.py) and self-imitation episodes
IMG=np.load('/SSD/dl_imp_vla/turbo_ft/spatial_img.npy',mmap_mode='r'); M=np.load('/SSD/dl_imp_vla/turbo_ft/spatial_meta.npy',allow_pickle=True).item(); off=M['offsets']
DEMO=[(off[i],off[i+1]) for i in range(len(off)-1)]
SI=[]
for f in sorted(glob.glob(A.si)) if A.si else []:
    z=np.load(f); keep=np.abs(z['action'][:,:6]).sum(1)>0  # drop hold steps (stop-and-think pauses, padding): the demos have no no-ops
    if keep.sum()>H: SI.append(dict(img=z['img'][keep],state=z['state'][keep],action=z['action'][keep],task=str(z['task'])))
print('demo episodes',len(DEMO),'frames',off[-1],'| SI episodes',len(SI),'frames',sum(len(e['action']) for e in SI),flush=True)
def sample(src,n):
    P,W,S,T,Y,K=[],[],[],[],[],[]
    for _ in range(n):
        if src=='demo':
            s,e=DEMO[rng.integers(len(DEMO))]; t=rng.integers(s,e); idx=np.minimum(np.arange(t,t+H),e-1); msk=(np.arange(t,t+H)<e)
            P.append(IMG[t,0]); W.append(IMG[t,1]); S.append(M['state'][t]); T.append(M['task'][t]); Y.append(norm_act(M['action'][idx])); K.append(msk)
        else:
            E=SI[rng.integers(len(SI))]; L=len(E['action']); t=rng.integers(L); idx=np.minimum(np.arange(t,t+H),L-1); msk=(np.arange(t,t+H)<L)
            P.append(E['img'][t,0]); W.append(E['img'][t,1]); S.append(E['state'][t]); T.append(E['task']); Y.append(norm_act(E['action'][idx])); K.append(msk)
    samples,states=pol._build_batch(P,W,S)
    return T,samples,states,torch.tensor(np.stack(Y),device=A.dev),torch.tensor(np.stack(K),device=A.dev)
def loss_on(T,samples,states,y,k):
    with torch.autocast('cuda',dtype=torch.bfloat16): pred=m(T,samples,states)
    l1=(pred.float()-y).abs()*k[...,None].float(); return l1.sum()/(k.sum()*7).clamp_min(1)
# --- sanity probe before training: L1 of the released checkpoint on held-out demo and SI batches (normalisation / orientation check)
m.eval()
with torch.no_grad():
    rng_b=np.random.default_rng(123); r0=rng; rng=rng_b
    pd_=[float(loss_on(*sample('demo',32))) for _ in range(4)]; ps_=[float(loss_on(*sample('si',32))) for _ in range(4)] if SI else []
    rng=r0
print('probe L1 (released ckpt): demo %.4f  SI %s'%(np.mean(pd_),'%.4f'%np.mean(ps_) if ps_ else '-'),flush=True)
if A.probe_only: sys.exit(0)
# --- fine-tune: AdamW(0.9, 0.95), constant LR after linear warm-up, grad clip 1.0, EMA 0.999 (as TurboVLA's own recipe)
m.train()
for n_,p in m.named_parameters(): p.requires_grad_('mask_token' not in n_)  # the eval policy freezes everything; train all registered params (BERT is not registered, stays frozen) except DINOv3's mask token, as in TurboVLA's trainer
tp=[p for p in m.parameters() if p.requires_grad]; print('trainable M',sum(p.numel() for p in tp)/1e6,flush=True)
opt=torch.optim.AdamW(tp,lr=A.lr,betas=(0.9,0.95),eps=1e-8,weight_decay=1e-10); ema=copy.deepcopy(m).eval()
for p in ema.parameters(): p.requires_grad_(False)
t0=time.time(); nd=int(round(A.bs*(1-A.mix))) if SI else A.bs
for it in range(A.steps):
    for g in opt.param_groups: g['lr']=A.lr*min(1.0,(it+1)/A.warm)
    T1,s1,st1,y1,k1=sample('demo',nd); l=loss_on(T1,s1,st1,y1,k1)*nd
    if SI and A.bs-nd>0: T2,s2,st2,y2,k2=sample('si',A.bs-nd); l=l+loss_on(T2,s2,st2,y2,k2)*(A.bs-nd)
    l=l/A.bs; opt.zero_grad(set_to_none=True); l.backward(); torch.nn.utils.clip_grad_norm_(tp,1.0); opt.step()
    with torch.no_grad():
        for pe,pm in zip(ema.parameters(),m.parameters()): pe.mul_(0.999).add_(pm.detach(),alpha=0.001)
    if it%250==0 or it==A.steps-1: print(it,'L1 %.4f'%float(l),'%.0fs'%(time.time()-t0),'mem %.1f GB'%(torch.cuda.max_memory_allocated(A.dev)/1e9),flush=True)
torch.save(dict(model_state_dict=m.state_dict(),ema_model_state_dict=ema.state_dict(),model_config=m.config.to_dict() if hasattr(m,'config') else pol._checkpoint['model_config'],
                ft=dict(vars(A),si_episodes=len(SI))),A.out); print('saved',A.out,flush=True)
