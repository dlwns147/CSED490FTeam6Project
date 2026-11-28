# Q23 (draft): RL fine-tuning of the whole flow head with the true task reward at the board's delay.
# Rollouts: rt_eval_exp.py --rlrec (keeps each decision's flow start noise a0 and the executed chunk = flow(a0) + Gaussian exploration).
# Update: REINFORCE with a per-task baseline on the Gaussian log-likelihood of the executed steps around the deterministic flow output
# (gradient through the 4 flow steps), plus a trust-region penalty to the previous policy's flow output on the same states.
#   python rl_flow.py OUTDIR [iters] [workers] [eps]      (starts from si3v_x4dn3.pt; writes ckpt rl_<OUT>_itNNN.pt)
import os,sys,json,glob,subprocess,time,numpy as np,torch
os.environ['MODE']='flow'; sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); from train_sp import SpPolicy
S='/SSD/dl_imp_vla'; OUT=sys.argv[1]; IT=int(sys.argv[2]) if len(sys.argv)>2 else 20; NW=int(sys.argv[3]) if len(sys.argv)>3 else 48; EP=int(sys.argv[4]) if len(sys.argv)>4 else 5
SIG=0.1; LR=float(os.environ.get('RL_LR','3e-6')); KL=10.0; D_,E_=2,8; dev='cuda:0'; tag=os.path.basename(OUT.rstrip('/')); os.makedirs(OUT,exist_ok=True); rng=np.random.default_rng(0)
Z=torch.load(f'{S}/handover/part1/x4dn3_pi_full.pt',map_location='cpu',weights_only=False); TXT=Z['T'].float(); NAMES=list(Z['names'])
C=torch.load(f'{S}/ckpt/si3v_x4dn3.pt',map_location='cpu',weights_only=False); p=SpPolicy(H=16).to(dev); p.load_state_dict(C['sd']); opt=torch.optim.Adam(p.parameters(),LR)
RUN='RUN=\'/SSD/dl_imp_vla/rt_run_exp.sh "$@" > "$(echo "$@" | sed "s/.*--out //;s/json$/log/")" 2>&1\''
def flow(img,st,txt,a0,nfe=4):
    a=a0; dt=1/nfe
    for j in range(nfe): a=a+dt*p.vel(img,st,txt,a,torch.full((a.shape[0],),j*dt,device=dev))
    return a
for it in range(IT):
    W=f'{OUT}/it{it:03d}'; os.makedirs(W,exist_ok=True); ck=f'rl_{tag}_it{it:03d}.pt'; C2=dict(C); C2['sd']={k:v.detach().cpu() for k,v in p.state_dict().items()}; torch.save(C2,f'{S}/ckpt/{ck}')
    J=[]
    for k in range(NW):
        task=int(rng.integers(10)); seed=int(rng.integers(100000,900000)); i0=int(rng.integers(20,46)); v=[5,10,10][k%3]
        J.append(f'--policy sp --ckpt {ck} --rlrec {W}/w{k}.npz --explore {SIG} --belt rand --v {v} --E {E_} --d {D_} --mode async --nfe 4 --rel 0.03 --task {task} --eps {EP} --seed {seed} --init0 {i0} --dev cuda:{k%4} --out {W}/w{k}.json')
    open(f'{W}/jobs','w').write('\n'.join(J)+'\n'); t0=time.time()
    subprocess.run(['bash','-c',f'{RUN}; xargs -P {NW} -L 1 sh -c "$RUN" _ < {W}/jobs'])
    # gather decisions with episode rewards; advantage = reward - mean reward of the same task in this batch
    X=[]; R={}
    for f in glob.glob(f'{W}/w*.npz'):
        z=np.load(f); t=NAMES.index(str(z['desc']))
        for e in range(len(z['ok'])):
            if z['excl'][e]: continue
            R.setdefault(t,[]).append(float(z['ok'][e])); X.append((f,e,t,float(z['ok'][e])))
    base={t:np.mean(r) for t,r in R.items()}; succ=np.mean([x[3] for x in X]) if X else float('nan')
    img,st,a0,act,txt,adv=[],[],[],[],[],[]
    for f,e,t,r in X:
        z=np.load(f); m=z['ep']==e; a=r-base[t]
        if a==0: continue
        img.append(z['img'][m]); st.append(z['st'][m]); a0.append(z['a0'][m]); act.append(z['act'][m]); txt.append(np.repeat(TXT[t][None].numpy(),m.sum(),0)); adv.append(np.full(m.sum(),a,np.float32))
    if img:
        img,st,a0,act,txt,adv=[torch.tensor(np.concatenate(x)).float() for x in (img,st,a0,act,txt,adv)]
        with torch.no_grad(): ref=torch.cat([flow(img[i:i+256].to(dev),st[i:i+256].to(dev),txt[i:i+256].to(dev),a0[i:i+256].to(dev)) for i in range(0,len(img),256)]).cpu()
        perm=torch.randperm(len(img)); L=[]
        for i in range(0,len(img),256):
            b=perm[i:i+256]; mu=flow(img[b].to(dev),st[b].to(dev),txt[b].to(dev),a0[b].to(dev))
            lp=-(((act[b].to(dev)-mu)[:,D_:D_+E_])**2).sum((1,2))/(2*SIG**2)   # log-likelihood of the executed steps
            loss=-(adv[b].to(dev)*lp).mean()/(E_*7)+KL*((mu-ref[b].to(dev))**2).mean()
            opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(p.parameters(),1.0); opt.step(); L.append(loss.item())
    rec=dict(it=it,episodes=len(X),success=round(float(succ),3),updates=len(adv) if len(X) else 0,secs=round(time.time()-t0)); open(f'{OUT}/log.jsonl','a').write(json.dumps(rec)+'\n'); print(rec,flush=True)
C2=dict(C); C2['sd']={k:v.detach().cpu() for k,v in p.state_dict().items()}; torch.save(C2,f'{S}/ckpt/rl_{tag}_final.pt'); open(f'{OUT}/done','w').write(time.strftime('%Y-%m-%d %H:%M UTC',time.gmtime()))
