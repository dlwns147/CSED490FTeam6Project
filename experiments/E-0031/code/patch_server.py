# Generates pi_policy_server31.py from rt_gate/pi_policy_server.py: seeded flow noise when the client sends the extended message (steps bit 16), server timings in the reply,
# E31_PORT / E31_CKPT_DIR overrides, E31_FAKE_NPU=1 (sim mode: deterministic stand-in for the Hailo encoder, for the A1 sim check).
import hashlib
src=open('rt_gate/pi_policy_server.py').read(); o=src
def rep(a,b):
    global src
    assert src.count(a)==1,(a[:60],src.count(a)); src=src.replace(a,b)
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
open('pi_policy_server31.py','w').write(src); print('ok',hashlib.sha256(o.encode()).hexdigest()[:12])
