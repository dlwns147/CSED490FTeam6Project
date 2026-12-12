# Generates pi_policy_server31.py from rt_gate/pi_policy_server.py: seeded flow noise when the client sends the extended message (steps bit 16), server timings in the reply,
# E31_PORT / E31_CKPT_DIR overrides, E31_FAKE_NPU=1 (sim mode: deterministic stand-in for the Hailo encoder, for the A1 sim check).
import hashlib
src=open('rt_gate/pi_policy_server.py').read(); o=src
def rep(a,b):
    global src
    assert src.count(a)==1,(a[:60],src.count(a)); src=src.replace(a,b)
rep("sys.path.insert(0,os.path.expanduser('~/llm_cost/vla_rt'));","sys.path.insert(0,os.environ.get('E31_LIB',os.path.expanduser('~/llm_cost/vla_rt')));")
rep("os.path.expanduser(f'~/llm_cost/vla_rt/{sys.argv[1]}')","os.path.join(os.environ.get('E31_CKPT_DIR',os.path.expanduser('~/llm_cost/vla_rt')),sys.argv[1])")
rep("npu=NPU(n=49*64*4);","""class FakeNPU:  # sim mode only: 32-px block means of the frame -> fixed random (3,64) map; deterministic, NOT the Hailo encoder
    def __init__(s): s.W=np.random.RandomState(1).standard_normal((3,64)).astype(np.float32)
    def embed(s,a): m=a.reshape(7,32,7,32,3).mean((1,3))/255.0-0.5; return np.tanh(m.reshape(49,3)@s.W*2).astype(np.float32).reshape(-1)
npu=FakeNPU() if os.environ.get('E31_FAKE_NPU')=='1' else NPU(n=49*64*4);""")
rep("srv.bind(('127.0.0.1',9912))","srv.bind(('127.0.0.1',int(os.environ.get('E31_PORT','9912'))))")
rep("        tid,steps=struct.unpack('ii',m[:8]);","""        tm0=time.perf_counter(); tid,steps=struct.unpack('ii',m[:8]); ext=bool(steps&0x10000); steps&=0xFFFF; rng_=rng
        if ext:
            x=rd(c,16)
            if x is None: c.close(); break
            sd,ix=struct.unpack('<qq',x); rng_=np.random.default_rng([sd,ix])  # noise keyed by (client seed, decision)
       """)
rep("act=head(img,stn,tid,steps,rng); t3=time.perf_counter()","tp=time.perf_counter(); act=head(img,stn,tid,steps,rng_); t3=time.perf_counter()")
rep("np.array([1e3*(t1-t0),1e3*(t2-t1),1e3*(t3-t2)],dtype=np.float32).tobytes())","np.array([1e3*(t1-t0),1e3*(t2-t1),1e3*(t3-t2)],dtype=np.float32).tobytes()+(np.array([1e3*(t0-tm0),1e3*(tp-t2),1e3*(time.perf_counter()-tm0)],dtype=np.float32).tobytes() if ext else b''))")

# --- threaded accept loop (flag-free, protocol unchanged): several simulator clients may connect; decisions are processed one at a time under LOCK, so every
# decision's measured NPU / head time is its solitary compute time; queue wait is reported separately (wait_ms, 4th extra float) and is not part of tm[0..2] ---
i=src.index("while time.time()<end:")
src=src[:i]+"""import threading
LOCK=threading.Lock()
def serve(c):
    c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
    while True:
        m=rd(c,MSG)
        if m is None: c.close(); break
        tw=time.perf_counter(); LOCK.acquire()
        try:
            tm0=time.perf_counter(); wait_ms=1e3*(tm0-tw); tid,steps=struct.unpack('ii',m[:8]); ext=bool(steps&0x10000); steps&=0xFFFF; rng_=rng
            if ext:
                x=rd(c,16)
                if x is None: c.close(); break
                sd,ix=struct.unpack('<qq',x); rng_=np.random.default_rng([sd,ix])  # noise keyed by (client seed, decision)
            fr4=[np.frombuffer(m[8+i*FR:8+(i+1)*FR],dtype=np.uint8).reshape(224,224,3) for i in range(4)]
            st=np.frombuffer(m[8+4*FR:],dtype=np.float32).reshape(2,8)
            t0=time.perf_counter(); now=[npu.embed(f).reshape(49,64) for f in fr4[:2]]; t1=time.perf_counter(); prev=[npu.embed(f).reshape(49,64) for f in fr4[2:]]; t2=time.perf_counter()
            img=torch.from_numpy(np.stack([np.stack(now),np.stack(prev)])[None].astype(np.float32)/Is); stn=torch.from_numpy(((st-smean)/sstd)[None].astype(np.float32))
            tp=time.perf_counter(); act=head(img,stn,tid,steps,rng_); t3=time.perf_counter()
            rep_=act.astype(np.float32).tobytes()+np.array([1e3*(t1-t0),1e3*(t2-t1),1e3*(t3-t2)],dtype=np.float32).tobytes()+(np.array([1e3*(t0-tm0),1e3*(tp-t2),1e3*(time.perf_counter()-tm0),wait_ms],dtype=np.float32).tobytes() if ext else b'')
        finally: LOCK.release()
        c.sendall(rep_)
while time.time()<end:
    try: c,_=srv.accept()
    except socket.timeout: continue
    threading.Thread(target=serve,args=(c,),daemon=True).start()
"""
open('pi_policy_server31.py','w').write(src); print('ok',hashlib.sha256(o.encode()).hexdigest()[:12])
