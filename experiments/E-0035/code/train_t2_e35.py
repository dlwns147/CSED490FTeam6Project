# T2 (perception vs. control): train our flow head from scratch on the LIBERO-Spatial demos only, with either our encoder's features
# (rn50x4 teacher features, which the x4dn3 student reproduces on the NPU) or pi0.5's image features (extract_pi05_feat.py).
# Same head, recipe and iterations as enc_sweep/train_enc.py; only the feature source (and the Spatial-only subset) changes.
# Optional --dagger RECS: also train on recorded rollouts whose action targets are pi0.5's labels ('lbl' from --label_rport), 50/50.
#   python train_t2.py --feat ours|pi05 [--dagger '/path/*.npz'] --out NAME.pt [--dev cuda:N]
import os,sys,glob,argparse,time,json,fnmatch,numpy as np,pandas as pd,torch,torch.nn as nn
os.environ['MODE']='flow'; sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/enc_sweep')
from train_sp import SpPolicy,gnd_map; import open_clip
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/rt_gate'); import camframe as CF
a=argparse.ArgumentParser(); a.add_argument('--feat',choices=['ours','pi05','rn50l3','rn50x4h'],required=True); a.add_argument('--dagger',default=''); a.add_argument('--dagger_lbl',choices=['teacher','self','self_ok'],default='teacher'); a.add_argument('--rmd_budget',type=int,default=0); a.add_argument('--rmd_lbl',choices=['teacher','analytic'],default='teacher'); a.add_argument('--out',required=True)
a.add_argument('--dev',default='cuda:1'); a.add_argument('--txt_aug',default=''); a.add_argument('--task_text',default=''); a.add_argument('--tsa',type=int,default=0); a.add_argument('--gnd',type=float,default=0.0); a.add_argument('--tk_filter',type=int,default=1); a.add_argument('--phase_keep',default=''); a.add_argument('--task_text_raw',type=int,default=0); a.add_argument('--feat_noise',default=''); a.add_argument('--stage',type=int,default=0); a.add_argument('--no_demo',type=int,default=0); a.add_argument('--feat_noise_p',type=float,default=0.5); a.add_argument('--suite',choices=['spatial','object','goal','both','ten','all'],default='spatial'); a.add_argument('--mix',choices=['half','uniform'],default='half'); a.add_argument('--stitch',type=int,default=0); a.add_argument('--w',type=int,default=1024); a.add_argument('--succ_only',type=int,default=0); a.add_argument('--fail_balance',type=int,default=0); a.add_argument('--space',choices=['own','teacher'],default='own'); a.add_argument('--dlbl',choices=['token','vel','both'],default='token'); a.add_argument('--aug_feat',default=''); a.add_argument('--blocks',type=int,default=4); a.add_argument('--camframe',type=int,default=0); a.add_argument('--role_state',type=int,default=0); a.add_argument('--refit_state',type=int,default=0); a.add_argument('--lbl_shift',type=int,default=0); a.add_argument('--init_ckpt',default=''); a.add_argument('--file_balance',type=int,default=0); a.add_argument('--fit_report',type=int,default=0); a.add_argument('--early_w',default=''); a.add_argument('--group_w',default=''); a.add_argument('--phase_src',default=''); a.add_argument('--hist_fix',type=int,default=0); a.add_argument('--aux_tg',type=float,default=0.0); a.add_argument('--lbl_shift_glob',default=''); a.add_argument('--iters',type=int,default=60000); a.add_argument('--seed',type=int,default=0); A=a.parse_args()
TT=json.load(open(A.task_text)) if A.task_text else {}  # --task_text: {round dir: {task id: base instruction}}
torch.manual_seed(A.seed); np.random.seed(A.seed); dev=A.dev; S='/SSD/dl_imp_vla'; D=S+'/data/lerobot_libero'; K,H=2,16
df=pd.concat([pd.read_parquet(f,columns=['observation.state','action','episode_index','index','task_index','frame_index']) for f in sorted(glob.glob(D+'/data/chunk-*/file-*.parquet'))]).sort_values('index').reset_index(drop=True)
names=list(pd.read_parquet(D+'/meta/tasks.parquet').sort_values('task_index').index)
# --task_text_raw 1 (P-BCLANG, 2026-11-29): --task_text values are exact benchmark instructions (e.g. LIBERO-Plus paraphrases), appended to the
# instruction list after the 40 training names (indices of the 40 unchanged) and embedded with the same CLIP RN50 text encoder
if A.task_text_raw: names=names+sorted({v for d_ in TT.values() for v in d_.values() if v not in names})
SP=[i for i,n in enumerate(names) if n.startswith('pick up the black bowl') and 'place it on the plate' in n]
IJ='/NAS/SJ/POSTECH/dl_imp/project/baselines/data/'+{'spatial':'spatial','object':'object','both':'object','goal':'goal','ten':'libero10','all':'object'}[A.suite]+'_instructions.json'
if A.suite=='spatial':
    M=np.load(f'{S}/turbo_ft/spatial_meta.npy',allow_pickle=True).item(); eps=list(M['episodes'])
    rows=np.concatenate([np.where(df.episode_index.values==e)[0] for e in eps])   # same order as decode_spatial.py
else:
    # --suite object (LIBERO-Object replication, 2026-11-23): the episodes of the 10 Object tasks, in dataset order
    # --suite both (one head for both suites, 2026-11-24): Spatial episodes (decode order) followed by the Object rows
    IJO='/NAS/SJ/POSTECH/dl_imp/project/baselines/data/'+{'goal':'goal','ten':'libero10'}.get(A.suite,'object')+'_instructions.json'  # --suite goal (2026-11-25) / ten (LIBERO-10, 2026-11-26): further-suite replications
    OBJ={names.index(v) for v in json.load(open(IJO)).values()}
    if A.suite=='all':
        # --suite all (one on-board head for all four suites, 2026-11-26): Spatial (decode order), then Object + Goal + LIBERO-10 rows
        for j_ in ('goal','libero10'): OBJ|={names.index(v) for v in json.load(open(f'/NAS/SJ/POSTECH/dl_imp/project/baselines/data/{j_}_instructions.json')).values()}
    rows=np.where(np.isin(df.task_index.values,list(OBJ)))[0]
    if A.suite in ('both','all'):
        M=np.load(f'{S}/turbo_ft/spatial_meta.npy',allow_pickle=True).item()
        rows=np.concatenate([np.concatenate([np.where(df.episode_index.values==e)[0] for e in M['episodes']]),rows])
st=np.stack(df['observation.state'].values[rows]).astype(np.float32); ac=np.stack(df['action'].values[rows]).astype(np.float32)
if A.suite=='spatial': assert np.allclose(st,M['state'],atol=1e-5), 'row order mismatch with the decoded Spatial set'
ep=df.episode_index.values[rows]; fi=df.frame_index.values[rows]; ti=df.task_index.values[rows]
if A.feat=='ours':
    F=np.stack([np.load(f'{S}/feat/rn50x4_image.npy',mmap_mode='r')[rows],np.load(f'{S}/feat/rn50x4_image2.npy',mmap_mode='r')[rows]],1)
elif A.feat=='rn50x4h':
    # --feat rn50x4h (resolution-only interface test, 2026-11-25): the same rn50x4 weights at 448 px -> 14 x 14 (enc_sweep/embed_x4h_spatial.py)
    assert A.suite=='spatial'; F=np.load(f'{S}/turbo_ft/rn50x4h_spatial.npy',mmap_mode='r')
elif A.feat=='rn50l3':
    # --feat rn50l3 (perception-interface probe, 2026-11-25): the encoder-sweep variant with a 14 x 14 grid (RN50 to layer 3), 196 tokens x 64
    F=np.stack([np.load(f'{S}/feat/rn50l3_image.npy',mmap_mode='r')[rows],np.load(f'{S}/feat/rn50l3_image2.npy',mmap_mode='r')[rows]],1)
else:
    F=np.load(f'{S}/turbo_ft/pi05feat_spatial.npz')['F']
I=torch.from_numpy(np.asarray(F)).to(dev).half();
# --aug_feat F.npy (corruption-augmentation baseline, 2026-11-25): per-frame features of the same demo frames after camera degradation, in
# raw units; each demo sample uses them with probability 0.5 (both history frames together)
IA=torch.from_numpy(np.asarray(np.load(A.aug_feat,mmap_mode='r'))).to(dev).half() if A.aug_feat else None
print('features',A.feat,tuple(I.shape),flush=True)
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device=dev); tok=open_clip.get_tokenizer('RN50')
with torch.no_grad(): T=nn.functional.normalize(m.encode_text(tok(names).to(dev)).float(),dim=-1)
# --txt_aug K,P (P-TXT, 2026-11-28): instruction-suffix robustness. For every instruction, K variants with 1-3 random distractor tokens appended
# (integers 0-499 and neutral words that do not occur in LIBERO-Plus tags); each training sample uses a random variant with probability P
TA=None
if A.txt_aug:
    _K,_P=int(A.txt_aug.split(',')[0]),float(A.txt_aug.split(',')[1]); _r=np.random.RandomState(7); _W=['alpha','beta','item','scene','mode','area','zone','case','set','run','one','two','north','south','red','blue']
    _v=[n+' '+' '.join(str(_r.randint(500)) if _r.rand()<0.6 else _W[_r.randint(len(_W))] for _ in range(_r.randint(1,4))) for n in names for _ in range(_K)]
    with torch.no_grad(): TA=nn.functional.normalize(torch.cat([m.encode_text(tok(_v[i:i+256]).to(dev)).float() for i in range(0,len(_v),256)]),dim=-1).reshape(len(names),_K,-1)
def Tg(ix):
    ix=torch.as_tensor(ix,device=T.device)
    if TA is None: return T[ix]
    u=torch.rand(ix.shape,device=T.device)<_P; k=torch.randint(0,TA.shape[1],ix.shape,device=T.device)
    return torch.where(u[...,None],TA[ix,k],T[ix])
del m; Is=I[::97].float().std().item(); smean,sstd=st.mean(0),st.std(0)+1e-6; amin,amax=ac.min(0),ac.max(0)
if A.init_ckpt:  # P-CONF-2 (Codex round 20): fine-tune an existing head; its feature scale and state / action normalisation stay frozen
    _C0=torch.load(f'{S}/ckpt/{A.init_ckpt}',weights_only=False,map_location='cpu'); Is=float(_C0['Is']); smean,sstd,amin,amax=[np.asarray(_C0[k]) for k in ('smean','sstd','amin','amax')]
if A.camframe:  # rotated labels mix x / y (and rx / ry): one symmetric range per rotated pair, so no rotated label is clipped more than another
    for _pr in ((0,1),(3,4)):
        _r=float(np.max(np.abs(np.concatenate([amin[list(_pr)],amax[list(_pr)]])))); amin[list(_pr)]=-_r; amax[list(_pr)]=_r
def stage_of(g,e):
    # --stage 1 (P-MEM, 2026-11-30): completed grasp-release cycles so far in each episode (gripper command > 0 = closed), as one-hot 0 / 1 / 2+
    c=(g>0).astype(int); rel=np.r_[0,((c[1:]==0)&(c[:-1]==1)).astype(int)]; rel[np.r_[True,e[1:]!=e[:-1]]]=0
    out=np.zeros(len(g),int); cur=0
    for i in range(len(g)):
        if i>0 and e[i]!=e[i-1]: cur=0
        cur+=rel[i]; out[i]=min(cur,2)
    return np.eye(3,dtype=np.float32)[out]
nst=lambda x:(x-smean)/sstd; nac=lambda x:np.clip(2*(x-amin)/(amax-amin+1e-6)-1,-1,1)
# --space teacher (P-V2, 2026-11-26): actions in pi0.5's normalised space z = (a - mean) / std (its post-processor is MEAN_STD), unclipped,
# so pi0.5's velocity targets apply directly; amin / amax = mean -/+ std keep the harness's de-normalisation unchanged
if A.space=='teacher':
    _MS=np.load(f'{S}/turbo_ft/pi05_action_meanstd.npz'); amin,amax=_MS['mean']-_MS['std'],_MS['mean']+_MS['std']; nac=lambda x:2*(x-amin)/(amax-amin)-1
end={e:np.where(ep==e)[0].max() for e in np.unique(ep)}; endidx=np.array([end[e] for e in ep])
rng=np.random.RandomState(0); val_eps=set(rng.choice(np.unique(ep),len(np.unique(ep))//20,replace=False)); tr=np.where(~np.isin(ep,list(val_eps)))[0]; va=np.where(np.isin(ep,list(val_eps)))[0]
if A.phase_src:  # --phase_src GLOB (P-PHASE, Codex round 24): demos contribute only frames at / after their episode's first gripper close
    _dc={e_:(np.where((ep==e_)&(ac[:,6]>0))[0].min() if ((ep==e_)&(ac[:,6]>0)).any() else 10**12) for e_ in np.unique(ep)}; _post=np.arange(len(ep))>=np.array([_dc[e_] for e_ in ep])
    print('phase_src: demo frames kept (post-close)',int(_post[tr].sum()),'of',len(tr),flush=True); tr=tr[_post[tr]]
STt,ACt=torch.tensor(np.concatenate([nst(st),stage_of(ac[:,6],ep)],1) if A.stage else nst(st),device=dev),torch.tensor(nac(ac),device=dev); fi_t,ti_t,endt=[torch.tensor(x,device=dev) for x in (fi,ti,endidx)]
# --feat_noise NPZ (P-QAT, 2026-11-30): the Hailo int8 encoder's feature error, measured on paired frames (rt_eval_exp.py --feat_pair), as a
# per-view, per-channel Gaussian (mu, sd in the model's normalised feature units); with probability --feat_noise_p a sample's features get it
if A.feat_noise:
    _qz=np.load(A.feat_noise); QMU=torch.tensor(_qz['mu'],device=dev).float(); QSD=torch.tensor(_qz['sd'],device=dev).float()
def qn(x):
    if not A.feat_noise: return x
    m=(torch.rand(x.shape[0],device=dev)<A.feat_noise_p).float().view(-1,*([1]*(x.dim()-1)))
    return x+m*(QMU[:,None,:]+QSD[:,None,:]*torch.randn_like(x))
def batch(ix):
    ix=torch.as_tensor(ix,device=dev); h=torch.stack([ix-torch.minimum(fi_t[ix],torch.tensor(k,device=dev)) for k in range(K)],1)
    fut=torch.minimum(ix[:,None]+torch.arange(H,device=dev),endt[ix][:,None]); im_=I[h].float()
    if IA is not None:
        m_=(torch.rand(len(ix),device=dev)<0.5)[:,None,None,None,None]; im_=torch.where(m_,IA[h].float(),im_)
    return qn(im_/Is),STt[h],Tg(ti_t[ix]),ACt[fut]
# DAgger rollouts: features recorded by our encoder (F, already in its teacher's units x Is), state, pi0.5 label chunks
DG=None
import json; LOCAL={int(k):v for k,v in json.load(open(IJ)).items()}
LOCAL_O={int(k):v for k,v in json.load(open('/NAS/SJ/POSTECH/dl_imp/project/baselines/data/object_instructions.json')).items()}
LOCAL_S={int(k):v for k,v in json.load(open('/NAS/SJ/POSTECH/dl_imp/project/baselines/data/spatial_instructions.json')).items()}
LOCAL_G={int(k):v for k,v in json.load(open('/NAS/SJ/POSTECH/dl_imp/project/baselines/data/goal_instructions.json')).items()}
LOCAL_T={int(k):v for k,v in json.load(open('/NAS/SJ/POSTECH/dl_imp/project/baselines/data/libero10_instructions.json')).items()}
loc=lambda f:((LOCAL_O if 'dagger_obj' in f else LOCAL_G if 'dagger_goal' in f else LOCAL_T if 'dagger_l10' in f else LOCAL_S) if A.suite in ('both','all') else LOCAL)   # --rec task ids are suite-local
if A.dagger:
    WMs=[]; Fs,Ss,Ls,Ts,Os,Gs=[],[],[],[],[],[]; Xq,Tq,Vq=[],[],[]; PC,FN,EF,MK,PV,PVE,PVO=[],[],[],[],[],[],[]
    # --rmd_budget Q (RMD, QUEUE 2026-11-23 09:07): files carry displaced-bowl counterfactuals (rF, rlbl); whole files are taken in sorted
    # order until base + displaced teacher queries reach Q, and the displaced records join the DAgger pool (each used for both history slots).
    used=0; RF,RL,RT=[],[],[]
    for f in sorted(sum([glob.glob(g) for g in A.dagger.split(',')],[])):  # comma-separated globs allowed
        z=np.load(f); assert 'lbl' in z.files or ('_self' in f), f  # self-imitation rollouts (dagger_self*) carry no teacher labels
        if A.camframe:
            # --camframe 1 (merged camera card, 2026-12-01): express labels, executed actions and state in the camera-relative frame of each
            # episode, R = Rz(theta) from the collection's --campose orbit (rows[].camth in the round's json; no campose -> R = I)
            assert A.suite=='ten', 'camera look-at table is for LIBERO-10'
            class _Z(dict): pass
            z_=_Z({k:z[k] for k in z.files}); z_.files=list(z.files); _js=f[:-4]+'.json'
            _th={r['ep']:(r.get('camth') or 0.0) for r in json.load(open(_js))['rows']} if os.path.exists(_js) else {}
            _L=CF.L10_LOOKAT[int(z_['task'])]; _e=z_['ep']
            for _x in np.unique(_e):
                _m=_e==_x; _R=CF.rz(_th.get(int(_x),0.0))
                if abs(_th.get(int(_x),0.0))<1e-9: continue
                z_['st'][_m]=CF.state_to_cam(z_['st'][_m],_R,_L)
                if 'lbl' in z_: z_['lbl'][_m]=CF.act_to_cam(z_['lbl'][_m],_R)
                z_['act'][_m]=CF.act_to_cam(z_['act'][_m],_R)
            z=z_
        if A.role_state:
            # --role_state 1 (P-ROLE, codex-1 oracle arm, 2026-12-01): hand position relative to the active role object, the target until it is
            # lifted (z > start + 2 cm), the destination (the other object of interest, e.g. the basket) afterwards; poses from the round's traces
            class _Z(dict): pass
            z_=_Z({k:z[k] for k in z.files}); z_.files=list(z.files); rows_=json.load(open(f[:-4]+'.json'))['rows']; _e=z_['ep']
            for r_ in rows_:
                _m=np.where(_e==r_['ep'])[0]; tr_=np.asarray(r_['tr'],dtype=np.float64); assert len(tr_)==len(_m), (f,len(tr_),len(_m))
                obj=tr_[:,1:4]; dst=[np.asarray(v) for k,v in r_['poi'].items() if k!=r_['target']]; assert len(dst)==1, r_['poi']
                if A.role_state==1:
                    role=np.where(((obj[:,2]-obj[0,2])>0.02)[:,None],dst[0][None],obj)
                    z_['st'][_m,0:3]=z_['st'][_m,0:3]-role; continue
                # --role_state 2 (C: world frame) / 3 (O: role-relative): 15-dim [h, rot, fingers, s, d, p], p = the locked carry marker held for the last 5 steps
                cond=np.array([CF.carry_cond(tr_[i,7],tr_[i,10]-tr_[i,11],tr_[i,4:7],obj[i],obj[0,2]) for i in range(len(tr_))])
                run=np.zeros(len(cond),int)
                for i in range(len(cond)): run[i]=(run[i-1]+1 if i else 1) if cond[i] else 0
                ph=run>=5
                if '_st15' not in z_: z_['_st15']=np.zeros((len(_e),15),np.float32)
                z_['_st15'][_m]=np.stack([CF.role_state(z_['st'][j],obj[i],dst[0],ph[i],A.role_state==3) for i,j in enumerate(_m)])
            if A.role_state in (2,3): z_['st']=z_.pop('_st15')
            z=z_
        if A.rmd_budget:
            q=len(z['st'])+len(z.get('rd',[]))
            if used+q>A.rmd_budget: break
            used+=q; RF.append(z['rF'])
            if A.rmd_lbl=='teacher': RL.append(z['rlbl'])
            else:
                # SIDO-style analytic morphing (H-SIDO, arXiv 2607.27890), teacher-free: our own executed next-16 actions at the
                # undisplaced step, plus a constant belt-axis increment that moves the hand by delta over the chunk (OSC 0.0127 m/step/unit)
                e=z['ep']; idx=np.arange(len(e)); last=np.array([idx[e==x].max() for x in e]); ix=z['rix']
                ch=z['act'][np.minimum(ix[:,None]+np.arange(H),last[ix][:,None])].copy(); ch[:,:,1]+=(z['rd']/(H*0.0127))[:,None]; RL.append(ch.astype(np.float32))
            RT.append(np.full(len(z['rd']),names.index(loc(f)[int(z['task'])])))
        LBL=('self_ok' if '_self' in f else A.dagger_lbl)
        if LBL=='teacher' and A.stitch:
            # --stitch K (teacher-horizon causal test, QUEUE 2026-11-23 17:5x): build each 16-step target from the teacher's FIRST K
            # actions at t, t+K, t+2K, ... of the same rollout (clamped at the episode end), so no target action comes from the
            # never-executed tail of a teacher chunk
            e=z['ep']; idx=np.arange(len(e)); last=np.array([idx[e==x].max() for x in e]); lb=z['lbl']
            L=np.concatenate([lb[np.minimum(idx+j*A.stitch,last)][:,0:A.stitch] for j in range((H+A.stitch-1)//A.stitch)],1)[:,:H]
        elif LBL=='teacher':
            L=z['lbl']
            if A.lbl_shift and fnmatch.fnmatch(f,A.lbl_shift_glob):
                # --lbl_shift K (P-DCAD, Codex round 18, 2026-12-01): the execution-state label, i.e. the teacher's chunk on the frame K steps
                # later in the same episode (clamped at the episode end); frames and inputs unchanged
                e_=z['ep']; ix_=np.arange(len(e_)); last_=np.array([ix_[e_==x].max() for x in e_]); L=L[np.minimum(ix_+A.lbl_shift,last_)]
            if np.isnan(L).any():
                # shorter-chunk teacher (OpenVLA-OFT, 8 actions): fill rows k.. of the 16-step target from the label k steps later in the
                # same episode (clamped at the end), so every target is the teacher's own first-k output
                k_=int((~np.isnan(L[0,:,0])).sum()); e=z['ep']; idx=np.arange(len(e)); last=np.array([idx[e==x].max() for x in e])
                L=np.concatenate([L[np.minimum(idx+j*k_,last)][:,0:k_] for j in range((H+k_-1)//k_)],1)[:,:H]
                assert not np.isnan(L).any(), f
        else:
            # label-source control: the same rollout frames, labelled with our own executed actions (next H, clamped at the episode end)
            e=z['ep']; idx=np.arange(len(e)); last=np.array([idx[e==x].max() for x in e])
            L=z['act'][np.minimum(idx[:,None]+np.arange(H),last[:,None])]
        keep=np.ones(len(z['st']),bool) if LBL!='self_ok' else z['ok'][z['ep']-z['ep'].min()] if z['ep'].max()-z['ep'].min()<len(z['ok']) else None
        assert keep is not None, f'episode ids in {f} do not index ok'
        _ph=[x.rsplit(':',1) for x in A.phase_keep.split(',') if x]; _ph=[q for g,q in _ph if fnmatch.fnmatch(f,g)]
        if _ph:
            # --phase_keep GLOB:pre|post,... (P-PHASE, 2026-11-29): from matching rounds keep only frames before (pre) or from (post) each
            # episode's first gripper-close command, to split approach (perception) states from grasp / lift / place (execution) states
            e_=z['ep']; cl_=z['act'][:,6]>0; first_={x:(np.where(cl_&(e_==x))[0].min() if (cl_&(e_==x)).any() else 10**9) for x in np.unique(e_)}
            post_=np.arange(len(e_))>=np.array([first_[x] for x in e_]); keep=keep&(post_ if _ph[0]=='post' else ~post_)
        if A.succ_only and '_self' not in f:
            # --succ_only 1 (outcome-filtered DAgger, after "Do As I Do", arXiv 2610.20989): keep pi0.5's labels only from student
            # episodes that succeeded, dropping supervision collected on trajectories that failed
            e_=z['ep']; keep=keep&z['ok'][e_-e_.min()].astype(bool)
        # --tk_filter 0 (P-BCVP, 2026-11-29): teacher-driven rounds (--takeover 0,0) keep every frame, as plain behaviour cloning on teacher rollouts
        if 'tk' in z.files and A.tk_filter:
            # TILDE-style takeover rounds: keep a takeover episode only if the teacher's recovery succeeded (as TILDE keeps recoveries
            # only on teacher-confirmed success); student-only episodes are kept as in DAgger
            e_=z['ep']; ok_=z['ok'][e_-e_.min()]; tk_=z['tk']; tkep={x for x in np.unique(e_) if tk_[e_==x].any()}
            keep=keep&~np.array([(x in tkep) and not o for x,o in zip(e_,ok_)])
        if A.dlbl!='token':
            # P-V2: velocity-level labels (rt_eval_exp.py --vrec): query points x_t, times t (pi0.5 convention) and pi0.5's velocities
            assert 'vq' in z.files, f; Xq.append(z['xq'][keep]); Tq.append(z['tq'][keep]); Vq.append(z['vq'][keep])
        # --gnd L (P-GND, 2026-11-29): rounds recorded with --rec_tgt carry the target's image position 'tg'; other frames get NaN (no grounding loss)
        Gs.append(z['tg'][keep].astype(np.float32) if 'tg' in z.files else np.full((len(z['st'][keep]),2),np.nan,np.float32))
        # --fit_report (P-CONF-2): per-file frame flags, before the episode's first gripper-close command (pre-grasp chunks)
        if A.phase_src:  # P-PHASE: files matching GLOB keep pre-close frames (chunk timesteps at / after the close masked); all others post-close
            _e=z['ep']; _c=z['act'][:,6]>0; _fc={x:(np.where(_c&(_e==x))[0].min() if (_c&(_e==x)).any() else 10**9) for x in np.unique(_e)}; _fcv=np.array([_fc[x] for x in _e]); _ix=np.arange(len(_e))
            if fnmatch.fnmatch(f,A.phase_src): keep=keep&(_ix<_fcv); MK.append((_ix[:,None]+np.arange(16)[None]<_fcv[:,None])[keep])
            else: keep=keep&(_ix>=_fcv); MK.append(np.ones((int(keep.sum()),16),bool))
        _e=z['ep']; _c=z['act'][:,6]>0; _fc={x:(np.where(_c&(_e==x))[0].min() if (_c&(_e==x)).any() else 10**9) for x in np.unique(_e)}; PC.append((np.arange(len(_e))<np.array([_fc[x] for x in _e]))[keep]); FN.append(f); _f0={x:np.where(_e==x)[0].min() for x in np.unique(_e)}; EF.append((np.arange(len(_e))-np.array([_f0[x] for x in _e]))[keep])
        if A.hist_fix:  # --hist_fix 1 (Codex audit of E-0005, 2026-12-02): the history frame of a DAgger row is its own episode's previous frame
            # if that frame was kept, else the row itself (as at an episode start / live reset padding); the legacy path used the previous
            # FILTERED row, which crosses episode, file and phase boundaries (e.g. frame 0 got the previous episode's last frame)
            _e=z['ep']; _n=len(_e); _same=np.r_[False,_e[1:]==_e[:-1]]; _po=np.where(_same,np.arange(_n)-1,np.arange(_n)); _kp=np.full(_n,-1); _kp[keep]=np.arange(int(keep.sum()))
            _pv=np.where(_kp[_po]>=0,_kp[_po],_kp); PV.append((_pv[keep]+sum(len(x) for x in Ss)).astype(np.int64)); PVE.append(np.array([f'{len(FN)}:{x}' for x in _e[keep]])); PVO.append(np.arange(_n)[keep])
        Os.append(z['ok'][z['ep']-z['ep'].min()][keep].astype(bool)); Fs.append(z['F'][keep]); Ss.append(np.concatenate([nst(z['st']),stage_of(z['act'][:,6],z['ep'])],1)[keep] if A.stage else z['st'][keep]); Ls.append(L[keep]); WMs.append(z['wm'][keep] if 'wm' in z.files else np.ones(int(keep.sum()),np.float32)); z={'st':z['st'][keep],'task':z['task'],**({'desc':z['desc']} if 'desc' in z.files else {})}
        _d=os.path.basename(os.path.dirname(f))
        if _d in TT:
            # --task_text (P-APP, 2026-11-28): rounds collected in LIBERO-Plus store the benchmark task id; map it to its base instruction
            Ts.append(np.full(len(z['st']),names.index(TT[_d][str(int(z['task']))])))
        elif 'desc' in z and str(z['desc']) in names: Ts.append(np.full(len(z['st']),names.index(str(z['desc']))))  # P-CONF: the episode's actual instruction (e.g. the named-B prompt)
        else: Ts.append(np.full(len(z['st']),names.index(loc(f)[int(z['task'])])))  # --rec stores the Spatial-local task id; map it to the 40-task text index
    # --feat pi05 with rollouts recorded by a pi05-feature student (P-PERC, 2026-12-01: --no_demo 1, the rollouts' own pi0.5 features)
    assert A.feat in ('ours','rn50l3','rn50x4h') or A.no_demo, 'DAgger rollouts carry the driving encoder features only'
    if A.rmd_budget:
        # displaced records: state = the undisplaced record's state; appended after the base records, then the history index of a
        # displaced record points at itself (a still object at the displaced position)
        rS=[]; off=0
        for k,f in enumerate(sorted(glob.glob(A.dagger))[:len(RF)]):
            z=np.load(f); rS.append(z['st'][z['rix']])
        NB=sum(len(x) for x in Ss); Fs+=RF; Ss+=rS; Ls+=RL; Ts+=RT; print('rmd files',len(RF),'teacher queries',used,'base',NB,'displaced',sum(len(x) for x in RF),flush=True)
    if A.role_state or A.refit_state:  # P-ROLE: state normalisation refitted on the rollouts (role-relative positions have their own scale)
        _sa=np.concatenate(Ss); smean,sstd=_sa.mean(0),_sa.std(0)+1e-6
    DG=dict(F=torch.tensor(np.concatenate(Fs),device=dev).half(),st=torch.tensor(np.concatenate(Ss) if A.stage else nst(np.concatenate(Ss)),device=dev),
            y=torch.tensor(nac(np.concatenate(Ls).reshape(-1,7)).reshape(-1,H,7),device=dev),t=torch.tensor(np.concatenate(Ts),device=dev))
    DG['nb']=NB if A.rmd_budget else len(DG['st'])
    if A.hist_fix: assert not A.rmd_budget; DG['prev']=torch.tensor(np.concatenate(PV),device=dev); _pv_=np.concatenate(PV); _pe_=np.concatenate(PVE); _po_=np.concatenate(PVO); _sf_=_pv_==np.arange(len(_pv_)); assert (_pe_[_pv_]==_pe_).all() and (_po_[_pv_][~_sf_]==_po_[~_sf_]-1).all(), 'hist_fix index check failed'; print('hist_fix check passed: every history is the same file+episode and, when not itself, exactly the previous frame;',int((DG['prev']==torch.arange(len(DG['prev']),device=dev)).sum()),'of',len(DG['prev']),flush=True)
    if A.phase_src: DG['mk']=torch.tensor(np.concatenate(MK),device=dev); print('phase_src: DAgger frames',len(DG['st']),'pre-close expert frames',int(sum(len(m_) for m_,f_ in zip(MK,FN) if fnmatch.fnmatch(f_,A.phase_src))),'masked label steps',int((~DG['mk']).sum()),flush=True)
    if A.aux_tg:  # --aux_tg W (E-0014, Codex round 26 / LUPI): privileged named-target image position, pre-close frames only (training-time)
        DG['tg']=torch.tensor(np.concatenate(Gs),device=dev); DG['pc']=torch.tensor(np.concatenate(PC),device=dev)
        print('aux_tg: frames with a target position',int((~torch.isnan(DG['tg'][:,0])).sum()),'pre-close',int(DG['pc'].sum()),'supervised',int(((~torch.isnan(DG['tg'][:,0]))&DG['pc']).sum()),flush=True)
    if A.gnd: assert not A.rmd_budget; DG['tg']=torch.tensor(np.concatenate(Gs),device=dev); print('grounding frames',int((~torch.isnan(DG['tg'][:,0])).sum()),flush=True)
    if A.dlbl!='token':
        assert A.space=='teacher', 'velocity labels live in pi0.5 space: use --space teacher'
        DG.update(xq=torch.tensor(np.concatenate(Xq),device=dev),tq=torch.tensor(np.concatenate(Tq),device=dev),vq=torch.tensor(np.concatenate(Vq),device=dev))
    if A.fail_balance:
        # --fail_balance 1 (class-balanced DAgger, 2026-11-24, after g187: labels on failed student episodes carry much of the value):
        # sample DAgger frames so successful and failed episodes contribute equally; weight = n_success / n_fail, set by the data
        o_=np.concatenate(Os); ns_,nf_=o_.sum(),(~o_).sum(); DG['w']=torch.tensor(np.where(o_,1.0,ns_/max(nf_,1)),device=dev,dtype=torch.float32)
        print('fail_balance: frames success',int(ns_),'fail',int(nf_),'fail weight',round(float(ns_/max(nf_,1)),2),flush=True)
    if A.file_balance:  # --file_balance 1: every rollout file (one task x cell) gets equal total sampling weight, independent of episode lengths
        _fw=np.concatenate([np.full(len(x),1.0/len(x)) for x in Ss]); DG['w']=torch.tensor(_fw/_fw.sum(),device=dev,dtype=torch.float32)
        print('file_balance: files',len(Ss),'frames',len(_fw),flush=True)
        if A.early_w:  # --early_w K,P (P-NCON, 2026-12-02): within every file, frames 0..K-1 of each episode share P of the file's weight (the
            # pre-divergence window where the name is the only cue in a within-scene pair); applied identically to both arms
            _K,_P=int(A.early_w.split(',')[0]),float(A.early_w.split(',')[1]); _w=[]
            for x in EF:
                e_=x<_K; _w.append(np.where(e_,_P/max(e_.sum(),1),(1-_P)/max((~e_).sum(),1)))
            _w=np.concatenate(_w); DG['w']=torch.tensor(_w/_w.sum(),device=dev,dtype=torch.float32); print('early_w',_K,_P,'early frames',int(sum((x<_K).sum() for x in EF)),flush=True)
    if A.group_w:  # --group_w GLOB:P (P-MIX, 2026-12-02): DAgger files matching GLOB get total sampling weight P, file-balanced, with --early_w
        # applied inside that group only; all other DAgger frames share 1 - P uniformly (BCall's original per-frame sampling)
        _g,_p=A.group_w.rsplit(':',1); _p=float(_p); _m=[fnmatch.fnmatch(f,_g) and len(x)>0 for f,x in zip(FN,EF)]; assert any(_m) and not all(_m), 'group_w must split the pool'
        _K,_P=(int(A.early_w.split(',')[0]),float(A.early_w.split(',')[1])) if A.early_w else (0,0.0); _w=[]
        ng=sum(_m); no=sum(len(x) for x,m_ in zip(EF,_m) if not m_)
        assert len(WMs)==len(EF)==len(_m); print('E35 labelled rows in group',int(sum(w_.sum() for w_,m2 in zip(WMs,_m) if m2)),'of',int(sum(len(w_) for w_,m2 in zip(WMs,_m) if m2)),flush=True)
        for x,m_,wm_ in zip(EF,_m,WMs):  # E-0035: wm_ = 1 on rows with a teacher label, 0 on history-only rows (kept so hist_fix finds the previous frame, never sampled)
            if m_:
                e_=x<_K; fw=_p/ng; _w.append(np.where(e_,fw*_P/max(e_.sum(),1),fw*(1-_P)/max((~e_).sum(),1)) if _K else fw*wm_/max(float(wm_.sum()),1.0))  # files emptied by tk_filter carry no rows
            else: _w.append(np.full(len(x),(1-_p)/no))
        _w=np.concatenate(_w); DG['w']=torch.tensor(_w/_w.sum(),device=dev,dtype=torch.float32)
        print('group_w',_g,_p,'group files',ng,'other frames',no,'early_w in group',_K,_P,flush=True)
    if A.aux_tg:  # Codex round 27: weighted share of DAgger draws that carry the aux target, by frame position in the episode
        _v=((~torch.isnan(DG['tg'][:,0]))&DG['pc']).cpu().numpy(); _ef=np.concatenate(EF); _w=DG['w'].cpu().numpy() if 'w' in DG else np.full(len(_v),1.0/len(_v))
        print('aux_tg weighted valid share of DAgger draws: frame 0 %.4f, frames 1-7 %.4f, frames 8+ %.4f'%(_w[_v&(_ef==0)].sum(),_w[_v&(_ef>=1)&(_ef<=7)].sum(),_w[_v&(_ef>=8)].sum()),flush=True)
    print('dagger frames',len(DG['st']),flush=True)
def dbatch(n):
    ix=torch.multinomial(DG['w'],n,replacement=True) if 'w' in DG else torch.randint(0,len(DG['st']),(n,),device=dev); h=torch.stack([ix,DG['prev'][ix] if A.hist_fix else torch.where(ix>=DG['nb'],ix,torch.clamp(ix-1,min=0))],1)
    global LASTH; LASTH=h
    return (qn(DG['F'][h].float()/Is),DG['st'][h],Tg(DG['t'][ix]),DG['y'][ix])+((DG['mk'][ix],) if A.phase_src else ())
def vloss(n):
    # velocity regression at the recorded query points: student flow time s = 1 - t and student velocity = -(pi0.5 velocity)
    ix=torch.randint(0,len(DG['st']),(n,),device=dev); h=torch.stack([ix,torch.clamp(ix-1,min=0)],1); k=torch.randint(0,DG['xq'].shape[1],(n,),device=dev)
    x=DG['xq'][ix,k]; tt=1-DG['tq'][ix,k]; return ((p.vel(DG['F'][h].float()/Is,DG['st'][h],Tg(DG['t'][ix]),x,tt)+DG['vq'][ix,k])**2).mean()
assert A.role_state<2 or A.no_demo, 'role_state 2/3: rollouts only (demos carry no poses)'
p=SpPolicy(H=H,w=A.w,blocks=A.blocks,tsa=A.tsa,state=15 if A.role_state in (2,3) else 11 if A.stage else 8)
GRID=14 if A.feat in ('rn50l3','rn50x4h') else 7
if GRID!=7:
    yy,xx=torch.meshgrid(torch.linspace(-1,1,GRID),torch.linspace(-1,1,GRID),indexing='ij'); p.xy=torch.stack([xx.flatten(),yy.flatten()],-1)
if A.init_ckpt: p.load_state_dict(_C0['sd']); print('initialised from',A.init_ckpt,flush=True)
p=p.to(dev)
if A.aux_tg:  # auxiliary head on the last residual block's output (not used at inference; stripped from the saved state dict)
    p.aux=nn.Linear(A.w,2).to(dev); AUXH={}
    p.b[-1].register_forward_hook(lambda m_,i_,o_:AUXH.__setitem__('h',o_))
op=torch.optim.AdamW(p.parameters(),3e-4,weight_decay=1e-4); sc=torch.optim.lr_scheduler.CosineAnnealingLR(op,A.iters); t0=time.time()
if A.fit_report:
    # --fit_report 1 --iters 0 (P-CONF-2, Codex round 20): the head's fit to its assigned expert actions, by rollout file (task x cell),
    # mean L1 in normalised action space over 16-step chunks, on a fixed sample of up to 1024 frames per file, all frames and pre-grasp frames
    torch.manual_seed(0); fid=np.concatenate([np.full(len(x),i) for i,x in enumerate(Ss)]); pc=np.concatenate(PC); R={}
    with torch.no_grad():
        for i,f in enumerate(FN):
            ix=np.where(fid==i)[0]
            if not len(ix): continue
            ix=np.sort(ix[np.random.RandomState(0).choice(len(ix),min(1024,len(ix)),replace=False)]); ixt=torch.tensor(ix,device=dev); h=torch.stack([ixt,DG['prev'][ixt] if A.hist_fix else torch.clamp(ixt-1,min=0)],1)
            e=(p.act(DG['F'][h].float()/Is,DG['st'][h],Tg(DG['t'][ixt]))-DG['y'][ixt]).abs().mean((1,2)).cpu().numpy()
            R[os.path.basename(f)]=dict(all=float(e.mean()),pre=(float(e[pc[ix]].mean()) if pc[ix].any() else None),n=int(len(ix)))
    print('FIT '+json.dumps(R),flush=True); sys.exit(0)
def fm(im,s,t,y,mk=None):
    tt=torch.rand(len(y),device=dev); n=torch.randn_like(y); x=n+(y-n)*tt[:,None,None]; e=(p.vel(im,s,t,x,tt)-(y-n))**2
    if mk is None: return e.mean()
    return (e*mk[:,:,None]).sum()/(mk.sum()*e.shape[-1]).clamp(min=1)  # P-PHASE: masked chunk timesteps carry no loss
for it in range(A.iters):
    if DG is not None and A.mix=='uniform':
        # --mix uniform (plateau test, QUEUE 2026-11-23 13:0x): each frame of demos + all DAgger rounds equally likely, instead of a fixed 50/50
        nd=int(np.random.binomial(512,len(DG['st'])/(len(DG['st'])+len(tr)))); nd=min(max(nd,1),511)
        l=(fm(*batch(tr[np.random.randint(0,len(tr),512-nd)]))*(512-nd)+fm(*dbatch(nd))*nd)/512
    else:
        # --no_demo 1 (P-PERC): train on the recorded rollouts only (both arms of the perception oracle use the same recipe)
        if A.no_demo:
            l=fm(*dbatch(512))
            if A.aux_tg:
                ix_=LASTH[:,0]; tg_=DG['tg'][ix_]; m_=(~torch.isnan(tg_[:,0]))&DG['pc'][ix_]
                if m_.any(): l=l+A.aux_tg*((p.aux(AUXH['h'])[m_]-tg_[m_])**2).mean()  # MSE over both coordinates and valid pre-close rows (Codex round 27)
            op.zero_grad(); l.backward(); nn.utils.clip_grad_norm_(p.parameters(),5); op.step(); sc.step(); continue
        l=fm(*batch(tr[np.random.randint(0,len(tr),512 if DG is None else 256)]))
        if DG is not None and A.dlbl=='vel': l=(l+vloss(256))/2
        elif DG is not None and A.dlbl=='both': l=(l+(fm(*dbatch(256))+vloss(256))/2)/2
        elif DG is not None: l=(l+fm(*dbatch(256)))/2
        if DG is not None and A.aux_tg and A.mix!='uniform' and A.dlbl=='token':  # the hook holds the DAgger batch's hidden state (last forward)
            ix_=LASTH[:,0]; tg_=DG['tg'][ix_]; m_=(~torch.isnan(tg_[:,0]))&DG['pc'][ix_]
            if m_.any():
                la_=A.aux_tg*((p.aux(AUXH['h'])[m_]-tg_[m_])**2).mean()  # MSE over both coordinates and valid pre-close rows (Codex round 27)
                if it%2000==0:  # gradient norms of the action loss and the aux loss at the shared last block (Codex round 27)
                    _pp=[q for q in p.b[-1].parameters()]; g1=torch.autograd.grad(l,_pp,retain_graph=True,allow_unused=True); g2=torch.autograd.grad(la_,_pp,retain_graph=True,allow_unused=True)
                    nrm=lambda g:float(torch.sqrt(sum((x**2).sum() for x in g if x is not None)))
                    print('aux grad norms at it',it,'action %.4g aux %.4g | aux loss %.4f, supervised rows in batch %d'%(nrm(g1),nrm(g2),la_.item()/max(A.aux_tg,1e-9),int(m_.sum())),flush=True)
                l=l+la_
        if DG is not None and A.gnd:
            # P-GND: cross-entropy from the true target map to the tsa agentview attention of both frames of the DAgger batch just used
            tg_=DG['tg'][LASTH]; ok_=~torch.isnan(tg_[...,0]); la_=torch.log(p.last_att[:,:,0,:]+1e-9)
            if ok_.any():
                T_=gnd_map(tg_[ok_]); ce_=-(T_*la_[ok_]).sum(-1).mean(); l=l+A.gnd*ce_
                if it%10000==0: print('gnd ce',round(ce_.item(),3),'(target-map entropy',round(-(T_*torch.log(T_+1e-9)).sum(-1).mean().item(),3),') attention mass on target cells',round((p.last_att[:,:,0,:][ok_]*(T_>0.05)).sum(-1).mean().item(),3),flush=True)
    op.zero_grad(); l.backward(); nn.utils.clip_grad_norm_(p.parameters(),5); op.step(); sc.step()
    if it%10000==0 or it==A.iters-1:
        with torch.no_grad(): im,s,t,y=(dbatch(2048) if A.no_demo else batch(va[:4096])); print(it,round(l.item(),4),'val L1',round((p.act(im,s,t)-y).abs().mean().item(),4),round(time.time()-t0),flush=True)
if A.aux_tg: torch.save(p.aux.state_dict(),f'{S}/ckpt/{A.out}.aux')  # side file for the target-readout diagnostic
torch.save(dict(state_dim=(15 if A.role_state in (2,3) else 11 if A.stage else 8),role_state=A.role_state,camframe=A.camframe,lookat=(CF.L10_LOOKAT if A.camframe else None),stage=A.stage,sd={k_:v_ for k_,v_ in p.state_dict().items() if not k_.startswith('aux.')} if A.aux_tg else p.state_dict(),Is=Is,smean=smean,sstd=sstd,amin=amin,amax=amax,feat={'ours':'x4dn3','pi05':'pi05','rn50l3':'rn50l3','rn50x4h':'rn50x4h'}[A.feat],suite=A.suite,grid=GRID,H=H,w=A.w,blocks=A.blocks,tsa=A.tsa,t2=vars(A)),f'{S}/ckpt/{A.out}')
print('saved',A.out,flush=True)
