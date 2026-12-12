# Generates rt_eval_exp31.py from rt_gate/rt_eval_exp.py: timing probes (E31_PROF), seed to the Pi server (E31_SEED), deterministic flags (E31_DET), action dump (E31_ACTS).
# Every change is inert unless its env flag is set (default behaviour unchanged). Speed flags are added by patch_client_speed.py (step 3).
import sys,hashlib
src=open('rt_gate/rt_eval_exp.py').read(); o=src
def rep(a,b,n=1):
    global src
    assert src.count(a)==n,(a[:60],src.count(a)); src=src.replace(a,b)
rep("_dev_req=A.dev\n","_dev_req=A.dev\nE31=os.environ.get('E31_PROF')=='1'; PROF=dict(t_proc=float(os.environ.get('E31_T0',time.time())),t_args=time.time(),pre=0.0,plan=0.0,step=0.0,reset=0.0,nstep=0)\nif os.environ.get('E31_DET')=='1':\n    import random; random.seed(A.seed); torch.use_deterministic_algorithms(True,warn_only=True); torch.backends.cudnn.deterministic=True; torch.backends.cudnn.benchmark=False\n")
rep("desc=env.call('task_description')[0]\n","desc=env.call('task_description')[0]; PROF['t_env']=time.time()\n")
rep("dt=R.control_timestep; rows=[]; t0=time.time();","PROF['t_ready']=time.time(); dt=R.control_timestep; rows=[]; t0=time.time();")
rep("    obs,_=env.reset(seed=[(A.seed if A.reset_seed is None else A.reset_seed)+ep]);","    _tr=time.time(); obs,_=env.reset(seed=[(A.seed if A.reset_seed is None else A.reset_seed)+ep]); PROF['reset']+=time.time()-_tr;")
rep("    while acts<maxs and t<A.wallcap and not done:\n","    PROF['t_loop0']=time.time()\n    while acts<maxs and t<A.wallcap and not done:\n")
rep("    rows.append(dict(takeover=TK,","    PROF['t_loop1']=time.time()\n    rows.append(dict(takeover=TK,")
rep("        prev=obs; obs,r,term,trunc,info=env.step(act[None]); t+=1\n","        prev=obs; _ts=time.time(); obs,r,term,trunc,info=env.step(act[None]); t+=1; PROF['step']+=time.time()-_ts; PROF['nstep']+=1\n")
rep("pl_=P.plan(pre(preprocess_observation(obs)),pre(preprocess_observation(pend[2])));","_tp=time.time(); _a1=pre(preprocess_observation(obs)); _a2=pre(preprocess_observation(pend[2])); _tq=time.time(); pl_=P.plan(_a1,_a2); PROF['pre']+=_tq-_tp; PROF['plan']+=time.time()-_tq;")
rep("json.dump(dict(args=vars(A),","PROF['t_end']=time.time()\nif os.environ.get('E31_ACTS')=='1' and getattr(P,'acts',None): np.save(A.out.replace('.json','.act.npy'),np.stack(P.acts))\njson.dump(dict(prof=PROF,prof_dec=getattr(P,'prof',None),args=vars(A),")
rep("os.path.dirname(os.path.abspath(__file__))","'/NAS/SJ/POSTECH/dl_imp/project/rt_gate'",2)  # helpers (camframe, cf_query) live next to the original runner
rep("os.path.dirname(__file__)","'/NAS/SJ/POSTECH/dl_imp/project/rt_gate'")
HOOK='''LZ=os.environ.get('E31_LAZY','0'); NEED31=[True]; _lzc={}
def _lz_install():  # robosuite builds a new sim on every reset: the render hook is installed after each reset
    if LZ=='0': return
    _r0=R.sim.render  # E31_LAZY=1: camera images are rendered only for steps whose observation a decision can read (t+1 >= nxt-hgap-1, plus the first steps); other steps reuse the cache
    def _lz(**kw):  # E31_LAZY=poison: skipped renders return a constant grey image (a trace equal to the non-lazy one proves skipped frames are never read)
        k=repr(sorted(kw.items()))
        if NEED31[0] or k not in _lzc: out=_r0(**kw); _lzc[k]=out; PROF['rend']=PROF.get('rend',0)+1; return out
        PROF['rend_skip']=PROF.get('rend_skip',0)+1; return np.full_like(_lzc[k],127) if LZ=='poison' else _lzc[k]
    R.sim.render=_lz
'''
rep("maxs=env.call('_max_episode_steps')[0]; w=env.envs[0]; R=w._env.env; R.horizon=10**8\n","maxs=env.call('_max_episode_steps')[0]; w=env.envs[0]; R=w._env.env; R.horizon=10**8\n"+HOOK)
rep("PROF['reset']+=time.time()-_tr;","PROF['reset']+=time.time()-_tr; NEED31[0]=True; _lzc.clear(); _lz_install();")
rep("_ts=time.time(); obs,r,term,trunc,info=env.step(act[None]);","NEED31[0]=(t+1>=nxt-A.hgap-1) or t<4; _ts=time.time(); obs,r,term,trunc,info=env.step(act[None]);")
# class pi policy
rep("        s.tid=names.index(desc); s.ms=[]\n","        s.tid=names.index(desc); s.ms=[]; s.prof=[]; s.acts=[]; s.n=0; s.lastep=-1\n")
old=src[src.index("    def plan(s,o1,o0,f=None,pre_a=None,ref=None):\n        import struct; ks=['observation.images.image'"):src.index("if A.gspeed!=1.0:")]
new='''    def plan(s,o1,o0,f=None,pre_a=None,ref=None):
        import struct; ks=['observation.images.image','observation.images.image2']
        _t0=time.time()
        fr_=b''.join(s.fr(o,k) for o in (o1,o0) for k in ks); st_=np.concatenate([o1['observation.state'][0].numpy(),o0['observation.state'][0].numpy()]).astype(np.float32).tobytes(); _t1=time.time()
        if os.environ.get('E31_SEED')=='1':  # seed + decision index to the server: the flow-head noise is keyed by (seed, episode, decision)
            if ep!=s.lastep: s.lastep=ep; s.n=0
            msg=struct.pack('ii',s.tid,A.nfe|0x10000)+fr_+st_+struct.pack('<qq',A.seed*1000003+ep,s.n); s.n+=1; ext=True
        else: msg=struct.pack('ii',s.tid,A.nfe)+fr_+st_; ext=False
        t0=time.time(); s.c.sendall(msg); n=16*7*4+3*4+(4*4 if ext else 0); b=bytearray()
        # an empty recv means the Pi server closed the socket; raise instead of spinning forever (2026-11-23 Q-Pi1 incident)
        while len(b)<n:
            d_=s.c.recv(n-len(b))
            if not d_: raise ConnectionError('Pi policy server closed the connection')
            b+=d_
        _t2=time.time()
        a=np.frombuffer(bytes(b[:16*7*4]),dtype=np.float32).reshape(16,7).copy(); tm=np.frombuffer(bytes(b[16*7*4:16*7*4+12]),dtype=np.float32); xt=np.frombuffer(bytes(b[16*7*4+12:]),dtype=np.float32)
        s.last_ms=float(tm[0]+tm[2]); s.ms.append((float(tm[0]),float(tm[1]),float(tm[2]),1e3*(time.time()-t0)))
        if E31: s.prof.append(dict(t=_t0,enc_ms=1e3*(_t1-_t0),rtt_ms=1e3*(_t2-t0),npu_now=float(tm[0]),npu_prev=float(tm[1]),head=float(tm[2]),srv=[float(x) for x in xt]))
        if os.environ.get('E31_ACTS')=='1': s.acts.append(a.copy())
        return a
'''
src=src.replace(old,new)
open('rt_eval_exp31.py','w').write(src); print('base sha',hashlib.sha256(o.encode()).hexdigest()[:12],'new',hashlib.sha256(src.encode()).hexdigest()[:12])
