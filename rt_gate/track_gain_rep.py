# track_gain_rep.py (2026-11-23): track_gain.py with plans averaged over PROBE_REP noise draws (default 4 for --policy remote, whose
# server noise cannot be seeded; 1 for in-process policies, which are seeded, so the sp result is identical to track_gain.py).
REP=int(os.environ.get('PROBE_REP',4 if A.policy=='remote' else 1))
def avgplan(o1,o0):
    torch.manual_seed(0); return np.mean([np.asarray(P.plan(o1,o0))[:16] for _ in range(REP)],0)
# Tracking-gain probe (run inside rt_eval.py with --probe 1). Run the policy normally (no delay) up to step T, freeze the scene,
# shift the target object along the belt axis by -3..+3 cm and measure how far the planned 16-step trajectory shifts
# (same flow noise for every shift). Gain = trajectory shift / object shift in metres; 1 = follows the object fully.
#   rt_run.sh --policy sp --ckpt X.pt --probe 1 --task T --eps 5 --out probe_X_tT.json
noop=np.zeros((1,7)); noop[0,6]=-1.0; deltas=[-.03,-.02,-.01,0.0,.01,.02,.03]; res=[]
for ep in range(A.eps):
    for T in (5,30,50):
        w.init_state_id=A.init0+ep; obs,_=env.reset(seed=[A.seed+ep]); prev=obs; t=0
        for _ in range(5): obs,*_=env.step(noop); prev=obs
        while t<T-5:
            torch.manual_seed(A.seed+t); pl=P.plan(pre(preprocess_observation(obs)),pre(preprocess_observation(prev)))
            for k in range(min(8,T-5-t)): prev=obs; obs,*_=env.step(pl[k][None]); t+=1
        s0=R.sim.get_state().flatten().copy(); base=float(R.sim.data.qpos[qa+A.axis]); gr=float(pre(preprocess_observation(obs))['observation.state'][0,-1])
        tr=[]
        for dl in deltas:
            R.sim.set_state_from_flattened(s0); R.sim.data.qpos[qa+A.axis]=base+dl; R.sim.forward(); o2,*_=env.step(noop)
            o=pre(preprocess_observation(o2)); pl=avgplan(o,o); tr.append(np.cumsum(pl[:16,:3],0)[:,A.axis])
        # velocity probe: previous frame at the base position, current frame shifted by u (= object moving u per step).
        # lead = how much further the plan goes than with a still object at the same place (both frames shifted).
        us=[-.005,-.0025,0.0,.0025,.005]; ob={}
        for u in us:
            R.sim.set_state_from_flattened(s0); R.sim.data.qpos[qa+A.axis]=base+u; R.sim.forward(); o2,*_=env.step(noop); ob[u]=pre(preprocess_observation(o2))
        lead=[]
        for u in us:
            pv=np.cumsum(avgplan(ob[u],ob[0.0])[:16,:3],0)[:,A.axis]; ps=np.cumsum(avgplan(ob[u],ob[u])[:16,:3],0)[:,A.axis]; lead.append(pv-ps)
        lead=np.array(lead)
        R.sim.set_state_from_flattened(s0); R.sim.forward(); o2,*_=env.step(noop); y0=pre(preprocess_observation(o2))['observation.state'][0,A.axis].item(); a=noop.copy(); a[0,A.axis]=0.5
        for _ in range(6): o2,*_=env.step(a)
        cal=(pre(preprocess_observation(o2))['observation.state'][0,A.axis].item()-y0)/3.0
        tr=np.array(tr); g=np.polyfit(deltas,tr[:,-1],1)[0]*cal; g8=np.polyfit(deltas,tr[:,7],1)[0]*cal
        lg=np.polyfit(us,lead[:,-1],1)[0]*cal
        res.append(dict(rep=REP,ep=ep,T=T,gain16=float(g),gain8=float(g8),lead16=float(lg),cal=cal,traj=tr.tolist(),lead=lead.tolist())); print(ep,T,round(g,3),round(g8,3),round(lg,3),flush=True)
json.dump(dict(args=vars(A),desc=desc,rows=res),open(A.out,'w')); print('PROBE done',len(res)); sys.exit(0)
