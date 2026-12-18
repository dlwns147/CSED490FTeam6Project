# E-0059 p3 part 2: relay of the adapted TurboVLA on a GPU, with the RECOVERED checkpoint (TV_CK=turbo_bcall.pth, its own text encoder, EMA weights as loaded by TurboVLAPolicy).
# Same pre-processing and output step as baselines/serve_turbovla_pi.py (and p2_relay.py); the decision graph is the torch Decision module of export_turbovla_pi.py (the graph the ONNX file was exported from) in fp32 without TF32,
# on cuda instead of onnxruntime on the Pi. The reported time ms is irrelevant here (the harness copy rt_eval_replay.py puts the recorded delays in); it is returned as 0.
# usage: p3_relay.py PORT      env: TV_CK (default recovered checkpoint), CUDA_VISIBLE_DEVICES
import sys,socket,struct,pickle,time,json,os,numpy as np,torch
torch.backends.cuda.matmul.allow_tf32=False; torch.backends.cudnn.allow_tf32=False; torch.backends.mha.set_fastpath_enabled(False)
sys.path.insert(0,'/SSD/dl_imp_vla/baselines/turbovla')
from turbovla.evaluation.suite_policy import TurboVLAPolicy
from turbovla.evaluation import policy as PM
PORT=int(sys.argv[1]); dev=torch.device('cuda')
pol=TurboVLAPolicy(ckpt_path=os.environ.get('TV_CK','/SSD/dl_imp_vla/turbo_ft/turbo_bcall.pth'),dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch',bert_path='/SSD/huggingface/google-bert/bert-base-uncased',device='cuda',precision='fp32',verbose=False,stats_path='/SSD/dl_imp_vla/baselines/turbovla/experiments/libero/configs/libero_all4_stats.json')
M=pol.model.eval()
M.vision_encoder.set_compute_precision('fp32')  # TurboVLAPolicy runs the DINOv3 pass in bf16 autocast on cuda even for precision=fp32; the board's ONNX graph (exported on CPU) is fp32 throughout
assert M.config.interaction.compute_precision=='fp32'
def decide(pix,state,tt,kpm,sam):
    v=M.encode_vision(pix); v,t=M.vision_language_interaction(visual_tokens=v,text_tokens=tt,text_key_padding_mask=kpm,text_self_attention_masks=sam); return M.action_head(torch.cat([v,t],1),state)
# known answer: the 24 stored pairs of the stored graph (ref.npz)
r=np.load('/SSD/dl_imp_vla/q_pi9_bc/ref.npz')
with torch.no_grad():
    y=np.concatenate([decide(*[torch.as_tensor(a).to(dev) for a in (r['pix'][i:i+1],r['state'][i:i+1],r['tt'],r['kpm'],r['sam'])]).cpu().numpy() for i in range(24)])
print('known-answer: cuda graph vs ref.npz max abs',float(np.abs(y-r['ref']).max()),flush=True)
TXT={}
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
            with torch.no_grad():
                if task not in TXT:
                    tt,kpm,sam=M.text_encoder([task],device=dev); TXT[task]=(tt.float(),kpm.to(torch.uint8).bool(),sam.to(torch.uint8).bool())
                st=np.asarray(m['state'],np.float32)
                samp,sts=pol._build_batch([m['images']['observation.images.image']],[m['images']['observation.images.image2']],[st])
                tt,kpm,sam=TXT[task]
                pix=samp['dinov3'].float().reshape(1,2,3,256,256).to(dev); s_=sts.float().reshape(1,8).to(dev)
                y=decide(pix,s_,tt.reshape(1,21,256),kpm.reshape(1,21),sam.reshape(1,21,21)).float().cpu().numpy().reshape(12,7)
            pred=PM.sanitize_pred_chunk(y.copy()); ch=np.stack([pol._normalized_row_to_env_action(row) for row in pred],0).astype(np.float32)
            out=dict(chunk=ch,ms=0.0)
        b_=pickle.dumps(out); c.sendall(struct.pack('!I',len(b_))+b_)
