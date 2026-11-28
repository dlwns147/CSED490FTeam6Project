# Second-teacher baseline (2026-11-25): serves OpenVLA-OFT (moojink/openvla-7b-oft-finetuned-libero-spatial, 7.5B, L1-regression
# action head, 2 images + proprio) to our harness (rt_eval_exp.py --policy remote / --label_rport), same protocol as serve_pi05.py.
# Preprocessing follows the official evaluator (openvla-oft/experiments/robot/libero/run_libero_eval.py): both images resized to the
# policy size with resize_image_for_policy, center crop on, 8-D state, gripper output normalised + binarised then inverted.
# FLIP (0/1) rotates the incoming 256x256 images by 180 degrees: the official evaluator rotates raw robosuite frames; whether our
# harness frames already match is decided empirically on still bowls (reproduction gate G2), not assumed.
#   env_oft/bin/python serve_oft.py PORT DEVICE FLIP
import sys,socket,struct,pickle,time,numpy as np,torch
sys.path.insert(0,'/SSD/dl_imp_vla/baselines/openvla-oft')
from dataclasses import dataclass
from experiments.robot.openvla_utils import get_vla,get_processor,get_action_head,get_proprio_projector,get_vla_action,resize_image_for_policy
from experiments.robot.robot_utils import normalize_gripper_action,invert_gripper_action
PORT=int(sys.argv[1]); DEV=sys.argv[2]; FLIP=int(sys.argv[3]) if len(sys.argv)>3 else 0
# openvla_utils hard-codes DEVICE = cuda:0, so the GPU is chosen with CUDA_VISIBLE_DEVICES at launch (DEV is informational only)
@dataclass
class Cfg:
    model_family:str='openvla'; pretrained_checkpoint:str='/SSD/huggingface/moojink/openvla-7b-oft-finetuned-libero-spatial'
    use_l1_regression:bool=True; use_diffusion:bool=False; num_diffusion_steps_train:int=50; num_diffusion_steps_inference:int=50
    use_film:bool=False; num_images_in_input:int=2; use_proprio:bool=True; center_crop:bool=True; num_open_loop_steps:int=8
    lora_rank:int=32; unnorm_key:str='libero_spatial_no_noops'; load_in_8bit:bool=False; load_in_4bit:bool=False
    task_suite_name:str='libero_spatial'; seed:int=7
cfg=Cfg()
vla=get_vla(cfg); proc=get_processor(cfg); head=get_action_head(cfg,vla.llm_dim); proj=get_proprio_projector(cfg,vla.llm_dim,proprio_dim=8)
if cfg.unnorm_key not in vla.norm_stats and 'libero_spatial' in vla.norm_stats: cfg.unnorm_key='libero_spatial'
print('unnorm_key',cfg.unnorm_key,'keys',list(vla.norm_stats)[:5],flush=True)
def rd(c,n):
    b=bytearray()
    while len(b)<n:
        d=c.recv(n-len(b))
        if not d: return None
        b+=d
    return bytes(b)
srv=socket.socket(); srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); srv.bind(('127.0.0.1',PORT)); srv.listen(64); print('ready',PORT,flush=True)
while True:
    c,_=srv.accept(); c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
    while True:
        h=rd(c,4)
        if h is None: c.close(); break
        m=pickle.loads(rd(c,struct.unpack('!I',h)[0]))
        if m.get('reset'): out=dict(ok=True)
        else:
            t0=time.perf_counter(); im=m['images']['observation.images.image']; wr=m['images']['observation.images.image2']
            if FLIP: im,wr=im[::-1,::-1].copy(),wr[::-1,::-1].copy()
            obs={'full_image':resize_image_for_policy(im,224),'wrist_image':resize_image_for_policy(wr,224),'state':np.asarray(m['state'],dtype=np.float32)}
            with torch.no_grad(): acts=get_vla_action(cfg,vla,proc,obs,m['task'],head,proj,use_film=False)
            acts=np.stack([invert_gripper_action(normalize_gripper_action(np.asarray(a),binarize=True)) for a in acts]).astype(np.float32)
            out=dict(chunk=acts,ms=1e3*(time.perf_counter()-t0))
        b_=pickle.dumps(out); c.sendall(struct.pack('!I',len(b_))+b_)
