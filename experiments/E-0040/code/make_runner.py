# Builds code/rt_eval_e40.py from E-0038's rt_eval_e38.py (string patches). Run from the project root: python experiments/E-0040/code/make_runner.py
# Environment, belt, success check and control loop are untouched. Changes (prereg revision after review_1):
#  board client (--policy pi):
#  - decision time = on-board time of this decision + --resize_ms. On-board time = server total - previous-frame encoding = NPU-now + head + server pre/post-processing;
#    no network, no queue wait, no previous frame. Steps = max(1, ceil(time / 50 ms)) (the E-0031 formula had NPU-now + head only). --dd_mix p still overrides it (BOARD-MIX).
#  - --pace 1: requests reach the board no faster than a 20 Hz robot sends them (>= 50 ms x env steps since the last request); the board's CPU clock follows the load, so spacing changes its speed;
#  - 60 s socket timeout: a dead tunnel fails the job (then re-run) instead of hanging;
#  - every time component per decision in prof_dec (with ep, step, request spacing); E40_DUMP=dir saves frames, states, noise key and chunk of every decision (feature test).
#  sim policy (--policy sp) with E40_NOISE=1: flow noise = default_rng([seed*1000003+ep, decision]), the board server's draw, instead of the torch stream.
src=open('experiments/E-0038/code/rt_eval_e38.py').read()
def rep(o,n):
    global src; assert src.count(o)==1,(o[:80],src.count(o)); src=src.replace(o,n)
rep("a.add_argument('--m_test',default='');","a.add_argument('--m_test',default=''); a.add_argument('--pace',type=int,default=0); a.add_argument('--resize_ms',type=float,default=0.0);")
rep("s.c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)\n        names=","s.c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1); s.c.settimeout(60); s.req=None; s.dump=[]; assert os.environ.get('E31_SEED')=='1' and A.resize_ms>0\n        names=")
rep("        t0=time.time(); s.c.sendall(msg);","""        if A.pace and s.req and s.req[0]==ep: time.sleep(max(0.0,0.05*(t-s.req[1])-(time.time()-s.req[2])))  # E-0040 real-time request spacing
        _gap=1e3*(time.time()-s.req[2]) if s.req and s.req[0]==ep else None; s.req=(ep,t,time.time())
        t0=time.time(); s.c.sendall(msg);""")
rep("s.last_ms=float(tm[0]+tm[2]);","s.last_ms=float(xt[2]-tm[1])+A.resize_ms;")
rep("if E31: s.prof.append(dict(t=_t0,","if E31: s.prof.append(dict(ep=ep,step=t,gap_ms=_gap,dec_ms=s.last_ms,t=_t0,")
rep("if os.environ.get('E31_ACTS')=='1': s.acts.append(a.copy())\n","""if os.environ.get('E31_ACTS')=='1': s.acts.append(a.copy())
        if os.environ.get('E40_DUMP'): s.dump.append(dict(raw=np.stack([(o[k][0]*255).round().byte().numpy() for o in (o1,o0) for k in ks]),st=np.stack([o1['observation.state'][0].numpy(),o0['observation.state'][0].numpy()]),key=np.array([A.seed*1000003+ep,s.n-1]),tid=s.tid,act=a.copy(),msg=np.frombuffer(msg,np.uint8)))
""")
rep("            else: pl=s.p.act(img,S_,s.txt,steps=A.nfe).cpu()\n","""            elif os.environ.get('E40_NOISE')=='1':  # E-0040 SIM: the board server's noise, the same Euler steps as act()
                if ep!=getattr(s,'lastep',-1): s.lastep=ep; s.nd=0
                a=torch.tensor(np.random.default_rng([A.seed*1000003+ep,s.nd]).standard_normal(s.H*7).astype(np.float32),device=dev).reshape(1,s.H,7); s.nd+=1; dt=1/A.nfe
                with torch.no_grad():
                    for j in range(A.nfe): a=a+dt*s.p.vel(img,S_,s.txt,a,torch.full((1,),j*dt,device=dev))
                pl=a.cpu()
            else: pl=s.p.act(img,S_,s.txt,steps=A.nfe).cpu()
""")
rep("if os.environ.get('E31_ACTS')=='1' and getattr(P,'acts',None):","if os.environ.get('E40_DUMP') and getattr(P,'dump',None): np.savez_compressed(os.path.join(os.environ['E40_DUMP'],os.path.basename(A.out)[:-5]+'.npz'),**{k:np.stack([d_[k] for d_ in P.dump]) for k in P.dump[0]})\nif os.environ.get('E31_ACTS')=='1' and getattr(P,'acts',None):")
rep("json.dump(dict(prof=PROF,","json.dump(dict(e40_noise=os.environ.get('E40_NOISE'),prof=PROF,")
open('experiments/E-0040/code/rt_eval_e40.py','w').write(src); print('ok')
