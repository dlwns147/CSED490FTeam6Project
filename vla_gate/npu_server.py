# Runs on the Pi: serves real Hailo-8L CLIP embeddings over localhost, one frame at a time.
import socket,threading,numpy as np,os,sys,time
from hailo_platform import VDevice,HEF,ConfigureParams,HailoStreamInterface,InputVStreamParams,OutputVStreamParams,InferVStreams,FormatType
name=sys.argv[1] if len(sys.argv)>1 else 'clip_resnet_50'
hef=HEF(os.path.expanduser(f'~/llm_cost/hefs/{name}.hef')); lock=threading.Lock(); N=224*224*3
def rd(c,n):
    b=bytearray()
    while len(b)<n:
        d=c.recv(n-len(b))
        if not d: return None
        b+=d
    return bytes(b)
with VDevice() as dev:
    ng=dev.configure(hef,ConfigureParams.create_from_hef(hef,interface=HailoStreamInterface.PCIe))[0]
    iv=InputVStreamParams.make(ng,format_type=FormatType.UINT8); ov=OutputVStreamParams.make(ng,format_type=FormatType.FLOAT32); inp=hef.get_input_vstream_infos()[0]
    with InferVStreams(ng,iv,ov) as pipe, ng.activate():
        def serve(c):
            c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
            while True:
                b=rd(c,N)
                if b is None: c.close(); return
                a=np.frombuffer(b,dtype=np.uint8).reshape(1,224,224,3).copy()
                with lock: r=pipe.infer({inp.name:a})
                c.sendall(np.concatenate([np.asarray(x).reshape(-1) for x in r.values()]).astype(np.float32).tobytes())
        s=socket.socket(); s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); s.bind(('127.0.0.1',9911)); s.listen(32); print('ready',flush=True)
        end=time.time()+float(os.environ.get('NPU_SERVER_HOURS','12'))*3600; s.settimeout(30)
        while time.time()<end:
            try: c,_=s.accept()
            except socket.timeout: continue
            threading.Thread(target=serve,args=(c,),daemon=True).start()
