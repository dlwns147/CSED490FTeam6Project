# Plan-consistency probe (run inside rt_eval_exp.py with --probe 1, PROBE=this file). Mechanism test for latency (in)sensitivity:
# a stale plan is harmless if the plan the policy WOULD make now agrees with the old plan's remaining actions.
# Drive the policy (no delay, E8) to step T; plan A from obs(T); execute A's first k actions; plan B from obs(T+k);
# inconsistency_k = mean |A[k:k+8] - B[0:8]| over the 7 action dims (env units, gripper excluded), versus the noise floor
# noise = mean |A'[k:k+8] - A[k:k+8]| for a second sample A' from the same obs(T) (flow / server noise). Ratio = inconsistency / noise.
noop=np.zeros((1,7)); noop[0,6]=-1.0; res=[]; REP=int(os.environ.get('PROBE_REP',1))
def pl_(o1,o0): return np.mean([np.asarray(P.plan(o1,o0))[:16] for _ in range(REP)],0)
for ep in range(A.eps):
    for T in (10,30,50):
        w.init_state_id=A.init0+ep; obs,_=env.reset(seed=[A.seed+ep]); prev=obs; t=0
        for _ in range(5): obs,*_=env.step(noop); prev=obs
        while t<T-5:
            torch.manual_seed(A.seed+t); pl=P.plan(pre(preprocess_observation(obs)),pre(preprocess_observation(prev)))
            for k in range(min(8,T-5-t)): prev=obs; obs,*_=env.step(pl[k][None]); t+=1
        s0=R.sim.get_state().flatten().copy(); o_T=obs; p_T=prev
        torch.manual_seed(1); Aa=pl_(pre(preprocess_observation(o_T)),pre(preprocess_observation(p_T)))
        torch.manual_seed(2); Ab=pl_(pre(preprocess_observation(o_T)),pre(preprocess_observation(p_T)))
        out={}
        for k in (2,4):
            R.sim.set_state_from_flattened(s0); R.sim.forward(); o=o_T; pv=p_T
            for j in range(k): pv=o; o,*_=env.step(Aa[j][None])
            torch.manual_seed(3); B=pl_(pre(preprocess_observation(o)),pre(preprocess_observation(pv)))
            inc=float(np.abs(Aa[k:k+8,:6]-B[:8,:6]).mean()); nz=float(np.abs(Ab[k:k+8,:6]-Aa[k:k+8,:6]).mean())
            out[k]=(inc,nz)
        res.append(dict(ep=ep,T=T,rep=REP,inc2=out[2][0],nz2=out[2][1],inc4=out[4][0],nz4=out[4][1])); print(ep,T,{k:(round(a,4),round(b,4)) for k,(a,b) in out.items()},flush=True)
json.dump(dict(args=vars(A),desc=desc,rows=res),open(A.out,'w')); print('PROBE done',len(res)); sys.exit(0)
