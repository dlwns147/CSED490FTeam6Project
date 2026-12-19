# E-0059 p7 part 5: build rt_eval_p7.py (tag p7-v1) from rt_eval_p5.py (p5-v1). Changes (each asserted once):
#  1. the unread-picture switch (P4_NODRAW) is removed: every picture is drawn;
#  2. --reset_only 1: build the env and do the runner's seeding and reset exactly as the loop does, write the settled start snapshot, exit (no policy is built);
#  3. --policy stub: a policy that returns a zero chunk with the gripper open (fixture tests; delay from STUB_MS);
#  4. the single env's step is wrapped: after every physics step (before the vector env's auto-reset) it records the state hash, the success flag and the hash of the pictures; the terminal one is the snapshot before the auto-reset;
#  5. per tick: executed action, acts, holds; per decision: tick, the ticks of the two pictures it reads and their hashes; the delay list; episode wall time. All in rows[-1]['p7'];
#  6. --p7_noise 1: flow noise by the per-episode rule (noise_rule.py) in the host head and in the Pi client; the client sends (seed, position) and logs the server's reply fields.
s=open('rt_eval_p5.py').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a)); s=s.replace(a,b)
rep("a.add_argument('--rtraj',type=int,default=0); A=a.parse_args()","a.add_argument('--rtraj',type=int,default=0); a.add_argument('--reset_only',type=int,default=0); a.add_argument('--p7_noise',type=int,default=0); A=a.parse_args()")
rep("P4_NODRAW=bool(int(os.environ.get('P4_NODRAW','0')));","P4_NODRAW=False;  ")
rep("""        if P4_NODRAW:  # a picture is read only by a decision at tick T (observation T and T-1, hgap 1); decisions are at ticks >= the arrival of the pending plan (sync: nxt=t+E, async: nxt>=t)
            _arr=(pend[0]+(pend[6] if A.dauto else A.d)) if pend is not None else nxt
            P4_SKIP['on']=not (t+1>=_arr-A.hgap); P4_SKIP['all']+=1; P4_SKIP['n']+=int(P4_SKIP['on'])
""","")
# stub policy and reset-only
rep("P={'remote':RemoteP,'replay':ReplayP,'global':GlobalP,'sp':SpP,'smolvla':SmolP,'pi':PiP}[A.policy]()\n","""class StubP:  # p7 fixture policy: zero chunk, gripper open; the delay of every decision is ceil(STUB_MS / 50) ticks
    H=16
    def __init__(s): s.last_ms=float(os.environ.get('STUB_MS','60')); s.ms=[]
    def plan(s,o1,o0,f=None,pre_a=None,ref=None):
        a=np.zeros((16,7),np.float32); a[:,6]=-1.0; s.ms.append(s.last_ms); return a
P=(StubP if (A.reset_only or A.policy=='stub') else {'remote':RemoteP,'replay':ReplayP,'global':GlobalP,'sp':SpP,'smolvla':SmolP,'pi':PiP}[A.policy])()
""")
# state snapshot helpers + env.step wrapper, placed right before the P4_POSE line
rep("import hashlib\nP4_POSE=","""import hashlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import noise_rule as NR
def p7_state():
    q=R.sim.data.qpos; v=R.sim.data.qvel; ai=np.asarray(R.robots[0]._ref_joint_pos_indexes); gi=np.asarray(R.robots[0]._ref_gripper_joint_pos_indexes)
    obj={k_:[float(x) for x in R.sim.data.body_xpos[b_]]+[float(x) for x in R.sim.data.body_xquat[b_]] for k_,b_ in sorted(R.obj_body_id.items())}
    return dict(qpos_sha=hashlib.sha256(q.tobytes()).hexdigest(),qvel_sha=hashlib.sha256(v.tobytes()).hexdigest(),arm=[float(x) for x in q[ai]],gripper=[float(x) for x in q[gi]],objects=obj,max_abs_qvel=float(np.abs(v).max()),nq=int(len(q)),nv=int(len(v)))
def p7_pix(o):
    px=o['pixels'] if isinstance(o,dict) and 'pixels' in o else {}
    h=hashlib.sha256()
    for k_ in sorted(px): h.update(np.ascontiguousarray(np.asarray(px[k_])).tobytes())
    return h.hexdigest()
P7=dict(last=None,steps=0); P7T=[]; P7D=[]; PH={}
_wstep0=w.step
def _wstep(*a_,**k_):
    r_=_wstep0(*a_,**k_); P7['steps']+=1   # after the physics step of the single env, before the vector env's auto-reset
    try: succ=bool(R._check_success())
    except Exception as e_: succ=None
    st=p7_state(); P7['last']=dict(step=P7['steps'],success_flag=succ,pix_sha=p7_pix(r_[0]) if isinstance(r_,tuple) else None,terminated=bool(r_[2]) if isinstance(r_,tuple) else None,truncated=bool(r_[3]) if isinstance(r_,tuple) else None,**st); return r_
w.step=_wstep
P4_POSE=""")
# hash of the picture the loop holds at each tick
rep("        OB[t]=obs; OB.pop(t-A.hgap-A.d-3,None)\n","        OB[t]=obs; OB.pop(t-A.hgap-A.d-3,None); PH[t]=p7_pix(obs)\n")
# decisions: record ticks and hashes of the two pictures
rep("                if A.dauto:  # --dauto: compute now and let the plan arrive after the time it really took (Pi compute, 50 ms per step)\n","                if A.dauto:  # --dauto: compute now and let the plan arrive after the time it really took (Pi compute, 50 ms per step)\n                    P7D.append(dict(t=t,tick_now=t,tick_prev=max(t-A.hgap,0),pic_now=PH.get(t),pic_prev=PH.get(max(t-A.hgap,0)),wall=time.time()))\n")
rep("        P4_H.update(np.asarray(act,dtype=np.float64).tobytes())\n","        P4_H.update(np.asarray(act,dtype=np.float64).tobytes()); P7T.append([t,[float(x) for x in np.asarray(act,dtype=np.float64)],acts,holds])\n")
# reset-only exit, right after the reset-related lines
rep("    P4_FORCE['on']=False; P4_H=hashlib.sha256();","""    if A.reset_only:
        _st=p7_state(); _px=obs['pixels'] if 'pixels' in obs else {}
        _d=dict(task=A.task,init=A.init0+ep,seed=(A.seed if A.reset_seed is None else A.reset_seed)+ep,desc=desc,init_state_id=int(w.init_state_id),mujoco=__import__('mujoco').__version__,state=_st,pix_sha=p7_pix(obs),max_steps=int(maxs),args={k_:v_ for k_,v_ in vars(A).items() if k_ in ('policy','E','d','mode','nfe','dauto','eps','seed','init0','reset_only')},reset_s=P5_R1-P5_R0,proc_s=time.time()-P5_PY_UP)
        json.dump(_d,open(A.out,'w')); print('RESET_ONLY',A.task,A.init0,_st['qpos_sha'][:12],flush=True); os._exit(0)
    P4_FORCE['on']=False; P4_H=hashlib.sha256();""")
# per-episode noise in the host head
rep("                nz=torch.randn(1,s.H,7,device=dev); a=nz.clone(); dt=1/A.nfe\n","                nz=(torch.from_numpy(NR.block(NR.cell_seed(A.task,A.init0+ep,A.seed),s.npos).reshape(1,s.H,7)).to(dev) if A.p7_noise else torch.randn(1,s.H,7,device=dev)); s.npos+=1; a=nz.clone(); dt=1/A.nfe\n")
rep("        s.rtc=C.get('rtc',0)\n","        s.rtc=C.get('rtc',0); s.npos=0\n")
# Pi client: header (tid, steps, seed, pos) and a longer reply
rep("        msg=struct.pack('ii',s.tid,A.nfe)+","        msg=(struct.pack('<iiqi',s.tid,A.nfe,NR.cell_seed(A.task,A.init0+ep,A.seed),len(s.ms)) if A.p7_noise else struct.pack('ii',s.tid,A.nfe))+")
rep("t0=time.time(); s.c.sendall(msg); n=16*7*4+3*4; b=bytearray()","t0=time.time(); s.c.sendall(msg); n=16*7*4+3*4+(8+4+8+4 if A.p7_noise else 0); b=bytearray()")
rep("tm=np.frombuffer(bytes(b[16*7*4:]),dtype=np.float32)\n","tm=np.frombuffer(bytes(b[16*7*4:16*7*4+12]),dtype=np.float32); s.x7=(struct.unpack('<dIqi',bytes(b[16*7*4+12:])) if A.p7_noise else None); s.srv.append(dict(t_send=t0,t_recv=time.time(),x7=s.x7))\n")
rep("        s.tid=names.index(desc); s.ms=[]\n","        s.tid=names.index(desc); s.ms=[]; s.srv=[]\n")
# record in the row
rep("    rows[-1]['p4']=dict(hash=P4_H.hexdigest()","""    rows[-1]['p7']=dict(tag='p7-v1',pre_reset=P7['last'],ticks=P7T,decisions=P7D,pic_hash=PH,dd=DD[:],episode_wall_s=time.time()-P5_PY_UP,env_steps=P7['steps'],srv=getattr(P,'srv',None),maxs=int(maxs),noise_rule=int(A.p7_noise))
    rows[-1]['p4']=dict(hash=P4_H.hexdigest()""")
open('rt_eval_p7.py','w').write(s); print('written',len(s.splitlines()))
