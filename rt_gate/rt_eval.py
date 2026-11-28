# Real-time LIBERO test. Time runs at the simulator's 20 Hz while a policy thinks, and the target object can ride a moving belt.
#  --d    inference latency in control steps (1 step = 50 ms)
#  --mode sync : robot holds still during inference, then runs E actions
#         async: robot keeps running its old plan; the new plan arrives d steps after its observation, entered at offset d
#  --v    belt speed in cm/s within +-amp cm of the start point; the belt lets go once the object is lifted --rel m
#  --belt tri : back and forth (periodic);  rand: reverses at random times, mean run --tau s (not periodic)
#  --vset 0,5,10 : draw each episode's speed from this list (data collection);  --rec f.npz : save per-step features, state, action
#  --ff k : oracle feed-forward: while the object rides the belt, add k x (true belt velocity) to the arm command (k=1: the arm co-moves with the object). Upper bound for aiming ahead.
#  --trace 1 : add per-step object / hand position, gripper command and belt velocity to each row, plus the final positions of the task objects
#  --frames f.npz : save camera frames of the first episode, for figures
import sys,os,json,argparse,numpy as np,torch,time
G='/NAS/SJ/POSTECH/dl_imp/project/vla_gate'; sys.path.insert(0,G); S='/SSD/dl_imp_vla'
a=argparse.ArgumentParser(); a.add_argument('--policy',default='global'); a.add_argument('--suite',default='libero_spatial'); a.add_argument('--task',type=int); a.add_argument('--eps',type=int,default=10)
a.add_argument('--E',type=int,default=8); a.add_argument('--d',type=int,default=0); a.add_argument('--mode',default='async'); a.add_argument('--v',type=float,default=0.0); a.add_argument('--amp',type=float,default=5.0); a.add_argument('--axis',type=int,default=1)
a.add_argument('--nfe',type=int,default=8); a.add_argument('--init0',type=int,default=0); a.add_argument('--rel',type=float,default=0.005); a.add_argument('--npu',type=int,default=0); a.add_argument('--ckpt',default=''); a.add_argument('--out'); a.add_argument('--seed',type=int,default=1000); a.add_argument('--dev',default='cpu'); a.add_argument('--wallcap',type=int,default=6000)
a.add_argument('--belt',default='tri'); a.add_argument('--tau',type=float,default=1.0); a.add_argument('--vset',default=''); a.add_argument('--rec',default=''); a.add_argument('--frames',default=''); a.add_argument('--probe',type=int,default=0); a.add_argument('--hgap',type=int,default=1); a.add_argument('--inpaint',type=int,default=0); a.add_argument('--safe',type=int,default=0); a.add_argument('--ens',type=float,default=-1); a.add_argument('--bid',type=int,default=0); a.add_argument('--grel',type=float,default=0); a.add_argument('--dauto',type=int,default=0); a.add_argument('--pnoise',type=float,default=0); a.add_argument('--pblur',type=float,default=0); a.add_argument('--pbright',type=float,default=1.0); a.add_argument('--pi',default=''); a.add_argument('--ff',type=float,default=0); a.add_argument('--trace',type=int,default=0); A=a.parse_args()
torch.set_num_threads(2); dev=A.dev if A.policy=='sp' else 'cpu'
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env,make_env_pre_post_processors; from lerobot.envs.utils import preprocess_observation,add_envs_task
cfg=LiberoEnv(task=A.suite,task_ids=[A.task],observation_height=256,observation_width=256); env=make_env(cfg,n_envs=1)[A.suite][A.task]; pre,_=make_env_pre_post_processors(cfg,None)
desc=env.call('task_description')[0]; maxs=env.call('_max_episode_steps')[0]; w=env.envs[0]; R=w._env.env; R.horizon=10**8

def clip_setup(name='RN50',size=224):
    import open_clip
    m,_,_=open_clip.create_model_and_transforms(name,pretrained='openai',device=dev); m.eval(); tok=open_clip.get_tokenizer(name)
    with torch.no_grad(): txt=torch.nn.functional.normalize(m.encode_text(tok([desc]).to(dev)).float(),dim=-1)
    mean=torch.tensor([0.48145466,0.4578275,0.40821073],device=dev).view(1,3,1,1); std=torch.tensor([0.26862954,0.26130258,0.27577711],device=dev).view(1,3,1,1)
    prep=lambda x:(torch.nn.functional.interpolate(x.float().to(dev),size=(size,size),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)-mean)/std
    return m,txt,prep
def camfx(x):  # simulated camera: brightness gain, Gaussian blur (sigma in px), pixel noise (std, 0-1 scale)
    if A.pbright!=1.0: x=(x*A.pbright).clamp(0,1)
    if A.pblur>0:
        r=int(3*A.pblur)+1; g=torch.exp(-torch.arange(-r,r+1,dtype=x.dtype,device=x.device)**2/(2*A.pblur**2)); g=g/g.sum(); C_=x.shape[1]
        x=torch.nn.functional.conv2d(torch.nn.functional.pad(x,(r,r,0,0),mode='replicate'),g.view(1,1,1,-1).repeat(C_,1,1,1),groups=C_)
        x=torch.nn.functional.conv2d(torch.nn.functional.pad(x,(0,0,r,r),mode='replicate'),g.view(1,1,-1,1).repeat(C_,1,1,1),groups=C_)
    if A.pnoise: x=(x+A.pnoise*torch.randn_like(x)).clamp(0,1)
    return x
class GlobalP:
    H=16
    def __init__(s,ck='gate_RN50_flow_s0.pt'):
        from common import Policy
        C=torch.load(f'{S}/ckpt/{A.ckpt or ck}',weights_only=False,map_location='cpu'); s.C=C; s.p=Policy(dim=C['dim'],hist=C['hist'],H=C['H'],mode=C['mode'],views=C.get('views',2)).eval(); s.p.load_state_dict(C['sd'])
        s.m,s.txt,s.prep=clip_setup(); s.Im,s.Is,s.sm,s.ss,s.amin,s.amax=[torch.tensor(C[k]) for k in ['Imean','Istd','smean','sstd','amin','amax']]
    def feat(s,o):
        with torch.no_grad(): I=torch.stack([s.m.encode_image(s.prep(o[k])).float() for k in ['observation.images.image','observation.images.image2']],1)
        return (I-s.Im)/s.Is
    def plan(s,o1,o0,f=None,pre_a=None,ref=None):
        f=[s.feat(o1),s.feat(o0)]; st=[(o['observation.state']-s.sm)/s.ss for o in (o1,o0)]
        pl=s.p.act(torch.stack(f,1),torch.stack(st,1),s.txt,steps=A.nfe)
        return ((pl[0]+1)/2*(s.amax-s.amin)+s.amin).numpy()
class SpP:
    H=16
    def __init__(s):
        os.environ['MODE']='flow'; from train_sp import SpPolicy
        C=torch.load(f"{S}/ckpt/{A.ckpt or 'sp_RN50_flow_s0.pt'}",weights_only=False,map_location='cpu'); s.C=C; s.H=C.get('H',16); s.p=SpPolicy(H=s.H).eval(); fe=C.get('feat','rn50sp')
        s.m,s.txt,s.prep=clip_setup(); v=s.m.visual; s.trunk=lambda x:v.layer4(v.layer3(v.layer2(v.layer1(v.stem(x)))))
        if fe!='rn50sp':  # encoder-sweep variant (enc_sweep/enc.py): its own trunk, input size, grid and PCA
            sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/enc_sweep'); from enc import trunk; s.trunk,size,G,_=trunk(fe,dev); _,_,s.prep=clip_setup(size=size)
            y,x=torch.meshgrid(torch.linspace(-1,1,G),torch.linspace(-1,1,G),indexing='ij'); s.p.xy=torch.stack([x.flatten(),y.flatten()],-1)
        s.rtc=C.get('rtc',0)
        if s.rtc: from rtc_mod import add_mask; add_mask(s.p,s.H)
        s.p.load_state_dict(C['sd']); s.p.to(dev)
        Pz=np.load(f'{S}/feat/{fe}_pca.npz'); s.P=torch.tensor(Pz['P'],device=dev); s.mu=torch.tensor(Pz['mu'],device=dev); s.sm,s.ss,s.amin,s.amax=[torch.tensor(C[k]) for k in ['smean','sstd','amin','amax']]
        if A.npu:
            from npu_client import NPU; s.npu=NPU(n=49*64*4); s.Mp=np.load(f'{S}/sp_npu_map.npz') if fe=='rn50sp' else None  # x4d: chip already outputs the final 64 channels
    def feat(s,o):
        v=s.m.visual; r=[]
        if A.npu:  # real Hailo-8L spatial features, then the linear channel map fitted on calibration frames only
            for k in ['observation.images.image','observation.images.image2']:
                x=torch.nn.functional.interpolate(o[k].float(),size=(224,224),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)
                u=(x*255).round().byte().permute(0,2,3,1).numpy()[0]; y=s.npu.embed(u).reshape(49,64); y=((y-s.Mp['mx'])@s.Mp['W']+s.Mp['my']) if s.Mp is not None else y; r.append(torch.tensor(y/s.C['Is'],dtype=torch.float32)[None])
            return torch.stack(r,1).to(dev)
        with torch.no_grad():
            for k in ['observation.images.image','observation.images.image2']:
                im_=camfx(o[k].float()); h=s.trunk(s.prep(im_)).float(); h=h.permute(0,2,3,1).reshape(1,-1,h.shape[1]); r.append((h-s.mu)@s.P/s.C['Is'])  # --pnoise: camera pixel noise (std, 0-1 scale)
        return torch.stack(r,1)
    def plan(s,o1,o0,f=None,pre_a=None,ref=None):
        st=[((o['observation.state']-s.sm)/s.ss).to(dev) for o in (o1,o0)]; f=f or (s.feat(o1),s.feat(o0)); img,S_=torch.stack(list(f),1),torch.stack(st,1)
        if ref is not None and len(ref)>0 and A.bid>1:  # bidirectional decoding, backward-coherence term (Liu et al. 2024): sample K, keep the one closest to the old plan
            K=A.bid; cands=s.p.act(img.repeat(K,1,1,1,1),S_.repeat(K,1,1),s.txt.repeat(K,1),steps=A.nfe).cpu(); cands=(cands+1)/2*(s.amax-s.amin)+s.amin
            m=len(ref); r=torch.tensor(np.stack(ref),dtype=torch.float32); sc_=(s.amax-s.amin)+1e-6; dist=(((cands[:,:m]-r[None])/sc_)**2).sum((1,2))
            return cands[int(dist.argmin())].numpy()
        if pre_a is None or len(pre_a)==0: pl=s.p.act(img,S_,s.txt,steps=A.nfe).cpu()
        else:  # --inpaint: the first k actions are already committed (they run while this plan is computed); pin them on the flow path
            k=min(len(pre_a),s.H); y=torch.tensor(np.clip(2*(np.asarray(pre_a[:k])-s.amin.numpy())/(s.amax-s.amin).numpy()-1,-1,1),dtype=torch.float32,device=dev)[None]
            with torch.no_grad():
                nz=torch.randn(1,s.H,7,device=dev); a=nz.clone(); dt=1/A.nfe
                if s.rtc:  # training-time RTC: committed prefix is given clean, with its mask
                    s.p.inp.mask=(torch.arange(s.H,device=dev)[None]<k).float(); a[:,:k]=y
                    for j in range(A.nfe): a=a+dt*s.p.vel(img,S_,s.txt,a,torch.full((1,),j*dt,device=dev)); a[:,:k]=y
                    s.p.inp.mask=None
                else:
                    for j in range(A.nfe):
                        a=a+dt*s.p.vel(img,S_,s.txt,a,torch.full((1,),j*dt,device=dev)); a[:,:k]=nz[:,:k]+(y-nz[:,:k])*((j+1)*dt)
            pl=a.cpu()
        return ((pl[0]+1)/2*(s.amax-s.amin)+s.amin).numpy()
class SmolP:
    H=50
    def __init__(s):
        from lerobot.policies.smolvla.modeling_smolvla import SmolVLAPolicy; from lerobot.policies.factory import make_pre_post_processors
        path=f'{S}/smolvla_libero'; s.p=SmolVLAPolicy.from_pretrained('HuggingFaceVLA/smolvla_libero').to(A.dev).eval()
        s.pre,s.post=make_pre_post_processors(policy_cfg=s.p.config,pretrained_path='HuggingFaceVLA/smolvla_libero',preprocessor_overrides={'device_processor':{'device':A.dev}})
    def plan(s,o1,o0,f=None,pre_a=None,ref=None):
        o=add_envs_task(env,dict(o1)); o=s.pre(o)
        with torch.no_grad(): s.p.reset(); c=s.p.predict_action_chunk(o)
        return s.post(c).float().cpu().numpy()[0]
class PiP:  # --policy pi: the whole policy runs on the Raspberry Pi (Hailo encoder + NumPy flow head) through an SSH tunnel
    H=16
    def __init__(s):
        import socket,pandas as pd; s.c=socket.create_connection(('127.0.0.1',9912)); s.c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
        names=list(pd.read_parquet(f'{S}/data/lerobot_libero/meta/tasks.parquet').sort_values('task_index').index); s.tid=names.index(desc); s.ms=[]
    def fr(s,o,k):
        im_=camfx(o[k].float())  # camera effects, as for --policy sp
        x=torch.nn.functional.interpolate(im_,size=(224,224),mode='bicubic',align_corners=False,antialias=True).clamp(0,1); return (x*255).round().byte().permute(0,2,3,1).numpy()[0].tobytes()
    def plan(s,o1,o0,f=None,pre_a=None,ref=None):
        import struct; ks=['observation.images.image','observation.images.image2']
        msg=struct.pack('ii',s.tid,A.nfe)+b''.join(s.fr(o,k) for o in (o1,o0) for k in ks)+np.concatenate([o1['observation.state'][0].numpy(),o0['observation.state'][0].numpy()]).astype(np.float32).tobytes()
        t0=time.time(); s.c.sendall(msg); n=16*7*4+3*4; b=bytearray()
        while len(b)<n: b+=s.c.recv(n-len(b))
        a=np.frombuffer(bytes(b[:16*7*4]),dtype=np.float32).reshape(16,7).copy(); tm=np.frombuffer(bytes(b[16*7*4:]),dtype=np.float32)
        s.last_ms=float(tm[0]+tm[2]); s.ms.append((float(tm[0]),float(tm[1]),float(tm[2]),1e3*(time.time()-t0))); return a
P={'global':GlobalP,'sp':SpP,'smolvla':SmolP,'pi':PiP}[A.policy]()
name=R.obj_of_interest[0]; jn=R.get_object(name).joints[-1]; qa=R.sim.model.get_joint_qpos_addr(jn)[0]; va=R.sim.model.get_joint_qvel_addr(jn)[0]; bid=R.obj_body_id[name]
if A.probe: exec(open(os.environ.get('PROBE','/NAS/SJ/POSTECH/dl_imp/project/rt_gate/track_gain.py')).read())
noop_safe=np.zeros((1,7)); noop_safe[0,6]=-1.0; clear=[]; DD=[]
FF_GAIN=0.0127  # measured: OSC moves the hand 0.0127 m per step per unit of action (steady state, linear 0.05-0.2)
dt=R.control_timestep; rows=[]; t0=time.time(); w.init_state_id=A.init0
REC=dict(F=[],st=[],act=[],ep=[]); FR=[]; vset=[float(x) for x in A.vset.split(',')] if A.vset else None
for ep in range(A.eps):
    torch.manual_seed(A.seed+ep); np.random.seed(A.seed+ep)
    br=np.random.RandomState(A.seed+ep+7777); v=float(br.choice(vset)) if vset else A.v
    obs,_=env.reset(seed=[A.seed+ep]); z0=R.sim.data.qpos[qa+2]; start=R.sim.data.qpos[qa+A.axis]; sign=(1 if ep%2==0 else -1) if A.belt=='tri' else int(br.choice([-1,1])); off=0.0; held=False; TR=[]
    lo,hi=-A.amp/100,A.amp/100
    if A.safe and v>0:  # --safe: shrink the belt range so the target never hits another object (dry run, then restore)
        s0=R.sim.get_state().flatten().copy(); others={k:b for k,b in R.obj_body_id.items() if k!=name}; ref={k:R.sim.data.body_xpos[b].copy() for k,b in others.items()}
        lim=[]
        for sg in (1,-1):
            R.sim.set_state_from_flattened(s0); R.sim.forward(); w0=start; L=A.amp/100
            for k in range(1,int(A.amp/0.25)+1):
                R.sim.data.qpos[qa+A.axis]=start+sg*k*0.0025; R.sim.data.qvel[va+A.axis]=0; R.sim.forward(); env.step(noop_safe)
                moved=max(np.linalg.norm(R.sim.data.body_xpos[b]-ref[o_]) for o_,b in others.items()); rose=R.sim.data.qpos[qa+2]-z0
                if moved>0.003 or rose>0.005: L=max((k-3)*0.0025,0.0); break
            lim.append(L)
        hi,lo=lim[0],-lim[1]; R.sim.set_state_from_flattened(s0); R.sim.forward(); clear.append((hi,lo))
    prev=obs; plan=None; t_plan=0; pend=None; nxt=0; t=0; acts=0; ok=False; t_ok=None; t_lift=None; grip=-1.0; ninf=0; holds=0; dmin=9.0
    done=False; FC={}; OB={}; PL=[]; DD.clear()
    while acts<maxs and t<A.wallcap and not done:
        OB[t]=obs; OB.pop(t-A.hgap-A.d-3,None)  # observation history; the policy's older frame is A.hgap steps back
        if A.rec or (A.frames and ep==0):
            oc=pre(preprocess_observation(obs))
            if A.rec:
                FC[t]=P.feat(oc); FC.pop(t-A.d-A.hgap-3,None); REC['F'].append((FC[t][0]*P.C['Is']).half().cpu().numpy()); REC['st'].append(oc['observation.state'][0].numpy()); REC['ep'].append(ep)
            if A.frames and ep==0 and t%4==0: FR.append((oc['observation.images.image'][0].permute(1,2,0).numpy()*255).astype(np.uint8))
        for _ in range(2):  # twice, so a plan can arrive and the next inference start on the same step
            if pend is None and t>=nxt:
                pa=[]; g=grip
                if A.inpaint and A.mode=='async':  # actions that will execute during the next A.d steps (current plan, else hold)
                    for k in range(A.d):
                        ix=t+k-t_plan
                        if plan is not None and ix<P.H: pa.append(plan[ix][:7]); g=float(plan[ix][6])
                        else: pa.append(np.array([0,0,0,0,0,0,g],dtype=np.float32))
                ref=[plan[t+k-t_plan][:7] for k in range(P.H) if plan is not None and t+k-t_plan<P.H] if A.bid>1 else []  # --bid K: old plan's remaining actions, aligned to this plan
                pend=(t,obs,OB[max(t-A.hgap,0)],pa,ref)
                if A.dauto:  # --dauto: compute now and let the plan arrive after the time it really took (Pi compute, 50 ms per step)
                    pl_=P.plan(pre(preprocess_observation(obs)),pre(preprocess_observation(pend[2]))); dd=max(1,int(np.ceil(P.last_ms/50.0))); pend=pend+(pl_,dd); DD.append(dd)
            if pend is not None and t==pend[0]+(pend[6] if A.dauto else A.d):
                o1=pre(preprocess_observation(pend[1])); o0=pre(preprocess_observation(pend[2])); plan=pend[5] if A.dauto else P.plan(o1,o0,(FC[pend[0]],FC[max(pend[0]-A.hgap,0)]) if A.rec else None,pre_a=pend[3] if A.inpaint else None,ref=pend[4]); ninf+=1
                if A.mode=='sync': t_plan=t; nxt=t+A.E
                else: dcur=pend[6] if A.dauto else A.d; t_plan=pend[0]; nxt=t+max(min(A.E,P.H-dcur),dcur)-dcur  # next plan lands before this one runs out, or back-to-back if it cannot
                if A.ens>=0: PL.append((t_plan,plan)); PL[:]=[q for q in PL if t-q[0]<P.H]  # --ens m: ACT temporal ensembling (Zhao et al. 2023)
                pend=None
        i=t-t_plan
        cand=[(q[1][t-q[0]],q[0]) for q in PL if 0<=t-q[0]<P.H] if A.ens>=0 else []
        if cand:  # weights exp(-m*k), k=0 for the oldest prediction, as in ACT
            cand.sort(key=lambda z:z[1]); wts=np.exp(-A.ens*np.arange(len(cand))); act=(np.stack([c[0] for c in cand])*wts[:,None]).sum(0)/wts.sum(); act=act.astype(np.float64); grip=float(act[6]); acts+=1
        elif plan is not None and i<min(P.H,A.E if A.mode=='sync' else P.H): act=plan[i].astype(np.float64); grip=float(act[6]); acts+=1
        else: act=np.array([0,0,0,0,0,0,grip],dtype=np.float64); holds+=1
        if A.rec: REC['act'].append(act[:7].astype(np.float32))
        vcur=0.0
        if v>0 and not held:
            gd=float(np.linalg.norm((R.sim.data.site_xpos[R.robots[0].eef_site_id]-R.sim.data.body_xpos[bid])[:2]))
            if R.sim.data.qpos[qa+2]-z0>A.rel: held=True; t_lift=t
            elif A.grel and grip>0 and gd<A.grel: held=True; t_grel=t  # --grel r: belt also lets go once the gripper is closing within r m of the object (it holds it)
            else:
                if A.belt=='rand' and br.rand()<dt/A.tau: sign=-sign
                s=v/100*dt*sign
                if not (lo<=off+s<=hi): sign=-sign; s=-s
                if not (lo<=off+s<=hi): s=0.0  # no room at all: the belt stays put
                off+=s; R.sim.data.qpos[qa+A.axis]+=s; R.sim.data.qvel[va+A.axis]=s/dt; R.sim.forward()
                vcur=s/dt
        elif t_lift is None and R.sim.data.qpos[qa+2]-z0>0.005: t_lift=t
        if A.ff and vcur: act=act.copy(); act[A.axis]+=A.ff*vcur*dt/FF_GAIN  # --ff k: oracle feed-forward, arm co-moves with the belt (k=1: same speed) while the object rides it
        ee=R.sim.data.site_xpos[R.robots[0].eef_site_id]; dmin=min(dmin,float(np.linalg.norm((ee-R.sim.data.body_xpos[bid])[:2])))
        if A.trace: TR.append([t]+[round(float(x),4) for x in R.sim.data.body_xpos[bid]]+[round(float(x),4) for x in R.sim.data.site_xpos[R.robots[0].eef_site_id]]+[round(float(act[6]),2),round(vcur,3),int(held)]+[round(float(x),5) for x in R.sim.data.qpos[R.robots[0]._ref_gripper_joint_pos_indexes]])  # t, object xyz, hand xyz, gripper command, belt velocity, held, finger joint positions (2)
        prev=obs; obs,r,term,trunc,info=env.step(act[None]); t+=1
        if 'final_info' in info:
            fi=info['final_info']['is_success']; ok|=bool(np.any(fi))
        if 'is_success' in info: ok|=bool(np.any(info['is_success']))
        if ok and t_ok is None: t_ok=t
        done=bool(term[0] or trunc[0])
    rows.append(dict(ep=ep,v=v,dd=(DD[:] if A.dauto else None),clear=(clear[-1] if A.safe and v>0 else None),ok=bool(ok),t_ok=t_ok,t_lift=t_lift,t=t,acts=acts,holds=holds,ninf=ninf,dmin=dmin)); print(A.policy,A.task,ep,rows[-1],round(time.time()-t0),flush=True)
    if A.trace: rows[-1].update(tr=TR,poi={k:[round(float(x),4) for x in R.sim.data.body_xpos[R.obj_body_id[k]]] for k in R.obj_of_interest},z0=round(float(z0),4))
if A.rec: np.savez(A.rec,F=np.stack(REC['F']),st=np.stack(REC['st']),act=np.stack(REC['act']),ep=np.array(REC['ep']),ok=np.array([r['ok'] for r in rows]),task=A.task)
if A.frames: np.savez_compressed(A.frames,fr=np.stack(FR),ok=rows[0]['ok'],t_ok=rows[0]['t_ok'] or -1)
json.dump(dict(args=vars(A),desc=desc,pi_ms=getattr(P,'ms',None),rows=rows,rate=float(np.mean([r['ok'] for r in rows]))),open(A.out,'w')); print('RATE',np.mean([r['ok'] for r in rows]))
