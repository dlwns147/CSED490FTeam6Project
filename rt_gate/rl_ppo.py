# Q28: PPO fine-tuning of the flow head at the board's delay, with a learned value baseline and potential-based reward shaping.
# Rollouts: rt_eval_exp.py --rlrec --trace 1 (each decision keeps the flow start noise a0, the executed chunk = flow(a0) + N(0, SIG^2), and its time step t).
# Reward per decision k (covering steps t_k .. t_{k+1}): r_k = GAMMA*Phi(t_{k+1}) - Phi(t_k) (+1 at the end if the task succeeded), with
# Phi(t) = -W_D * xy distance(hand, bowl) + W_L * min(lift, 5 cm)   (potential-based shaping: Ng, Harada & Russell 1999, keeps the optimal policy).
# Update: PPO clipped surrogate on the Gaussian log-likelihood of the executed steps (gradient through the 4 flow steps), GAE(lambda) with a value MLP,
# plus a held-out probe each PROBE iterations: the current mean policy (no exploration) on fixed jobs.
#   python rl_ppo.py OUTDIR [iters] [workers] [eps]       (env RL_LR overrides the policy lr)
import os,sys,json,glob,subprocess,time,numpy as np,torch,torch.nn as nn
os.environ['MODE']='flow'; sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); from train_sp import SpPolicy
S='/SSD/dl_imp_vla'; OUT=sys.argv[1]; IT=int(sys.argv[2]) if len(sys.argv)>2 else 20; NW=int(sys.argv[3]) if len(sys.argv)>3 else 40; EP=int(sys.argv[4]) if len(sys.argv)>4 else 5
SIG=0.1; LR=float(os.environ.get('RL_LR','1e-6')); CLIP=0.2; EPOCHS=4; GAMMA=0.99; LAM=0.95; W_D=10.0; W_L=20.0; D_,E_=2,8; PROBE=3; NPROBE=8
dev='cuda:0'; tag=os.path.basename(OUT.rstrip('/')); os.makedirs(OUT,exist_ok=True); rng=np.random.default_rng(1)
Z=torch.load(f'{S}/handover/part1/x4dn3_pi_full.pt',map_location='cpu',weights_only=False); TXT=Z['T'].float(); NAMES=list(Z['names'])
C=torch.load(f'{S}/ckpt/si3v_x4dn3.pt',map_location='cpu',weights_only=False); p=SpPolicy(H=16).to(dev); p.load_state_dict(C['sd']); opt=torch.optim.Adam(p.parameters(),LR)
V=nn.Sequential(nn.Linear(2*2*64+16+1,256),nn.GELU(),nn.Linear(256,256),nn.GELU(),nn.Linear(256,1)).to(dev); vopt=torch.optim.Adam(V.parameters(),1e-3)
RUN='RUN=\'/SSD/dl_imp_vla/rt_run_exp.sh "$@" > "$(echo "$@" | sed "s/.*--out //;s/json$/log/")" 2>&1\''
def flow(img,st,txt,a0,nfe=4):
    a=a0; dt=1/nfe
    for j in range(nfe): a=a+dt*p.vel(img,st,txt,a,torch.full((a.shape[0],),j*dt,device=dev))
    return a
def vfeat(img,st,tt): return torch.cat([img.mean(-2).flatten(1),st.flatten(1),tt[:,None]],1)
PROBE_JOBS=[(t,s,i0) for t,s,i0 in zip(range(NPROBE),range(700000,700000+NPROBE),range(20,20+NPROBE))]   # fixed held-out-ish probe: placements 20-27, fixed belt seeds, 10 cm/s
for it in range(IT):
    if os.path.exists(f'{S}/es/STOP_PPO'): break
    W=f'{OUT}/it{it:03d}'; os.makedirs(W,exist_ok=True); ck=f'ppo_{tag}_it{it:03d}.pt'; C2=dict(C); C2['sd']={k:v.detach().cpu() for k,v in p.state_dict().items()}; torch.save(C2,f'{S}/ckpt/{ck}')
    J=[]
    for k in range(NW):
        task=int(rng.integers(10)); seed=int(rng.integers(100000,600000)); i0=int(rng.integers(28,46)); v=[5,10,10][k%3]
        J.append(f'--policy sp --ckpt {ck} --rlrec {W}/w{k}.npz --explore {SIG} --trace 1 --belt rand --v {v} --E {E_} --d {D_} --mode async --nfe 4 --rel 0.03 --task {task} --eps {EP} --seed {seed} --init0 {i0} --dev cuda:{k%4} --out {W}/w{k}.json')
    if it%PROBE==0:
        for j,(t,s,i0) in enumerate(PROBE_JOBS): J.append(f'--policy sp --ckpt {ck} --belt rand --v 10 --E {E_} --d {D_} --mode async --nfe 4 --rel 0.03 --task {t} --eps 5 --seed {s} --init0 {i0} --dev cuda:{j%4} --out {W}/probe{j}.json')
    open(f'{W}/jobs','w').write('\n'.join(J)+'\n'); t0=time.time()
    subprocess.run(['bash','-c',f'{RUN}; xargs -P {len(J)} -L 1 sh -c "$RUN" _ < {W}/jobs'])
    # build transitions with shaped rewards and GAE
    B=dict(img=[],st=[],a0=[],act=[],txt=[],ret=[],adv=[],vin=[]); succ=[]
    for f in glob.glob(f'{W}/w*.npz'):
        z=np.load(f); R=json.load(open(f.replace('.npz','.json')))['rows']; ti=NAMES.index(str(z['desc']))
        for r in R:
            e=r['ep']
            if r['t_lift'] is not None and r['t_lift']<30: continue
            m=np.where(z['ep']==e)[0]
            if len(m)<2: continue
            T=np.array(r['tr'],float); o=T[:,1:4]; h=T[:,4:7]; z0=o[0,2]
            phi=lambda t:-W_D*np.linalg.norm((h-o)[min(t,len(T)-1),:2])+W_L*min(max(o[min(t,len(T)-1),2]-z0,0),0.05)
            ts=z['t'][m]; ph=np.array([phi(int(t)) for t in ts]+[0.0]); rew=GAMMA*ph[1:]-ph[:-1]; rew[-1]+=float(r['ok']); succ.append(float(r['ok']))
            img=torch.tensor(z['img'][m]).float(); st=torch.tensor(z['st'][m]).float(); tt=torch.tensor(ts/300.0).float()
            with torch.no_grad(): v=V(vfeat(img,st,tt).to(dev))[:,0].cpu().numpy()
            v=np.append(v,0.0); adv=np.zeros(len(m)); g=0.0
            for k in reversed(range(len(m))): d=rew[k]+GAMMA*v[k+1]-v[k]; g=d+GAMMA*LAM*g; adv[k]=g
            B['img'].append(img); B['st'].append(st); B['a0'].append(torch.tensor(z['a0'][m]).float()); B['act'].append(torch.tensor(z['act'][m]).float())
            B['txt'].append(TXT[ti][None].repeat(len(m),1)); B['adv'].append(torch.tensor(adv).float()); B['ret'].append(torch.tensor(adv+v[:-1]).float()); B['vin'].append(vfeat(img,st,tt))
    probe=[np.mean([x['ok'] for x in json.load(open(f))['rows']]) for f in glob.glob(f'{W}/probe*.json')]
    if B['img']:
        for k in B: B[k]=torch.cat(B[k])
        A=(B['adv']-B['adv'].mean())/(B['adv'].std()+1e-8); N=len(A)
        with torch.no_grad(): old=torch.cat([(-(((B['act'][i:i+256].to(dev)-flow(B['img'][i:i+256].to(dev),B['st'][i:i+256].to(dev),B['txt'][i:i+256].to(dev),B['a0'][i:i+256].to(dev)))[:,D_:D_+E_])**2).sum((1,2))/(2*SIG**2)).cpu() for i in range(0,N,256)])
        for ep_ in range(EPOCHS):
            perm=torch.randperm(N)
            for i in range(0,N,256):
                b=perm[i:i+256]; mu=flow(B['img'][b].to(dev),B['st'][b].to(dev),B['txt'][b].to(dev),B['a0'][b].to(dev))
                lp=-(((B['act'][b].to(dev)-mu)[:,D_:D_+E_])**2).sum((1,2))/(2*SIG**2); ratio=torch.exp(lp-old[b].to(dev)); a=A[b].to(dev)
                loss=-torch.min(ratio*a,ratio.clamp(1-CLIP,1+CLIP)*a).mean()
                opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(p.parameters(),0.5); opt.step()
                vl=((V(B['vin'][b].to(dev))[:,0]-B['ret'][b].to(dev))**2).mean(); vopt.zero_grad(); vl.backward(); vopt.step()
    rec=dict(it=it,episodes=len(succ),batch_success=round(float(np.mean(succ)),3) if succ else None,probe_success=round(float(np.mean(probe)),3) if probe else None,secs=round(time.time()-t0))
    open(f'{OUT}/log.jsonl','a').write(json.dumps(rec)+'\n'); print(rec,flush=True)
C2=dict(C); C2['sd']={k:v.detach().cpu() for k,v in p.state_dict().items()}; torch.save(C2,f'{S}/ckpt/ppo_{tag}_final.pt'); open(f'{OUT}/done','w').write(time.strftime('%Y-%m-%d %H:%M UTC',time.gmtime()))
