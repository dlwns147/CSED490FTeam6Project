# Q-Pi9: TurboVLA hardware-in-the-loop. Speaks the harness's remote-policy protocol (rt_eval_exp.py --policy remote) on PORT, does the
# official pre-processing on GS11 (DINOv3 processor, state normalisation, BERT text once per task), runs the decision graph ON THE PI
# (pi_turbovla_server.py through the SSH tunnel on 127.0.0.1:9913) and post-processes as the official evaluator.
# Returns the env-unit chunk and the Pi's compute time (ms) so --dauto uses the board's real latency.
#   python serve_turbovla_pi.py PORT
import sys,socket,struct,pickle,time,numpy as np,torch
sys.path.insert(0,'/SSD/dl_imp_vla/baselines/turbovla')
from turbovla.evaluation.suite_policy import TurboVLAPolicy
from turbovla.evaluation import policy as PM
PORT=int(sys.argv[1]); torch.backends.mha.set_fastpath_enabled(False)
import os; pol=TurboVLAPolicy(ckpt_path=os.environ.get('TV_CK','/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth'),dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch',bert_path='/SSD/huggingface/google-bert/bert-base-uncased',device='cpu',precision='fp32',verbose=False,stats_path='/SSD/dl_imp_vla/baselines/turbovla/experiments/libero/configs/libero_all4_stats.json')
pi=socket.create_connection(('127.0.0.1',9913)); pi.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1); TXT={}
def rd(c,n):
    b=bytearray()
    while len(b)<n:
        d=c.recv(n-len(b))
        if not d: return None
        b+=d
    return bytes(b)
srv=socket.socket(); srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); srv.bind(('127.0.0.1',PORT)); srv.listen(8); print('ready',PORT,flush=True)
while True:
    c,_=srv.accept(); c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
    while True:
        h=rd(c,4)
        if h is None: c.close(); break
        m=pickle.loads(rd(c,struct.unpack('!I',h)[0]))
        if m.get('reset'): out=dict(ok=True)
        else:
            task=m['task']
            if task not in TXT:
                with torch.no_grad(): tt,kpm,sam=pol.model.text_encoder([task],device=torch.device('cpu'))
                TXT[task]=(tt.float().numpy().astype(np.float32),kpm.numpy().astype(np.uint8),sam.numpy().astype(np.uint8))
            st=np.asarray(m['state'],np.float32)
            samp,sts=pol._build_batch([m['images']['observation.images.image']],[m['images']['observation.images.image2']],[st])
            tt,kpm,sam=TXT[task]; msg=samp['dinov3'].float().numpy().astype(np.float32).tobytes()+sts.float().numpy().astype(np.float32).tobytes()+tt.tobytes()+kpm.tobytes()+sam.tobytes()
            pi.sendall(msg); r=rd(pi,12*7*4+4); y=np.frombuffer(r[:12*7*4],np.float32).reshape(12,7); ms=float(np.frombuffer(r[12*7*4:],np.float32)[0])
            pred=PM.sanitize_pred_chunk(y.copy()); ch=np.stack([pol._normalized_row_to_env_action(row) for row in pred],0).astype(np.float32)  # suite stats, as predict_env_action_chunk
            out=dict(chunk=ch,ms=ms)
        b_=pickle.dumps(out); c.sendall(struct.pack('!I',len(b_))+b_)
