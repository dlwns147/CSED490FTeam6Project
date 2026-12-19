# Runs on the Pi: SmolVLA (released smolvla_libero, fp32, PyTorch CPU, 4 threads) behind a local socket (127.0.0.1:9914).
# Request: 4-byte length + npz with the pre-processed batch and the flow noise. Reply: length + npz (chunk, ms). Import stand-ins as in smolvla_pi.py.
import sys,os,io,time,socket,struct,numpy as np,torch
H=os.environ.get('SMOL_HOME',os.path.expanduser('~/llm_cost')); 
if os.path.isdir(H+'/vla_pkgs'): sys.path.insert(0,H+'/vla_pkgs')
import unittest.mock as um,importlib.util as iu,importlib.machinery as im
if os.path.isdir(H+'/vla_pkgs'):
    MISSING={m for m in ['datasets','jsonlines','deepdiff','gymnasium','imageio','torchcodec','av','cv2','rerun','pyarrow','pandas','wandb','diffusers','pynput','serial'] if iu.find_spec(m) is None}
    class Fake:
        def find_spec(s,name,path=None,target=None):
            return im.ModuleSpec(name,s,is_package=True) if (name.split('.')[0] in MISSING or any(name.startswith('lerobot.policies.'+q) for q in ['groot','wall_x','xvla','diffusion','pi0','pi05','sarm','tdmpc','vqbet','sac','rtc'])) else None
        def create_module(s,spec):
            m=um.MagicMock(); m.__path__=[]; m.__spec__=spec; m.__name__=spec.name; return m
        def exec_module(s,m): pass
    from transformers import AutoProcessor,AutoTokenizer,AutoConfig,AutoModel,AutoModelForImageTextToText,SmolVLMForConditionalGeneration
    sys.meta_path.insert(0,Fake())
from lerobot.policies.smolvla.modeling_smolvla import SmolVLAPolicy
from lerobot.configs.policies import PreTrainedConfig
torch.set_num_threads(4); W=os.environ.get('SMOL_CKPT',H+'/smolvla_libero'); c=PreTrainedConfig.from_pretrained(W); c.device='cpu'
p=SmolVLAPolicy.from_pretrained(W,config=c).to('cpu').eval()
def rd(c,n):
    b=bytearray()
    while len(b)<n:
        d=c.recv(min(n-len(b),1<<20))
        if not d: return None
        b+=d
    return bytes(b)
srv=socket.socket(); srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); srv.bind(('127.0.0.1',9914)); srv.listen(2); srv.settimeout(30); print('ready',flush=True)
end=time.time()+float(os.environ.get('PI_SERVER_HOURS','4'))*3600
while time.time()<end:
    try: s,_=srv.accept()
    except socket.timeout: continue
    s.settimeout(None)
    while True:
        h=rd(s,4)
        if h is None: s.close(); break
        z=np.load(io.BytesIO(rd(s,struct.unpack('!I',h)[0]))); b={k[2:]:torch.from_numpy(z[k]) for k in z.files if k.startswith('b/')}
        t=time.perf_counter()
        with torch.inference_mode(): p.reset(); a=p.predict_action_chunk(b,noise=torch.from_numpy(z['noise']))
        ms=1e3*(time.perf_counter()-t); o=io.BytesIO(); np.savez(o,chunk=a.float().numpy(),ms=np.float32(ms)); o=o.getvalue(); s.sendall(struct.pack('!I',len(o))+o); print(round(ms),flush=True)
