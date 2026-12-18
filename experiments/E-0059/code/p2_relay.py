# E-0059 p2 part 1: the g359 relay (baselines/serve_turbovla_pi.py) with the Pi replaced by onnxruntime on gs09 CPU (same FP32 graph, same 4 threads) and the Pi compute time replaced by a seeded draw
# from the board-measured times of this graph (E-0043 results/tv_pi_ms.json, 667 decisions). Everything else (DINOv3 processor, state stats, text, output step) is the same code.
# usage: p2_relay.py PORT [seed]    env: TV_CK (default: released checkpoint; the BC .pth is gone, its text encoder/stats are those of the release - checked in smoke)
import sys,socket,struct,pickle,time,json,os,numpy as np,torch,onnxruntime as ort
sys.path.insert(0,'/SSD/dl_imp_vla/baselines/turbovla')
from turbovla.evaluation.suite_policy import TurboVLAPolicy
from turbovla.evaluation import policy as PM
PORT=int(sys.argv[1]); SEED=int(sys.argv[2]) if len(sys.argv)>2 else 0; torch.backends.mha.set_fastpath_enabled(False)
pol=TurboVLAPolicy(ckpt_path=os.environ.get('TV_CK','/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth'),dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch',bert_path='/SSD/huggingface/google-bert/bert-base-uncased',device='cpu',precision='fp32',verbose=False,stats_path='/SSD/dl_imp_vla/baselines/turbovla/experiments/libero/configs/libero_all4_stats.json')
so=ort.SessionOptions(); so.intra_op_num_threads=4; sess=ort.InferenceSession('/SSD/dl_imp_vla/q_pi9_bc/turbovla_decision_text.onnx',so,providers=['CPUExecutionProvider'])
MS=json.load(open('/SSD/dl_imp_vla/e59p2/tv_pi_ms.json'))['ms']; rng=np.random.RandomState(SEED); TXT={}
def rd(c,n):
    b=bytearray()
    while len(b)<n:
        d=c.recv(n-len(b))
        if not d: return None
        b+=d
    return bytes(b)
srv=socket.socket(); srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); srv.bind(('127.0.0.1',PORT)); srv.listen(8); print('ready',PORT,flush=True)
LOG=open(os.environ.get('P2_LOG','/dev/null'),'a',buffering=1)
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
                TXT[task]=(tt.float().numpy().astype(np.float32),kpm.numpy().astype(np.uint8).astype(bool),sam.numpy().astype(np.uint8).astype(bool))
            st=np.asarray(m['state'],np.float32)
            samp,sts=pol._build_batch([m['images']['observation.images.image']],[m['images']['observation.images.image2']],[st])
            tt,kpm,sam=TXT[task]
            pix=samp['dinov3'].float().numpy().astype(np.float32).reshape(1,2,3,256,256); s_=sts.float().numpy().astype(np.float32).reshape(1,8)
            y=sess.run(None,{'pix':pix,'state':s_,'tt':tt.reshape(1,21,256),'kpm':kpm.reshape(1,21),'sam':sam.reshape(1,21,21)})[0].astype(np.float32).reshape(12,7)
            ms=float(MS[rng.randint(len(MS))])
            pred=PM.sanitize_pred_chunk(y.copy()); ch=np.stack([pol._normalized_row_to_env_action(row) for row in pred],0).astype(np.float32)
            out=dict(chunk=ch,ms=ms); LOG.write(json.dumps(dict(task=task[:60],ms=ms))+'\n')
        b_=pickle.dumps(out); c.sendall(struct.pack('!I',len(b_))+b_)
