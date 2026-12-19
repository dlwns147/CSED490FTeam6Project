# E-0038 rt_eval_e38.py = E-0034 rt_eval_e34.py + continuous-motion families (code/make_runner.py; code/mfam.py):
#  --m1 1 --v V [--m1_ranges f.json]: the plate rides a random-reversal belt (V cm/s, --tau, range from the clearance json per task, else +-amp)
#         for the whole episode; custom success (mfam.Success, M1). --m2 1 --v V --amp A: the bowl rides the belt while on the table
#         (--m2_on table) and not two-finger grasped and < --m_lift above start; custom success (M2). v = 0 gives the static control S0.
#  --mtrace 1: per-step rows['mtr'] (target / plate pose, ee pose, grip, belt velocities, contacts). --m_test held|hold24: sanity hooks.
# rt_eval_exp.py = rt_eval.py + experimental flags (--resid, --rlrec/--explore, --gspeed, --policy remote/replay, --from_start, --paraphrase).
# REBUILT 2026-11-20 by scratchpad rebuild_exp.py after a NAS write error emptied the file; the scripted expert (--policy expert, Q11 probe B, parked) was not restored.
# Real-time LIBERO test. Time runs at the simulator's 20 Hz while a policy thinks, and the target object can ride a moving belt.
#  --d    inference latency in control steps (1 step = 50 ms)
#  --mode sync : robot holds still during inference, then runs E actions
#         async: robot keeps running its old plan; the new plan arrives d steps after its observation, entered at offset d
#  --v    belt speed in cm/s within +-amp cm of the start point; the belt lets go once the object is lifted --rel m
#  --belt tri : back and forth (periodic);  rand: reverses at random times, mean run --tau s (not periodic)
#  --vset 0,5,10 : draw each episode's speed from this list (data collection);  --rec f.npz : save per-step features, state, action
#  --ff k : oracle feed-forward: while the object rides the belt, add k x (true belt velocity) to the arm command (k=1: the arm co-moves with the object). Upper bound for aiming ahead.
#  --trace 1 : add per-step object / hand position, gripper command and belt velocity to each row, plus the final positions of the task objects
#  --frames f.npz : save camera frames of the first episode, for figures
import zlib
import sys,os,json,argparse,numpy as np,torch,time
import mujoco
G='/NAS/SJ/POSTECH/dl_imp/project/vla_gate'; sys.path.insert(0,G); S='/SSD/dl_imp_vla'
a=argparse.ArgumentParser(); a.add_argument('--policy',default='global'); a.add_argument('--suite',default='libero_spatial'); a.add_argument('--task',type=int); a.add_argument('--eps',type=int,default=10)
a.add_argument('--E',type=int,default=8); a.add_argument('--d',type=int,default=0); a.add_argument('--mode',default='async'); a.add_argument('--v',type=float,default=0.0); a.add_argument('--amp',type=float,default=5.0); a.add_argument('--axis',type=int,default=1)
a.add_argument('--nfe',type=int,default=8); a.add_argument('--init0',type=int,default=0); a.add_argument('--rel',type=float,default=0.005); a.add_argument('--npu',type=int,default=0); a.add_argument('--ckpt',default=''); a.add_argument('--out'); a.add_argument('--seed',type=int,default=1000); a.add_argument('--dev',default='cpu'); a.add_argument('--wallcap',type=int,default=6000)
# --hyb MODE (uncertainty-triggered Pi <-> pi0.5 hybrid, QUEUE 2026-11-25 19:43): at each student decision the remote VLA (--label_rport)
# is called when MODE=u and the head's flow-sample spread >= --hyb_tau; MODE=fixed is VLA-ULAP's accumulator schedule (2609.18663) at call
# fraction --hyb_q; MODE=random calls with probability --hyb_q. The VLA sees the frame at the decision, its plan arrives --hyb_dr steps
# later (time-aligned to that frame) and runs --hyb_e actions before the student plans again.
a.add_argument('--hyb',default=''); a.add_argument('--hyb_q',type=float,default=0.25); a.add_argument('--hyb_tau',type=float,default=0.0); a.add_argument('--hyb_dr',type=int,default=3); a.add_argument('--hyb_ns',type=int,default=16); a.add_argument('--hyb_e',type=int,default=5)
# --hyb_exec aligned|hold: aligned = the student keeps acting during the wait and the VLA plan runs time-aligned to its frame; hold = the arm
# holds still while the VLA computes and its plan runs from its first action on arrival (stop-and-think, as the VLA itself is deployed)
a.add_argument('--hyb_exec',default='aligned')
# --sel_k K / --sel oracle (best-of-K headroom test, QUEUE 2026-11-26): the head samples K chunks from different flow noise; 'oracle' executes
# the candidate closest to pi0.5's chunk (--label_rport) on the same frame over the first 5 actions, at no simulated time cost (an upper bound for a learned verifier)
a.add_argument('--sel_k',type=int,default=1); a.add_argument('--sel',default='')
# --nfe_set 1,2,4 (P-NFE, Codex card 3 headroom gate, 2026-12-01): the head integrates the SAME start noise with each listed number of Euler
# steps; the candidates go to the selector (--sel oracle picks the one nearest pi0.5's first 5 actions, ties to the fewer steps). Without
# --sel the plan is the candidate at --nfe. rows[]['sel'] then holds the chosen index into the list per decision.
a.add_argument('--nfe_set',default='')
# --did 1 (P-DID, Codex round 4, 2026-12-01): at the first contact-certified pickup (robosuite _check_grasp on the target and target z >= start
# + 1 cm, held 3 consecutive steps) the state is cloned and three worlds are rendered without stepping: d0 (as is), d1 (destination moved by
# --did_cm in a seeded horizontal direction u), pl (placebo: an irrelevant movable object moved by the same vector). Student (4 seeded flow
# samples) and the teacher (--label_rport, 4 samples) plan on each; the episode then ends. rows[]['did'] keeps the chunks' first 8 xy actions.
a.add_argument('--instr_alt',type=int,default=-1); a.add_argument('--didc',type=int,default=0); a.add_argument('--didl',type=int,default=0); a.add_argument('--tangent',type=int,default=0); a.add_argument('--expert',type=int,default=0); a.add_argument('--destff',default=''); a.add_argument('--seldump',default=''); a.add_argument('--destff_cfg',default=''); a.add_argument('--xinst',default=''); a.add_argument('--did',type=int,default=0); a.add_argument('--did_cm',type=float,default=8.0)
# --dart SIGMA.npy (DART noise injection, Laskey et al. 2017; QUEUE 2026-11-26): Gaussian noise with the per-dimension std in SIGMA.npy
# (the student's own action error vs. the teacher) is added to arm dims 0-5 of every executed action; the gripper is left clean
a.add_argument('--dart',default='')
# --vrec 1 (P-V2 velocity-level distillation data, 2026-11-26): with --rec and --label_rport, every recorded step also stores the student's
# own denoising path on that frame (4 points, mapped to pi0.5's action space) and pi0.5's velocity field at those points; one teacher call
a.add_argument('--vrec',type=int,default=0)
# --fq_head SCALES.npz (P-Q int8 NPU screen, 2026-11-26): fake int8 head (rt_gate/fq_head.py) with the calibrated input scales
a.add_argument('--fq_head',default='')
# --campose THETA_DEG,DZ (viewpoint study, 2026-11-27): orbit the third-person (agentview) camera by THETA about the vertical axis through
# the point it looks at on the table plane, and raise it by DZ m; applied after every reset, then one open-gripper no-op step re-renders
# the observation (use '0,0' for the matched unperturbed arm so every arm takes the same extra step)
a.add_argument('--campose',default='')
# --campose rand30,DZ draws THETA ~ U[-30, 30] deg per episode (seeded); --pvlab 1 (P-VP1 privileged-view DAgger): the labelling teacher
# sees the CANONICAL view (camera restored and the frame re-rendered for the teacher only), the student the perturbed one
a.add_argument('--pvlab',type=int,default=0)
# --frames_every K / --frames_wrist 1 (demo videos, 2026-11-27): record every K-th step of episode 0 (default 4), optionally with the wrist view
# --jump CM,TRIG (sudden-displacement test, 2026-11-27): once per episode, the first time the hand comes within TRIG cm of the target in xy
# before any close command, the target is teleported CM cm in the first of 8 compass directions (seeded order) whose new position stays
# >= 8 cm from every other object centre; --jump_ghost 1 draws and records the same trigger and direction without moving anything (control arm)
a.add_argument('--reset-seed',dest='reset_seed',type=int,default=None);  # E-0025: seed of env.reset only (default: --seed); --seed still drives the client torch / numpy streams
a.add_argument('--noise_seed',type=int,default=0); a.add_argument('--desc_from_bddl',type=int,default=0); a.add_argument('--desc_base',type=int,default=0); a.add_argument('--swappos',type=int,default=0); a.add_argument('--dd_mix',type=float,default=0.0); a.add_argument('--f2',default=''); a.add_argument('--tstar',type=int,default=-1); a.add_argument('--dd_lo',type=int,default=1); a.add_argument('--recbelt',type=int,default=0); a.add_argument('--f4',default=''); a.add_argument('--initpos',default=''); a.add_argument('--jump',default=''); a.add_argument('--jump_ghost',type=int,default=0); a.add_argument('--jump_frac',type=float,default=1.0)
# --rec_tgt 1 (P-GND, 2026-11-29): with --rec, also store the target object's position in the agentview image fed to the encoder, as (row, col)
# fractions of the image size ('tg', object body origin), from the simulator; train_t2.py --gnd uses it as a privileged grounding target for the tsa attention
a.add_argument('--rec_tgt',type=int,default=0)
# --gnd_oracle 1 (P-GND oracle arm): a tsa head's agentview attention is replaced by the true target map at the frames it plans from (privileged)
a.add_argument('--gnd_oracle',type=int,default=0)
# --cf_probe PREFIX (P-CFQ feasibility, 2026-11-29): after the swap, render the counterfactual of rt_gate/cf_query.py (swap undone, hand moved by
# the same offset), save real and counterfactual views, restore the exact state
a.add_argument('--cf_probe',default='')
# --cf_teacher 1 / --cf_label 1 (P-CFQ, 2026-11-29): on --swappos episodes, before the gripper first closes, the driving policy (cf_teacher) or the
# labelling teacher (cf_label) sees the counterfactual observation of rt_gate/cf_query.py instead of the real one (sim state restored exactly)
a.add_argument('--cf_teacher',type=int,default=0); a.add_argument('--cf_label',type=int,default=0)
# --cf_near CM (P-CFQ2): use the counterfactual only while the hand is more than CM cm (xy) from the target, and fall back to the real
# observation when the IK residual exceeds 1 mm (unreachable shift); 0 = always (P-CFQ step H behaviour)
a.add_argument('--cf_near',type=float,default=0.0)
a.add_argument('--feat_pair',default='')
a.add_argument('--frames_every',type=int,default=4); a.add_argument('--frames_wrist',type=int,default=0)
a.add_argument('--belt',default='tri'); a.add_argument('--tau',type=float,default=1.0); a.add_argument('--vset',default=''); a.add_argument('--rec',default=''); a.add_argument('--frames',default=''); a.add_argument('--probe',type=int,default=0); a.add_argument('--hgap',type=int,default=1); a.add_argument('--inpaint',type=int,default=0); a.add_argument('--safe',type=int,default=0); a.add_argument('--ens',type=float,default=-1); a.add_argument('--bid',type=int,default=0); a.add_argument('--grel',type=float,default=0); a.add_argument('--dauto',type=int,default=0); a.add_argument('--pnoise',type=float,default=0); a.add_argument('--pblur',type=float,default=0); a.add_argument('--pbright',type=float,default=1.0); a.add_argument('--pi',default=''); a.add_argument('--ff',type=float,default=0); a.add_argument('--trace',type=int,default=0); a.add_argument('--resid',default=''); a.add_argument('--rclip',type=float,default=0.5); a.add_argument('--explore',type=float,default=0); a.add_argument('--rlrec',default=''); a.add_argument('--gspeed',type=float,default=1.0); a.add_argument('--rport',type=int,default=9920); a.add_argument('--from_start',type=int,default=0); a.add_argument('--paraphrase',default=''); a.add_argument('--rec_raw',default=''); a.add_argument('--oclose',type=int,default=0); a.add_argument('--retry',type=int,default=0); a.add_argument('--fresh',type=int,default=0); a.add_argument('--label_rport',type=int,default=0); a.add_argument('--move_obj',default=''); a.add_argument('--feat_rport',type=int,default=10310); a.add_argument('--rt_w',type=float,default=0.0045); a.add_argument('--oc_r',type=float,default=0.06); a.add_argument('--oc_z',type=float,default=0.055); a.add_argument('--rec_raw_vmax',type=float,default=7.5); a.add_argument('--rmd',default=''); a.add_argument('--mblur_ms',type=float,default=0.0); a.add_argument('--lab_camfx',type=int,default=0); a.add_argument('--takeover',default=''); a.add_argument('--head_ens',default=''); a.add_argument('--mblur_k',type=int,default=5); a.add_argument('--rmd_every',type=int,default=4)
# --armnom 1 (E-0024, 2026-12-02): right after reset substitute the canonical Panda home (R.robots[0].init_qpos) into the arm's qpos
# (arm qvel zeroed) and re-render without a sim step, so a LIBERO-Plus Spatial Robot-init cell is replayed from the NOMINAL arm pose while
# every object/scene variable is left exactly as reset (the matched-pair control for the robot-init perturbation). No effect on other suites.
a.add_argument('--armnom',type=int,default=0)
# --rtraj 1 (E-0024, 2026-12-02): append a richer per-step opening-motion record to each row under key 'tr2' (arm joint qpos, per-joint
# limit margins, MuJoCo contact count, and the executed 7-dim command) so the opening-command / posture mechanism metrics can be scored.
a.add_argument('--rtraj',type=int,default=0)
a.add_argument('--vid',default='',help='E-0058 p10: demo video frames: extra render camera (agentview, 480x480, not seen by the policy) every 2 steps to this npz'); a.add_argument('--sheet',default='',help='E-0058 p8: save agentview frames every 10 steps with the plate position (pixels) to this npz'); a.add_argument('--noop',type=int,default=0,help='E-0058 p8 smoke: the policy output is replaced by a zero action with the gripper open'); a.add_argument('--pas',default='',help='E-0058 p8: paths json (p8_plan.py): the moving plate makes ONE pass'); a.add_argument('--e58_frames',default=''); a.add_argument('--after',type=int,default=0,help='E-0058: env steps of continued control after the stay window is reached (100 = 5 s); the plate keeps moving'); a.add_argument('--m1',type=int,default=0); a.add_argument('--m2',type=int,default=0); a.add_argument('--m_hold',type=int,default=20); a.add_argument('--m_lift',type=float,default=0.03); a.add_argument('--m1_ranges',default=''); a.add_argument('--m2_on',default='table'); a.add_argument('--m2_ranges',default=''); a.add_argument('--mtrace',type=int,default=0); a.add_argument('--m_test',default=''); a.add_argument('--pace',type=int,default=0); a.add_argument('--dd_file',default='',help='json with ms: every decision delay = ceil(ms / 50) of a seeded draw from these measured decision times'); a.add_argument('--rck',default='',help='TurboVLA server identity that must answer: rel@pi, bc@gpu, ...'); a.add_argument('--arm',default=''); a.add_argument('--cond',default=''); a.add_argument('--stage',type=int,default=0); a.add_argument('--e41_frames',default=''); a.add_argument('--stay',type=int,default=0); a.add_argument('--snaps',default=''); a.add_argument('--resize_ms',type=float,default=0.0); a.add_argument('--m_inits',default=''); a.add_argument('--m2_belt',default='step',choices=['sub','step'])
A=a.parse_args()
_dev_req=A.dev
E31=os.environ.get('E31_PROF')=='1'; PROF=dict(t_proc=float(os.environ.get('E31_T0',time.time())),t_args=time.time(),pre=0.0,plan=0.0,step=0.0,reset=0.0,nstep=0)
if os.environ.get('E31_DET')=='1':
    import random; random.seed(A.seed); torch.use_deterministic_algorithms(True,warn_only=True); torch.backends.cudnn.deterministic=True; torch.backends.cudnn.benchmark=False
if A.dev.startswith('cuda:'): torch.cuda.set_device(int(A.dev.split(':')[1]))  # default CUDA device = the job's GPU, so stray default-device allocations stop landing on GPU 0 (OOM 2026-11-20). CUDA_VISIBLE_DEVICES breaks robosuite's EGL device check
torch.set_num_threads(2); dev=A.dev if A.policy=='sp' else 'cpu'
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env,make_env_pre_post_processors; from lerobot.envs.utils import preprocess_observation,add_envs_task
cfg=LiberoEnv(task=A.suite,task_ids=[A.task],observation_height=256,observation_width=256); env=make_env(cfg,n_envs=1)[A.suite][A.task]; pre,_=make_env_pre_post_processors(cfg,None)
desc=env.call('task_description')[0]; PROF['t_env']=time.time()
if A.paraphrase: desc=json.load(open(A.paraphrase))[str(A.task)]  # --paraphrase f.json: the policy gets a reworded instruction (the env's success check is unchanged)
maxs=env.call('_max_episode_steps')[0]; w=env.envs[0]; R=w._env.env; R.horizon=10**8; maxs=10**9  # E-0034: no action cap; the loop is bounded by --wallcap (env steps incl. holds)
LZ=os.environ.get('E31_LAZY','0'); NEED31=[True]; _lzc={}
def _lz_install():  # robosuite builds a new sim on every reset: the render hook is installed after each reset
    if LZ=='0': return
    _r0=R.sim.render  # E31_LAZY=1: camera images are rendered only for steps whose observation a decision can read (t+1 >= nxt-hgap-1, plus the first steps); other steps reuse the cache
    def _lz(**kw):  # E31_LAZY=poison: skipped renders return a constant grey image (a trace equal to the non-lazy one proves skipped frames are never read)
        k=repr(sorted(kw.items()))
        if NEED31[0] or k not in _lzc: out=_r0(**kw); _lzc[k]=out; PROF['rend']=PROF.get('rend',0)+1; return out
        PROF['rend_skip']=PROF.get('rend_skip',0)+1; return np.full_like(_lzc[k],127) if LZ=='poison' else _lzc[k]
    R.sim.render=_lz
# --desc_from_bddl 1 (2026-11-28, LIBERO-PRO language suites): the policy gets the instruction written in the task's BDDL file (where LIBERO-PRO puts its
# paraphrase) instead of the name-derived task.language that LeRobot reports
# --desc_base 1 (2026-11-28, LIBERO-Plus instruction control): replace the suffix-tagged benchmark instruction ("... table 11", "... view ... initstate 0")
# by the longest of the 40 training instructions it starts with (paraphrased Language tasks match none and stay as they are)
if A.desc_base:
    import pandas as _pd
    _nm=sorted(_pd.read_parquet('/SSD/dl_imp_vla/data/lerobot_libero/meta/tasks.parquet').index,key=len,reverse=True); _m=[n for n in _nm if desc.startswith(n)]
    if _m: desc=_m[0]
# --instr_alt K (P-ROLE-S causal source intervention, Codex round 4, 2026-12-01; LIBERO-Object only): the policy (student text and the
# teacher's prompt alike) is told to pick up the K-th other object present in the scene (sorted by name, excluding the task's target and the
# basket) with the suite's own template; the scene and the env's success check are unchanged. Readout: first-close object identity.
a_alt=None
if A.instr_alt>=0:
    assert A.suite=='libero_object', '--instr_alt is defined for LIBERO-Object'
    _tg=desc.split('pick up the ')[1].split(' and place')[0].replace(' ','_')
    _oth=sorted(n_ for n_ in R.obj_body_id if not n_.startswith(_tg) and not n_.startswith('basket'))
    a_alt=_oth[A.instr_alt%len(_oth)]; desc='pick up the '+a_alt.rsplit('_',1)[0].replace('_',' ')+' and place it in the basket'; print('INSTR_ALT',a_alt,'|',desc,flush=True)
# --xinst SWAP,INSTR (P-XINST, Codex round 7, 2026-12-01; LIBERO-Object): B = the first (by name) free object other than the task's target
# and the basket. SWAP 1 exchanges the target's and B's positions after each reset; INSTR A keeps the instruction, INSTR B names B with the
# suite's template (student text and teacher prompt alike). Readout: the first object lifted >= 2 cm with a robosuite grasp for 3 steps.
XB=None
if A.xinst:
    assert A.suite=='libero_object'
    _tgx=desc.split('pick up the ')[1].split(' and place')[0].replace(' ','_')
    _othx=sorted(n_ for n_ in R.obj_body_id if not n_.startswith(_tgx) and not n_.startswith('basket'))
    XB=_othx[0]; XSW,XIN=A.xinst.split(',')
    if XIN=='B': desc='pick up the '+XB.rsplit('_',1)[0].replace('_',' ')+' and place it in the basket'
    print('XINST B',XB,'swap',XSW,'instr',XIN,'|',desc,flush=True)
if A.desc_from_bddl: _li=R.parsed_problem['language_instruction']; desc=' '.join(_li) if isinstance(_li,(list,tuple)) else str(_li)

def clip_setup(name='RN50',size=224):
    import open_clip
    m,_,_=open_clip.create_model_and_transforms(name,pretrained='openai',device=dev); m.eval(); tok=open_clip.get_tokenizer(name)
    with torch.no_grad(): txt=torch.nn.functional.normalize(m.encode_text(tok([desc]).to(dev)).float(),dim=-1)
    mean=torch.tensor([0.48145466,0.4578275,0.40821073],device=dev).view(1,3,1,1); std=torch.tensor([0.26862954,0.26130258,0.27577711],device=dev).view(1,3,1,1)
    prep=lambda x:(torch.nn.functional.interpolate(x.float().to(dev),size=(size,size),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)-mean)/std
    return m,txt,prep
def camfx(x):  # simulated camera: brightness gain, Gaussian blur (sigma in px), pixel noise (std, 0-1 scale)
    if A.pbright!=1.0: x=(x*A.pbright).clamp(0,1)
    if A.pblur>0:
        r=int(3*A.pblur)+1; g=torch.exp(-torch.arange(-r,r+1,dtype=x.dtype,device=x.device)**2/(2*A.pblur**2)); g=g/g.sum(); C_=x.shape[1]
        x=torch.nn.functional.conv2d(torch.nn.functional.pad(x,(r,r,0,0),mode='replicate'),g.view(1,1,1,-1).repeat(C_,1,1,1),groups=C_)
        x=torch.nn.functional.conv2d(torch.nn.functional.pad(x,(0,0,r,r),mode='replicate'),g.view(1,1,-1,1).repeat(C_,1,1,1),groups=C_)
    if A.pnoise: x=(x+A.pnoise*torch.randn_like(x)).clamp(0,1)
    return x
class GlobalP:
    H=16
    def __init__(s,ck='gate_RN50_flow_s0.pt'):
        from common import Policy
        C=torch.load(f'{S}/ckpt/{A.ckpt or ck}',weights_only=False,map_location='cpu'); s.C=C; s.p=Policy(dim=C['dim'],hist=C['hist'],H=C['H'],mode=C['mode'],views=C.get('views',2)).eval(); s.p.load_state_dict(C['sd'])
        s.m,s.txt,s.prep=clip_setup(); s.Im,s.Is,s.sm,s.ss,s.amin,s.amax=[torch.tensor(C[k]) for k in ['Imean','Istd','smean','sstd','amin','amax']]
    def feat(s,o):
        with torch.no_grad(): I=torch.stack([s.m.encode_image(s.prep(o[k])).float() for k in ['observation.images.image','observation.images.image2']],1)
        return (I-s.Im)/s.Is
    def plan(s,o1,o0,f=None,pre_a=None,ref=None):
        f=[s.feat(o1),s.feat(o0)]; st=[(o['observation.state']-s.sm)/s.ss for o in (o1,o0)]
        pl=s.p.act(torch.stack(f,1),torch.stack(st,1),s.txt,steps=A.nfe)
        return ((pl[0]+1)/2*(s.amax-s.amin)+s.amin).numpy()
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/rt_gate'); import camframe as CF
ROLEZ0=[0.0]  # P-ROLE: the target body's z at the start of the episode
ROLERUN=[0]  # P-ROLE: consecutive steps the carry condition has held
DID={}  # P-DID probe state (per episode)
TG={}  # P-TANGENT probe state (per episode)
DFF={}  # P-DEST-FF state (per episode)
CAMF=dict(R=None,L=None)  # per-episode camera rotation for --camframe heads (set after each reset)
class SpP:
    H=16
    def __init__(s):
        os.environ['MODE']='flow'; from train_sp import SpPolicy
        C=torch.load(f"{S}/ckpt/{A.ckpt or 'sp_RN50_flow_s0.pt'}",weights_only=False,map_location='cpu'); s.C=C; s.H=C.get('H',16); s.p=SpPolicy(H=s.H,w=C.get('w',1024),blocks=C.get('blocks',4),tsa=C.get('tsa',0),state=C.get('state_dim',11 if C.get('stage') else 8)).eval(); fe=C.get('feat','rn50sp')
        s.m,s.txt,s.prep=clip_setup(); v=s.m.visual; s.trunk=lambda x:v.layer4(v.layer3(v.layer2(v.layer1(v.stem(x)))))
        s.pi05=None
        if fe=='pi05':  # T2: features come from pi0.5's vision tower, served on --feat_rport (serve_pi05.py feature endpoint)
            _rp=A.rport; A.rport=A.feat_rport; s.pi05=RemoteP(); A.rport=_rp
        elif fe!='rn50sp':  # encoder-sweep variant (enc_sweep/enc.py): its own trunk, input size, grid and PCA
            sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/enc_sweep'); from enc import trunk; s.trunk,size,G,_=trunk(fe,dev); _,_,s.prep=clip_setup(size=size)
            y,x=torch.meshgrid(torch.linspace(-1,1,G),torch.linspace(-1,1,G),indexing='ij'); s.p.xy=torch.stack([x.flatten(),y.flatten()],-1)
        s.rtc=C.get('rtc',0)
        if s.rtc: from rtc_mod import add_mask; add_mask(s.p,s.H)
        s.p.load_state_dict(C['sd']); s.p.to(dev)
        if A.fq_head:
            # P-Q: per-channel int8 weights + calibrated per-tensor int8 inputs on every Linear of the head
            from fq_head import apply_fq; _z=np.load(A.fq_head); apply_fq(s.p,{k:_z[k] for k in _z.files})
        # --head_ens a.pt,b.pt (head ensemble, 2026-11-24): extra heads with the same features / normalisation (training-seed replicas);
        # each plan is the mean of all heads' chunks, every head sampled from the same flow noise
        s.extra=[]
        for ck_ in [x for x in A.head_ens.split(',') if x]:
            C2=torch.load(f'{S}/ckpt/{ck_}',weights_only=False,map_location='cpu'); p2=SpPolicy(H=s.H,w=C2.get('w',1024),blocks=C2.get('blocks',4)).eval()
            if hasattr(s.p,'xy'): p2.xy=s.p.xy.clone()
            p2.load_state_dict(C2['sd']); p2.to(dev); s.extra.append(p2)
        Pz=np.load(f'{S}/feat/{fe}_pca.npz') if fe!='pi05' else dict(P=np.eye(64,dtype=np.float32),mu=np.zeros(64,dtype=np.float32)); s.P=torch.tensor(Pz['P'],device=dev); s.mu=torch.tensor(Pz['mu'],device=dev); s.sm,s.ss,s.amin,s.amax=[torch.tensor(C[k]) for k in ['smean','sstd','amin','amax']]
        from rtid import identity; s.rt=dict(identity([s.p,s.m,s.P,s.mu]+s.extra,[f"{S}/ckpt/{A.ckpt or 'sp_RN50_flow_s0.pt'}"]+([f'{S}/feat/{fe}_pca.npz'] if fe!='pi05' else [])),server='rt_eval_e43.py (in process)',dtype=str(next(s.p.parameters()).dtype),stored_bytes=sum(t.numel()*t.element_size() for t in s.p.state_dict().values()))  # runtime identity (E-0043 p3): read from the loaded modules, logging only
        if A.npu:
            from npu_client import NPU; s.npu=NPU(n=49*64*4); s.Mp=np.load(f'{S}/sp_npu_map.npz') if fe=='rn50sp' else None  # x4d: chip already outputs the final 64 channels
    def feat(s,o):
        v=s.m.visual; r=[]
        if s.pi05 is not None:
            img={k:(o[k][0].permute(1,2,0).numpy()*255).round().astype(np.uint8) for k in ('observation.images.image','observation.images.image2')}
            return torch.tensor(s.pi05._io(dict(feat=True,images=img))['feat'],dtype=torch.float32,device=dev)[None]/s.C['Is']
        if A.npu:  # real Hailo-8L spatial features, then the linear channel map fitted on calibration frames only
            for k in ['observation.images.image','observation.images.image2']:
                x=torch.nn.functional.interpolate(o[k].float(),size=(224,224),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)
                u=(x*255).round().byte().permute(0,2,3,1).numpy()[0]; y=s.npu.embed(u).reshape(49,64); y=((y-s.Mp['mx'])@s.Mp['W']+s.Mp['my']) if s.Mp is not None else y; r.append(torch.tensor(y/s.C['Is'],dtype=torch.float32)[None])
            if A.feat_pair:
                # --feat_pair FILE (P-QAT, 2026-11-30): also compute the float trunk features of the same frames and keep (HEF, float) pairs
                with torch.no_grad():
                    fl=[]
                    for k in ['observation.images.image','observation.images.image2']:
                        im_=camfx(o[k].float()); h=s.trunk(s.prep(im_)).float(); h=h.permute(0,2,3,1).reshape(1,-1,h.shape[1]); fl.append(((h-s.mu)@s.P/s.C['Is']).cpu())
                FP.append((torch.stack(r,1).numpy()[0].astype(np.float16),torch.stack(fl,1).numpy()[0].astype(np.float16),o['observation.state'].reshape(-1).float().numpy()))  # + robot state (2026-12-01, feedback-Jacobian probe)
            return torch.stack(r,1).to(dev)
        with torch.no_grad():
            for k in ['observation.images.image','observation.images.image2']:
                im_=camfx(o[k].float()); h=s.trunk(s.prep(im_)).float(); h=h.permute(0,2,3,1).reshape(1,-1,h.shape[1]); r.append((h-s.mu)@s.P/s.C['Is'])  # --pnoise: camera pixel noise (std, 0-1 scale)
        return torch.stack(r,1)
    def path(s,o1,o0,f):
        # --vrec: the points x_s of the head's own Euler path at s = 0, 1/nfe, ..., (nfe-1)/nfe (normalised student units), and the s values
        st=[((o['observation.state']-s.sm)/s.ss).to(dev) for o in (o1,o0)]; img,S_=torch.stack(list(f),1),torch.stack(st,1); X=[]
        with torch.no_grad():
            a=torch.randn(1,s.H,7,device=dev); dt=1/A.nfe
            for j in range(A.nfe): X.append(a[0].cpu().numpy().copy()); a=a+dt*s.p.vel(img,S_,s.txt,a,torch.full((1,),j*dt,device=dev))
        return np.stack(X),np.arange(A.nfe,dtype=np.float32)/A.nfe,a[0].cpu().numpy()
    def plan(s,o1,o0,f=None,pre_a=None,ref=None):
        _so=lambda o:(torch.tensor(CF.state_to_cam(o['observation.state'].numpy(),CAMF['R'],CAMF['L']),dtype=torch.float32) if CAMF['R'] is not None else o['observation.state'])  # --camframe heads: camera-relative state
        if s.C.get('role_state') in (2,3):
            # P-ROLE-S/-D (information-matched): 15-dim [h, rot, fingers, s, d, p]; role_state 3 expresses h, s, d relative to the active role object
            _sv=np.asarray(R.sim.data.body_xpos[bid],dtype=np.float64); _dk=[k for k in R.obj_of_interest if k!=name and k in R.obj_body_id]; _dv=np.asarray(R.sim.data.body_xpos[R.obj_body_id[_dk[0]]],dtype=np.float64)
            _so=lambda o:torch.tensor(CF.role_state(o['observation.state'].reshape(-1).numpy(),_sv,_dv,ROLERUN[0]>=5,s.C['role_state']==3),dtype=torch.float32)[None]
        elif s.C.get('role_state'):
            # P-ROLE oracle head: hand position relative to the target object until it is lifted (> start + 2 cm), then to the destination
            _ob=np.asarray(R.sim.data.body_xpos[bid],dtype=np.float64); _dk=[k for k in R.obj_of_interest if k!=name and k in R.obj_body_id]
            _role=_ob if (_ob[2]-ROLEZ0[0])<=0.02 else np.asarray(R.sim.data.body_xpos[R.obj_body_id[_dk[0]]],dtype=np.float64)
            _so0=_so; _so=lambda o:(lambda x:torch.cat([x[...,0:3]-torch.tensor(_role,dtype=x.dtype),x[...,3:]],-1))(_so0(o))
        st=[((_so(o)-s.sm)/s.ss).to(dev) for o in (o1,o0)]; f=f or (s.feat(o1),s.feat(o0))
        if s.C.get('stage'):  # P-MEM: completed grasp-release cycles of this episode (from the executed gripper commands), one-hot 0 / 1 / 2+
            _oh=torch.zeros(1,3,device=dev); _oh[0,min(STG['n'],2)]=1; st=[torch.cat([x.to(dev).reshape(1,-1),_oh],1) for x in st]
        img,S_=torch.stack(list(f),1),torch.stack(st,1)
        if ref is not None and len(ref)>0 and A.bid>1:  # bidirectional decoding, backward-coherence term (Liu et al. 2024): sample K, keep the one closest to the old plan
            K=A.bid; cands=s.p.act(img.repeat(K,1,1,1,1),S_.repeat(K,1,1),s.txt.repeat(K,1),steps=A.nfe).cpu(); cands=(cands+1)/2*(s.amax-s.amin)+s.amin
            m=len(ref); r=torch.tensor(np.stack(ref),dtype=torch.float32); sc_=(s.amax-s.amin)+1e-6; dist=(((cands[:,:m]-r[None])/sc_)**2).sum((1,2))
            return cands[int(dist.argmin())].numpy()
        if A.rlrec and (pre_a is None or len(pre_a)==0):  # --rlrec: RL rollout. Keep the flow's start noise a0 and add Gaussian exploration (--explore, normalised units) to the chunk
            with torch.no_grad():
                a0=torch.randn(1,s.H,7,device=dev); a=a0.clone(); dt=1/A.nfe
                for j in range(A.nfe): a=a+dt*s.p.vel(img,S_,s.txt,a,torch.full((1,),j*dt,device=dev))
                eps=A.explore*torch.randn_like(a); pl=(a+eps).cpu()
            RL['img'].append(img[0].half().cpu().numpy()); RL['st'].append(S_[0].cpu().numpy()); RL['a0'].append(a0[0].cpu().numpy()); RL['act'].append(pl[0].numpy()); RL['ep'].append(ep); RL['t'].append(pend[0])
        elif pre_a is None or len(pre_a)==0:
            if getattr(s,'extra',None):
                sd_=int(torch.randint(0,2**31-1,(1,)).item()); outs_=[]
                for h_ in [s.p]+s.extra:
                    torch.manual_seed(sd_); outs_.append(h_.act(img,S_,s.txt,steps=A.nfe))
                pl=torch.stack(outs_).mean(0).cpu()
            elif A.nfe_set:
                with torch.no_grad():
                    a0=torch.randn(1,s.H,7,device=dev); C_=[]
                    for n_ in [int(x) for x in A.nfe_set.split(',')]:
                        a=a0.clone(); dt=1/n_
                        for j in range(n_): a=a+dt*s.p.vel(img,S_,s.txt,a,torch.full((1,),j*dt,device=dev))
                        C_.append(a[0])
                    A_=torch.stack(C_).cpu()  # no clamp, as in act()
                s.cands=((A_+1)/2*(s.amax-s.amin)+s.amin).numpy(); pl=A_[[ [int(x) for x in A.nfe_set.split(',')].index(A.nfe) ]]
            elif A.sel_k>1:
                # --sel_k K: K candidate chunks; the first is the default plan, all are kept (env units) for the selector
                A_=s.p.act(img.repeat(A.sel_k,1,1,1,1),S_.repeat(A.sel_k,1,1),s.txt.repeat(A.sel_k,1),steps=A.nfe).cpu(); s.cands=((A_+1)/2*(s.amax-s.amin)+s.amin).numpy(); pl=A_[:1]
            elif A.hyb=='u':
                # --hyb u: hyb_ns flow samples from different noise; the first is the plan, the spread of the first 5 normalised actions is the trigger
                A_=s.p.act(img.repeat(A.hyb_ns,1,1,1,1),S_.repeat(A.hyb_ns,1,1),s.txt.repeat(A.hyb_ns,1),steps=A.nfe).cpu(); s.u=float(A_[:,:5].std(0).mean()); pl=A_[:1]
            elif os.environ.get('E40_NOISE')=='1':  # E-0040 SIM: the board server's noise, the same Euler steps as act()
                if ep!=getattr(s,'lastep',-1): s.lastep=ep; s.nd=0
                a=torch.tensor(np.random.default_rng([A.seed*1000003+ep,s.nd]).standard_normal(s.H*7).astype(np.float32),device=dev).reshape(1,s.H,7); s.nd+=1; dt=1/A.nfe
                with torch.no_grad():
                    for j in range(A.nfe): a=a+dt*s.p.vel(img,S_,s.txt,a,torch.full((1,),j*dt,device=dev))
                pl=a.cpu()
            else: pl=s.p.act(img,S_,s.txt,steps=A.nfe).cpu()
        else:  # --inpaint: the first k actions are already committed (they run while this plan is computed); pin them on the flow path
            k=min(len(pre_a),s.H); y=torch.tensor(np.clip(2*(np.asarray(pre_a[:k])-s.amin.numpy())/(s.amax-s.amin).numpy()-1,-1,1),dtype=torch.float32,device=dev)[None]
            with torch.no_grad():
                nz=torch.randn(1,s.H,7,device=dev); a=nz.clone(); dt=1/A.nfe
                if s.rtc:  # training-time RTC: committed prefix is given clean, with its mask
                    s.p.inp.mask=(torch.arange(s.H,device=dev)[None]<k).float(); a[:,:k]=y
                    for j in range(A.nfe): a=a+dt*s.p.vel(img,S_,s.txt,a,torch.full((1,),j*dt,device=dev)); a[:,:k]=y
                    s.p.inp.mask=None
                else:
                    for j in range(A.nfe):
                        a=a+dt*s.p.vel(img,S_,s.txt,a,torch.full((1,),j*dt,device=dev)); a[:,:k]=nz[:,:k]+(y-nz[:,:k])*((j+1)*dt)
            pl=a.cpu()
        if A.resid:  # --resid theta.npy: learned linear residual on the policy's own keypoints (now, now-prev) and state, added to x/y/z/gripper of the whole chunk (normalised units)
            if not hasattr(s,'th'): s.th=torch.tensor(np.load(A.resid),dtype=torch.float32).reshape(4,-1)
            with torch.no_grad():
                kp=s.p.cam(img)[...,:64].cpu()  # (1, 2 times, 2 cams, 64)
                phi=torch.cat([kp[0,0].flatten(),10*(kp[0,0]-kp[0,1]).flatten(),S_[0,0].cpu().float(),torch.ones(1)])
                r=(s.th@phi).clamp(-A.rclip,A.rclip); pl=pl.clone(); pl[0,:,[0,1,2,6]]=pl[0,:,[0,1,2,6]]+r  # no clamp: the base plan is not clamped either
        out_=((pl[0]+1)/2*(s.amax-s.amin)+s.amin).numpy()
        if CAMF['R'] is not None:  # camera-frame head: rotate the chunk back to the world frame with this episode's camera rotation
            assert pre_a is None or len(pre_a)==0, '--inpaint is not defined for camera-frame heads'; out_=CF.act_from_cam(out_,CAMF['R']).astype(np.float32)
        return out_
class SmolP:
    H=50
    def __init__(s):
        from lerobot.policies.smolvla.modeling_smolvla import SmolVLAPolicy; from lerobot.policies.factory import make_pre_post_processors
        path=f'{S}/smolvla_libero'; from lerobot.configs.policies import PreTrainedConfig; cfg_=PreTrainedConfig.from_pretrained('HuggingFaceVLA/smolvla_libero'); cfg_.device=A.dev; s.p=SmolVLAPolicy.from_pretrained('HuggingFaceVLA/smolvla_libero',config=cfg_).to(A.dev).eval()  # load straight onto --dev (config.device 'cuda' put every job's VLM on GPU 0 first)
        s.pre,s.post=make_pre_post_processors(policy_cfg=s.p.config,pretrained_path='HuggingFaceVLA/smolvla_libero',preprocessor_overrides={'device_processor':{'device':A.dev}})
    def plan(s,o1,o0,f=None,pre_a=None,ref=None):
        o=add_envs_task(env,dict(o1))
        if A.paraphrase: o['task']=[desc]  # reworded instruction for SmolVLA too
        o=s.pre(o)
        with torch.no_grad(): s.p.reset(); c=s.p.predict_action_chunk(o)
        return s.post(c).float().cpu().numpy()[0]
class PiP:  # --policy pi: the whole policy runs on the Raspberry Pi (Hailo encoder + NumPy flow head) through an SSH tunnel
    # PI_PORT (2026-11-27, Q-Pi13): other server ports speaking the same protocol, comma list, one picked by pid (default 9912)
    H=16
    def __init__(s):
        import socket,pandas as pd; _pp=[int(x) for x in os.environ.get('PI_PORT','9912').split(',')]; s.c=socket.create_connection(('127.0.0.1',_pp[os.getpid()%len(_pp)])); s.c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1); s.c.settimeout(60); s.req=None; s.dump=[]; assert os.environ.get('E31_SEED')=='1' and A.resize_ms==0
        names=list(pd.read_parquet(f'{S}/data/lerobot_libero/meta/tasks.parquet').sort_values('task_index').index)
        # PI_NAMES (2026-11-28, board LIBERO-Plus): a json list extending the 40 names with benchmark instructions, matching an extended T on the Pi
        if os.environ.get('PI_NAMES'): names=json.load(open(os.environ['PI_NAMES']))
        s.tid=names.index(desc); s.ms=[]; s.prof=[]; s.acts=[]; s.n=0; s.lastep=-1
    def fr(s,o,k):
        im_=camfx(o[k].float())  # camera effects, as for --policy sp
        return (im_.clamp(0,1)*255).round().byte().permute(0,2,3,1).numpy()[0].tobytes()
    def plan(s,o1,o0,f=None,pre_a=None,ref=None):
        import struct; ks=['observation.images.image','observation.images.image2']
        _t0=time.time()
        fr_=b''.join(s.fr(o,k) for o in (o1,o0) for k in ks); st_=np.concatenate([o1['observation.state'][0].numpy(),o0['observation.state'][0].numpy()]).astype(np.float32).tobytes(); _t1=time.time()
        if os.environ.get('E31_SEED')=='1':  # seed + decision index to the server: the flow-head noise is keyed by (seed, episode, decision)
            if ep!=s.lastep: s.lastep=ep; s.n=0
            msg=struct.pack('ii',s.tid,A.nfe|0x10000)+fr_+st_+struct.pack('<qq',A.seed*1000003+ep,s.n); s.n+=1; ext=True
        else: msg=struct.pack('ii',s.tid,A.nfe)+fr_+st_; ext=False
        if A.pace and s.req and s.req[0]==ep: time.sleep(max(0.0,0.05*(t-s.req[1])-(time.time()-s.req[2])))  # E-0040 real-time request spacing
        _gap=1e3*(time.time()-s.req[2]) if s.req and s.req[0]==ep else None; s.req=(ep,t,time.time())
        t0=time.time(); s.c.sendall(msg); n=16*7*4+3*4+(6*4+2*4 if ext else 0); b=bytearray()
        # an empty recv means the Pi server closed the socket; raise instead of spinning forever (2026-11-23 Q-Pi1 incident)
        while len(b)<n:
            d_=s.c.recv(n-len(b))
            if not d_: raise ConnectionError('Pi policy server closed the connection')
            b+=d_
        _t2=time.time()
        a=np.frombuffer(bytes(b[:16*7*4]),dtype=np.float32).reshape(16,7).copy(); tm=np.frombuffer(bytes(b[16*7*4:16*7*4+12]),dtype=np.float32); xt=np.frombuffer(bytes(b[16*7*4+12:16*7*4+36]),dtype=np.float32); _rc=[int(x) for x in np.frombuffer(bytes(b[16*7*4+36:]),dtype=np.uint32)]
        s.last_ms=float(xt[2]-tm[1]-xt[5]); s.ms.append((float(tm[0]),float(tm[1]),float(tm[2]),1e3*(time.time()-t0)))
        if E31: s.prof.append(dict(ep=ep,step=t,gap_ms=_gap,dec_ms=s.last_ms,t=_t0,enc_ms=1e3*(_t1-_t0),rtt_ms=1e3*(_t2-t0),npu_now=float(tm[0]),npu_prev=float(tm[1]),head=float(tm[2]),resize=float(xt[4]),resize_prev=float(xt[5]),pre=float(xt[0]),total=float(xt[2]),wait=float(xt[3]),rs_crc=_rc,raw_crc=zlib.crc32(fr_[:2*256*256*3]),chunk_crc=zlib.crc32(bytes(b[:448])),where='pi'))
        if os.environ.get('E31_ACTS')=='1': s.acts.append(a.copy())
        if os.environ.get('E40_DUMP'): s.dump.append(dict(raw=np.stack([(o[k][0]*255).round().byte().numpy() for o in (o1,o0) for k in ks]),st=np.stack([o1['observation.state'][0].numpy(),o0['observation.state'][0].numpy()]),key=np.array([A.seed*1000003+ep,s.n-1]),tid=s.tid,act=a.copy(),msg=np.frombuffer(msg,np.uint8)))
        return a
if A.gspeed!=1.0:  # --gspeed k: the gripper opens / closes k times faster (robosuite PandaGripper ramps 0.01 per sim step)
    import robosuite.models.grippers.panda_gripper as _pg; _pg.PandaGripper.speed=property(lambda self:0.01*A.gspeed)
class ReplayP:  # --policy replay: re-executes the actions recorded by --rec (env REPLAY=f.npz), episode by episode; use with --d 0 --E 1
    H=16
    def __init__(s): s.Z=np.load(os.environ['REPLAY'])
    def plan(s,o1,o0,f=None,pre_a=None,ref=None):
        a=s.Z['act'][s.Z['ep']==ep]; i=pend[0]; c=a[i:i+s.H]
        if len(c)<s.H: c=np.concatenate([c,np.tile(np.r_[np.zeros(6),c[-1,6] if len(c) else -1.0],(s.H-len(c),1))])
        return c.astype(np.float32)
class RemoteP:  # --policy remote: a baseline policy served from its own environment (baselines/serve_*.py) on 127.0.0.1:--rport.
    # Sends the raw observation (two 256x256 uint8 cameras as LIBERO renders them through lerobot, the 8-D state, the task text);
    # receives an (H, 7) action chunk in the environment's action units. Each episode starts with a reset message.
    H=16
    def __init__(s):
        import socket; s.c=socket.create_connection(('127.0.0.1',A.rport)); s.c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1); s.c.settimeout(120); s.ep=None; s.req=None; s.prof=[]; s.n=0
    def _io(s,msg):
        import pickle,struct
        b=pickle.dumps(msg); s.c.sendall(struct.pack('!I',len(b))+b); n=struct.unpack('!I',s._rd(4))[0]; return pickle.loads(s._rd(n))
    def _rd(s,n):
        b=bytearray()
        while len(b)<n:
            d=s.c.recv(n-len(b))
            if not d: raise ConnectionError('remote policy closed the connection')
            b+=d
        return bytes(b)
    def plan(s,o1,o0,f=None,pre_a=None,ref=None):
        if s.ep!=ep: _i=s._io(dict(reset=True,task=desc)); s.ep=ep; s.n=0; s.rt=_i.get('rt', getattr(s,'rt',None)); assert not A.rck or (_i.get('ck'),_i.get('where'))==tuple(A.rck.split('@')),('wrong TurboVLA server',_i)
        # --lab_camfx 1 (non-privileged teacher control, 2026-11-24): the labelling teacher sees the same camera-degraded frames as the student
        fx_=(lambda x:camfx(x.float())) if (getattr(s,'fx',False)) else (lambda x:x)
        img={k:(fx_(o1[k])[0].permute(1,2,0).numpy()*255).round().clip(0,255).astype(np.uint8) for k in ('observation.images.image','observation.images.image2')}
        if A.pace and s.req and s.req[0]==ep: time.sleep(max(0.0,0.05*(t-s.req[1])-(time.time()-s.req[2])))
        _gap=1e3*(time.time()-s.req[2]) if s.req and s.req[0]==ep else None; s.req=(ep,t,time.time())
        r=s._io(dict(images=img,state=o1['observation.state'][0].numpy().astype(np.float32),task=desc,key=[A.seed*1000003+ep,s.n])); _rt=1e3*(time.time()-s.req[2]); s.n+=1
        s.prof.append(dict(ep=ep,step=t,gap_ms=_gap,dec_ms=float(r['ms']),prep=r.get('prep'),net=r.get('net'),post=r.get('post'),rtt_ms=_rt,raw_crc=zlib.crc32(img['observation.images.image2'].tobytes(),zlib.crc32(img['observation.images.image'].tobytes())),chunk_crc=zlib.crc32(np.asarray(r['chunk'],np.float32).tobytes()),where=r.get('where')))
        # --dauto with a remote policy (Q-Pi9 hardware-in-the-loop baselines): the server reports its compute time in 'ms'
        s.last_ms=float(r.get('ms',0.0)); a=np.asarray(r['chunk'],dtype=np.float32); s.H=len(a); return a
    def vel(s,o1,xs,ts,seed):
        # --vrec: velocity-level query (baselines/pi05_vel.py); returns the reply dict (chunk, a, v)
        if s.ep!=ep: s._io(dict(reset=True,task=desc)); s.ep=ep
        img={k:(o1[k][0].permute(1,2,0).numpy()*255).round().clip(0,255).astype(np.uint8) for k in ('observation.images.image','observation.images.image2')}
        return s._io(dict(vel=True,images=img,state=o1['observation.state'][0].numpy().astype(np.float32),task=desc,xs=xs.astype(np.float32),ts=ts.astype(np.float32),seed=int(seed)))
P={'remote':RemoteP,'replay':ReplayP,'global':GlobalP,'sp':SpP,'smolvla':SmolP,'pi':PiP}[A.policy]()
if A.policy=='sp':  # E-0043: the same per-decision record as the other arms: checksums of pictures, state and chunk
    P.prof=[]; _pl0=P.plan
    def _pl1(o1,o0,*a_,**k_):
        _t=time.time(); r_=_pl0(o1,o0,*a_,**k_); _b=lambda o:b''.join((o[k][0]*255).round().byte().numpy().tobytes() for k in ('observation.images.image','observation.images.image2'))
        P.prof.append(dict(ep=ep,step=t,dec_ms=1e3*(time.time()-_t),raw_crc=zlib.crc32(_b(o1)),prev_crc=zlib.crc32(_b(o0)),st_crc=zlib.crc32(o1['observation.state'][0].numpy().tobytes()+o0['observation.state'][0].numpy().tobytes()),chunk_crc=zlib.crc32(np.asarray(r_,np.float32).tobytes()),where='gpu')); return r_
    P.plan=_pl1
# XSWAP_STEP=K (P-REDIRECT, 2026-12-02; with --xinst, --policy sp): at env step K of every episode the student's instruction is switched to
# the OTHER object of the A/B pair (A <-> B); the scene, history, noise and controller are untouched. Tests whether later replans read the name.
XSWAP=int(os.environ.get('XSWAP_STEP','0')); XSW_TXT=None
FACT=os.environ.get('FACT_MODE',''); FACTN=[0,0]
if FACT: assert FACT in ('bcall','speedctl','bcall_pre') and A.expert and not A.takeover, 'FACT_MODE needs --expert 1 (heading source) without --takeover'
if XSWAP:
    assert A.xinst and A.policy=='sp'; import open_clip as _oc
    _tgt=env.call('task_description')[0].split('pick up the ')[1].split(' and place')[0]
    _newname=(XB.rsplit('_',1)[0].replace('_',' ') if XIN=='A' else _tgt)
    _d2='pick up the '+_newname+' and place it in the basket'
    with torch.no_grad(): XSW_TXT=torch.nn.functional.normalize(P.m.encode_text(_oc.get_tokenizer('RN50')([_d2]).to(dev)).float(),dim=-1)
    XSW_TXT0=P.txt.clone(); print('XSWAP at step',XSWAP,'->',_d2,flush=True)
DSIG=np.load(A.dart).astype(np.float64) if A.dart else None
# camera effects (--pblur / --pnoise / --pbright) also reach a remote baseline policy, so baselines and ours see the same degraded frames
# (2026-11-25 fair camera-robustness comparison); the labelling teacher (LAB) keeps its own --lab_camfx switch
if A.policy=='remote' and (A.pblur>0 or A.pnoise>0 or A.pbright!=1.0): P.fx=True
# --label_rport PORT (D1, DAgger): with --rec, a teacher served on PORT (e.g. pi0.5) labels every recorded step with its action chunk.
# The labels are saved as 'lbl' in the --rec file; they never act, so the rollout is the student's own.
LAB=None
class ExpertP:
    # --expert 1 (P-REF, Codex round 9-10, 2026-12-01; LIBERO-Object; TRAINING-TIME ONLY): a privileged-state controller standing in for the
    # labelling teacher (use with --takeover 0,0). It reads simulator poses of the NAMED object (XB under --xinst *,B, else the task target) and
    # of the basket, and runs approach -> descend -> close -> lift -> carry -> release with proportional OSC deltas (1 unit = 5 cm per step).
    H=16
    def __init__(s): s.ep=None
    def plan(s,o1,o0,f=None,pre_a=None,ref=None):
        if s.ep!=ep:
            s.ep=ep; s.ph=0; s.k=0; s.z0=None; s.dz=0.0; s.zh=[]; s.tries=0; s.gh=[]
            if hasattr(s,'ob0'): del s.ob0
            if hasattr(s,'pre'): del s.pre
        nm=XB if (A.xinst and XIN=='B') else name
        ob=np.asarray(R.sim.data.body_xpos[R.obj_body_id[nm]],dtype=np.float64); bk=[k for k in R.obj_body_id if k.startswith('basket')]
        bs=np.asarray(R.sim.data.body_xpos[R.obj_body_id[bk[0]]],dtype=np.float64) if bk else ob
        h=np.asarray(R.sim.data.site_xpos[R.robots[0].eef_site_id],dtype=np.float64)
        if s.z0 is None:
            # object geometry (world frame) from the MuJoCo geom AABBs of the named body: bottom / top height and the horizontal short axis
            m_=R.sim.model._model if hasattr(R.sim.model,'_model') else R.sim.model; d_=R.sim.data
            b_=R.obj_body_id[nm]; P_=[]
            for gi in range(m_.ngeom):
                if m_.geom_bodyid[gi]!=b_ or m_.geom_contype[gi]==0 and m_.geom_conaffinity[gi]==0: continue
                c_,hs_=m_.geom_aabb[gi][:3],m_.geom_aabb[gi][3:]; Xm=np.asarray(d_.geom_xmat[gi]).reshape(3,3); xp=np.asarray(d_.geom_xpos[gi])
                for sx in (-1,1):
                    for sy in (-1,1):
                        for sz in (-1,1): P_.append(xp+Xm@(c_+hs_*np.array([sx,sy,sz])))
            P_=np.array(P_) if P_ else np.array([ob,ob]); s.zb,s.zt=float(P_[:,2].min()),float(P_[:,2].max())
            xy=P_[:,:2]-P_[:,:2].mean(0); w_,V_=np.linalg.eigh(xy.T@xy); s.short=V_[:,0]  # horizontal short axis
            s.cxy=P_[:,:2].mean(0); s.z0=float(ob[2]); _hh=s.zt-s.zb; s.gz=(s.zt-0.03) if _hh>0.10 else max(s.zb+0.5*_hh-0.004,0.003)  # tall: near the top (neck); else mid-height
        # gripper yaw: align the finger closing axis (eef y) with the object's short horizontal axis (mod pi)
        Xe=np.asarray(R.sim.data.site_xmat[R.robots[0].eef_site_id]).reshape(3,3); cl=Xe[:2,int(os.environ.get("EXP_AX","0"))]/max(np.linalg.norm(Xe[:2,int(os.environ.get("EXP_AX","0"))]),1e-6)
        yaw_err=np.arctan2(cl[0]*s.short[1]-cl[1]*s.short[0],cl@s.short); yaw_err=(yaw_err+np.pi/2)%np.pi-np.pi/2
        g=-1.0; tg=h.copy()
        cxy=ob[:2]+(s.cxy-s.ob0) if hasattr(s,'ob0') else s.cxy
        if not hasattr(s,'ob0'): s.ob0=ob[:2].copy()
        ST=getattr(s,'ST',None)
        if ST is None and os.environ.get('EXP_STYLE'): s.ST=ST=json.load(open(os.environ['EXP_STYLE']))
        sty=(ST or {}).get(nm)
        if sty:  # P-REF amendment (Codex round 11): grasp point / height / approach angle matched to BCall on the development block
            cxy=ob[:2]+np.array([sty['dx'],sty['dy']]); gz_s=max(float(ob[2])+sty['dz'],0.003)
            if not hasattr(s,'pre'):
                _dv=h[:2]-cxy; _dv=_dv/max(np.linalg.norm(_dv),1e-6); s.pre=_dv*np.tan(np.radians(sty['ang']))*0.08
        if s.ph==0 and sty: tg=np.r_[cxy+s.pre,gz_s+0.08]; s.ph+= np.linalg.norm(h[:2]-tg[:2])<0.01 and abs(h[2]-tg[2])<0.02 and abs(yaw_err)<0.08
        elif s.ph==0: tg=np.r_[cxy,s.zt+0.08]; s.ph+= np.linalg.norm(h[:2]-cxy)<0.01 and abs(h[2]-tg[2])<0.02 and abs(yaw_err)<0.08
        if s.ph==1:  # descend until the target height or until the hand stops going down (contact / joint limit)
            tg=np.r_[cxy,(gz_s if sty else s.gz)+s.dz]; s.zh.append(float(h[2]))
            if abs(h[2]-tg[2])<0.003 or (len(s.zh)>15 and s.zh[-15]-s.zh[-1]<0.0005): s.ph=2; s.k=0; s.zh=[]
        if s.ph==2:
            tg=h.copy(); g=1.0; s.k+=1
            _fq=R.sim.data.qpos[R.robots[0]._ref_gripper_joint_pos_indexes]; s.gh=getattr(s,'gh',[])+[float(_fq[0]-_fq[1])]
            if s.k>=(5 if sty else 8) and (len(s.gh)>=3 and s.gh[-3]-s.gh[-1]<0.0005 or s.k>=40):  # wait until the fingers have stopped closing
                if s.gh[-1]<0.004 and s.tries<2: s.ph=0; s.dz-=0.008; s.tries+=1; g=-1.0  # closed on nothing: reopen, retry lower
                else: s.ph=3
                s.gh=[]
        if s.ph in (3,4):  # lost the object while lifting / carrying (fingers fully closed): go back and regrasp
            _fq=R.sim.data.qpos[R.robots[0]._ref_gripper_joint_pos_indexes]
            if (_fq[0]-_fq[1])<0.002 and s.tries<3: s.ph=0; s.tries+=1; s.ob0=ob[:2].copy(); s.cxy=ob[:2].copy()
        if s.ph==3: tg=np.r_[h[:2],s.zt+0.15]; g=1.0; s.ph+= abs(h[2]-tg[2])<0.02
        if s.ph==4: tg=np.r_[bs[:2],s.zt+0.15]; g=1.0; s.ph+= np.linalg.norm(h[:2]-bs[:2])<0.015
        if s.ph>=5: tg=np.r_[bs[:2],s.zt+0.10]; g=-1.0 if abs(h[2]-tg[2])<0.02 or s.ph>5 else 1.0; s.ph=6 if g<0 else 5
        _vm=(float(os.environ.get("EXP_V0","1.0")) if sty else 1.0) if s.ph==0 else (0.35 if (s.zt-s.zb)<0.03 and s.ph>=3 else 0.6)  # speed cap per phase: slow lift / carry so held objects do not slip
        a=np.zeros(7,np.float32); a[:3]=np.clip((tg-h)/0.02,-_vm,_vm); a[6]=g
        if sty and s.ph==1: _d=(tg-h)/0.02; a[:3]=_d/max(np.abs(_d).max()/_vm,1.0)  # straight-line descent from the pre-grasp point (keeps the approach angle)
        if s.ph<=1: a[5]=np.clip(yaw_err/0.3,-1,1)  # rotate about world z while approaching / descending
        if os.environ.get('EXPDBG') and t%10==0: print('EXP',t,s.ph,'yaw_err %.3f'%yaw_err,'h',np.round(h,3),'tg',np.round(tg,3),'zb/zt %.3f/%.3f gz %.3f'%(s.zb,s.zt,s.gz),flush=True)
        return np.tile(a,(s.H,1))
if A.expert: LAB=ExpertP()
if A.label_rport:
    _rp=A.rport; A.rport=A.label_rport; LAB=RemoteP(); A.rport=_rp; LAB.fx=bool(A.lab_camfx)
    if A.vrec: _nm=LAB._io(dict(norm=True)); VMU,VSD=np.asarray(_nm['mean'],np.float32),np.asarray(_nm['std'],np.float32)
def _free(n_):  # object with a free joint (qpos address is a range); articulated fixtures (drawers, knobs) have a scalar address
    try: return isinstance(R.sim.model.get_joint_qpos_addr(R.get_object(n_).joints[-1]),tuple) and n_ in R.obj_body_id
    except Exception: return False
_c=[n_ for n_ in R.obj_of_interest if _free(n_)] or ([n_ for n_ in R.objects_dict if _free(n_)] if A.v==0 else [])  # still runs on tasks whose target is a fixture (LIBERO-Goal drawer / stove): track any free object; t_lift / dmin then refer to it
# --move_obj SUBSTR (T1b, moving destination): the belt moves the first free object whose name contains SUBSTR (e.g. plate) instead
# of the bowl, for the whole episode; the bowl starts still. The release / lift logic below is skipped for it.
if A.move_obj: _c=[n_ for n_ in R.objects_dict if A.move_obj in n_ and _free(n_)] or _c
name=_c[0]; jn=R.get_object(name).joints[-1]; qa=R.sim.model.get_joint_qpos_addr(jn)[0]; va=R.sim.model.get_joint_qvel_addr(jn)[0]; bid=R.obj_body_id[name]
MFAM='M1' if A.m1 else 'M2' if A.m2 else None  # E-0038
if MFAM:
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import mfam as MF
    RNM=R.obj_of_interest[1]; _rj=R.get_object(RNM).joints[-1]; RQA=R.sim.model.get_joint_qpos_addr(_rj)[0]; RVA=R.sim.model.get_joint_qvel_addr(_rj)[0]; RBID=R.obj_body_id[RNM]
    MC=MF.Contacts(R,name,RNM); MSUC=None if A.stage else MF.Success(R,w,MFAM,name,RNM,qa,A.m_hold,A.m_lift,MC)
    if A.stage: assert A.m1; import recv58_p8 as RV; MSUC=RV.StayP(R,w,name,RNM,A.m_hold,A.m_lift,MC,W=A.stay,after=A.after) if A.stay else RV.Rest(R,w,name,RNM,A.m_hold,A.m_lift,MC); MSUC.start_cap=1200; MSUC.cams=('agentview','sideview') if A.e41_frames else ()
    MRNG=(-A.amp/100,A.amp/100)
    if A.m1 and A.m1_ranges:
        _rg=json.load(open(A.m1_ranges))['tasks'][str(A.task)]
        if A.stage: M1R={p_['init']:(p_['lo'],p_['hi']) for p_ in _rg['per_init']}
        else: MRNG=(_rg['lo'],_rg['hi'])
    M2R={p_['init']:(p_['lo'],p_['hi']) for p_ in json.load(open(A.m2_ranges))['tasks'][str(A.task)]['per_init']} if A.m2 and A.m2_ranges else None  # per-init belt range
if A.probe: exec(open(os.environ.get('PROBE','/NAS/SJ/POSTECH/dl_imp/project/rt_gate/track_gain.py')).read())
noop_safe=np.zeros((1,7)); noop_safe[0,6]=-1.0; clear=[]; DD=[]
FF_GAIN=0.0127  # measured: OSC moves the hand 0.0127 m per step per unit of action (steady state, linear 0.05-0.2)
PROF['t_ready']=time.time(); dt=R.control_timestep; rows=[]; t0=time.time(); w.init_state_id=A.init0
STG=dict(n=0,g=-1.0); FP=[]; RL=dict(img=[],st=[],a0=[],act=[],ep=[],t=[]); REC=dict(F=[],st=[],act=[],ep=[]); FR=[]; vset=[float(x) for x in A.vset.split(',')] if A.vset else None
CAMTH=[]; DDF=json.load(open(A.dd_file))['ms'] if A.dd_file else None
for ep in range(A.eps):
    if A.m_inits and str(A.init0+ep) not in A.m_inits.split(','): continue
    R._e41=None  # E-0041: no servo during the reset
    if A.stage: MRNG=M1R[A.init0+ep]; assert MRNG[1]-MRNG[0]>=0.05; MSUC.reset(None)
    if MFAM and M2R:  # E-0038 M2: belt range of this (task, init); a unit with < 5 cm is dropped for every arm and condition
        MRNG=M2R[A.init0+ep]
        if MRNG[1]-MRNG[0]<0.05: print('DROPPED unit: task',A.task,'init',A.init0+ep,MRNG,flush=True); continue
    # --noise_seed K (2026-11-27): shift only the torch stream (our head's flow noise); the scene, belt and numpy streams stay as for K = 0
    torch.manual_seed(A.seed+ep+1000003*A.noise_seed); np.random.seed(A.seed+ep)
    br=np.random.RandomState(A.seed+ep+7777); v=float(br.choice(vset)) if vset else A.v
    RAW=[]; OCL=False; RT=dict(n=0,closed=0,empty=0,open_left=0)  # --retry state  # --oclose latch: set once a close is accepted inside the grasp window
    # reset-index fix (2026-12-02): the vector env auto-resets inside a terminal step (SAME_STEP), which advanced LiberoEnv.init_state_id an
    # extra time after every terminated / truncated episode, so episode k used init state init0 + k + (#earlier env-terminated episodes) and
    # arms with different success histories drifted apart. Pin episode k to init state init0 + k (RESET_DRIFT=1 restores the old behaviour).
    if not os.environ.get('RESET_DRIFT'): w.init_state_id=A.init0+ep
    _tr=time.time(); obs,_=env.reset(seed=[(A.seed if A.reset_seed is None else A.reset_seed)+ep]); PROF['reset']+=time.time()-_tr; NEED31[0]=True; _lzc.clear(); _lz_install(); z0=R.sim.data.qpos[qa+2]; start=R.sim.data.qpos[qa+A.axis]; sign=(1 if ep%2==0 else -1) if A.belt=='tri' else int(br.choice([-1,1])); off=0.0; held=False; TR=[]; TR2=[]
    if A.armnom:
        # E-0024 matched-pair control: overwrite only the arm joints with the canonical home pose (objects untouched), then re-render.
        _aq=np.asarray(R.robots[0]._ref_joint_pos_indexes); _av=np.asarray(R.robots[0]._ref_joint_vel_indexes); _home=np.asarray(R.robots[0].init_qpos,dtype=float)
        R.sim.data.qpos[_aq]=_home[:len(_aq)]; R.sim.data.qvel[_av]=0.0; R.sim.forward()
        _o=w._format_raw_obs(R._get_observations(force_update=True))
        obs['pixels']={k:v[None] for k,v in _o['pixels'].items()}; obs['robot_state']={g:{k:np.asarray(v)[None] for k,v in d.items()} for g,d in _o['robot_state'].items()}
    if A.campose:
        # viewpoint perturbation: mujoco quats are (w, x, y, z); a camera looks along -z of its frame
        _ths,_dzs=A.campose.split(','); _dz=float(_dzs)
        _th=float(br.uniform(-float(_ths[4:]),float(_ths[4:]))) if _ths.startswith('rand') else float(_ths); CAMTH.append(_th); _th=np.deg2rad(_th); _cid=R.sim.model.camera_name2id('agentview')
        _p=R.sim.model.cam_pos[_cid].copy(); _w,_x,_y,_z=R.sim.model.cam_quat[_cid]
        _M=np.array([[1-2*(_y*_y+_z*_z),2*(_x*_y-_z*_w),2*(_x*_z+_y*_w)],[2*(_x*_y+_z*_w),1-2*(_x*_x+_z*_z),2*(_y*_z-_x*_w)],[2*(_x*_z-_y*_w),2*(_y*_z+_x*_w),1-2*(_x*_x+_y*_y)]])
        _f=-_M[:,2]; _L=_p+((z0-_p[2])/_f[2])*_f; _Rz=np.array([[np.cos(_th),-np.sin(_th),0],[np.sin(_th),np.cos(_th),0],[0,0,1]])
        _p2=_L+_Rz@(_p-_L); _p2[2]+=_dz; _M2=_Rz@_M
        if os.environ.get('DUMPCAM'): print('CAMDUMP',_M.tolist(),_L.tolist(),float(z0),flush=True)
        _qw=np.sqrt(max(1e-12,1+_M2[0,0]+_M2[1,1]+_M2[2,2]))/2; _q=np.array([_qw,(_M2[2,1]-_M2[1,2])/(4*_qw),(_M2[0,2]-_M2[2,0])/(4*_qw),(_M2[1,0]-_M2[0,1])/(4*_qw)])
        CAM0=(_cid,_p.copy(),R.sim.model.cam_quat[_cid].copy()); CAM1=(_cid,_p2.copy(),_q/np.linalg.norm(_q))
        R.sim.model.cam_pos[_cid]=_p2; R.sim.model.cam_quat[_cid]=_q/np.linalg.norm(_q); R.sim.forward()
        obs,*_=env.step(np.array([[0,0,0,0,0,0,-1.0]],dtype=np.float32))
    if getattr(P,'C',None) is not None and isinstance(P.C,dict) and P.C.get('camframe'):
        # oracle camera-frame head (merged camera card): the true camera rotation of this episode (identity without --campose)
        assert A.suite=='libero_10', 'camera look-at table is for LIBERO-10'
        CAMF['R']=CF.rz(CAMTH[-1] if A.campose else 0.0); CAMF['L']=P.C['lookat'][A.task]
    ROLEZ0[0]=float(R.sim.data.body_xpos[bid][2]); ROLERUN[0]=0; DID.clear(); TG.clear(); _cfg_=DFF.get('cfg'); DFF.clear(); DFF.update({'cfg':_cfg_} if _cfg_ else {})  # P-ROLE lift reference
    XL=dict(first=None,run={},z0={})
    if A.xinst and XSW=='1':  # P-XINST layout swap of the target and B
        _jb=R.sim.model.get_joint_qpos_addr(R.get_object(XB).joints[-1])[0]
        _a=R.sim.data.qpos[qa:qa+2].copy(); _b=R.sim.data.qpos[_jb:_jb+2].copy(); R.sim.data.qpos[qa:qa+2]=_b; R.sim.data.qpos[_jb:_jb+2]=_a
        R.sim.data.qvel[va:va+6]=0; R.sim.forward()
        _ro=w._format_raw_obs(R._get_observations(force_update=True))
        obs['pixels']={k:v[None] for k,v in _ro['pixels'].items()}; obs['robot_state']={g:{k:np.asarray(v)[None] for k,v in d.items()} for g,d in _ro['robot_state'].items()}
    if A.xinst: XL['z0']={n_:float(R.sim.data.body_xpos[R.obj_body_id[n_]][2]) for n_ in R.obj_body_id if not n_.startswith('basket')}
    if A.seldump:
        # --seldump OUT (P-SEL, Codex round 14, 2026-12-01): at reset (after any --xinst layout swap) save the deployed agentview feature map
        # (49 x 64, the head's input) and, per free object, its 7 x 7 instance-mask fraction from a MuJoCo segmentation render; the episode ends.
        _rgb=R.sim.render(width=256,height=256,camera_name='agentview')
        _ctx=R.sim._render_context_offscreen; _cid=R.sim.model.camera_name2id('agentview'); _ctx.render(256,256,camera_id=_cid,segmentation=True)
        _px=np.empty((256,256,3),dtype=np.uint8); mujoco.mjr_readPixels(rgb=_px,depth=None,viewport=mujoco.MjrRect(0,0,256,256),con=_ctx.con)
        _si=_px[...,0].astype(np.int64)+_px[...,1].astype(np.int64)*256+_px[...,2].astype(np.int64)*65536; _si[_si>=_ctx.scn.ngeom+1]=0
        _lut=np.full((_ctx.scn.ngeom+1,2),-1,dtype=np.int64)
        for _i in range(_ctx.scn.ngeom):
            _g=_ctx.scn.geoms[_i]
            if _g.segid!=-1: _lut[_g.segid+1,0]=_g.objtype; _lut[_g.segid+1,1]=_g.objid
        _seg=_lut[_si]  # same orientation as R.sim.render's rgb (both raw mjr_readPixels)
        _o1=pre(preprocess_observation(obs)); _pim=(_o1['observation.images.image'][0].permute(1,2,0).cpu().numpy()*255).round()
        _cands2={'id':_rgb,'ud':_rgb[::-1],'lr':_rgb[:,::-1],'both':_rgb[::-1,::-1]}  # orientation of the image the encoder actually sees
        _tf2=min(_cands2,key=lambda k_:float(np.abs(_cands2[k_].astype(np.float32)-_pim[:256,:256]).mean()) if _pim.shape[:2]==(256,256) else 0.0)
        _ob=np.asarray(obs['pixels']['image'][0]); _cands={'id':_rgb,'ud':_rgb[::-1],'lr':_rgb[:,::-1],'both':_rgb[::-1,::-1]}
        _tf=min(_cands,key=lambda k_:float(np.abs(_cands[k_].astype(np.float32)-_ob.astype(np.float32)).mean()))
        _tfn={'id':lambda x:x,'ud':lambda x:x[::-1],'lr':lambda x:x[:,::-1],'both':lambda x:x[::-1,::-1]}[_tf]
        _sg={'id':lambda x:x,'ud':lambda x:x[::-1],'lr':lambda x:x[:,::-1],'both':lambda x:x[::-1,::-1]}[_tf2](_seg); _gid=_sg[...,1]; _gt=_sg[...,0]; _m_=R.sim.model._model if hasattr(R.sim.model,'_model') else R.sim.model
        _yy,_xx=np.mgrid[0:256,0:256]; _cell=(_yy*7//256)*7+(_xx*7//256); _M={}; _LBL=None
        for _n in R.obj_body_id:
            if _n.startswith('basket') or not _free(_n): continue
            _b=R.obj_body_id[_n]; _hit=(_gt==int(mujoco.mjtObj.mjOBJ_GEOM))&(_gid>=0)
            _hit&=np.isin(_gid,np.where(_m_.geom_bodyid==_b)[0])
            _M[_n]=np.bincount(_cell[_hit],minlength=49).astype(np.float32)/max(1,(256//7)**2)
            _LBL=_LBL if '_LBL' in dir() and _LBL is not None else np.full((256,256),-1,np.int8); _LBL[_hit]=len(_M)-1  # full-res object index map (P-ID grid study)
        _Fall=P.feat(_o1); _F=_Fall[0,0].reshape(49,-1).cpu().numpy(); _Fboth=_Fall[0].reshape(2,49,-1).cpu().numpy(); _st=_o1['observation.state'].reshape(-1).cpu().numpy()  # P-USE: both views + state for head replays
        with torch.no_grad():  # P-ID: the full-channel trunk map before the PCA-64 projection (same frame), for the identity-loss study
            _h=P.trunk(P.prep(camfx(_o1['observation.images.image'].float()))).float(); _Ffull=_h.permute(0,2,3,1).reshape(49,-1).cpu().numpy().astype(np.float16)
        _out=A.seldump.replace('.npz',f'_ep{ep}.npz'); np.savez(_out,F=_F,names=np.array(list(_M)),masks=np.stack([_M[k] for k in _M]),A=name,B=(XB or ''),swap=(XSW if A.xinst else '0'),tf=_tf,tf_enc=_tf2,pim_shape=np.array(_pim.shape),Ffull=_Ffull,rgb=_pim.astype(np.uint8),lbl=_LBL,Fboth=_Fboth,state=_st,desc=desc,rgb2=(_o1['observation.images.image2'][0].permute(1,2,0).cpu().numpy()*255).round().astype(np.uint8),pos=np.array([R.sim.data.body_xpos[R.obj_body_id[k]][:3] for k in _M]),err=float(np.abs(_cands[_tf].astype(np.float32)-_ob.astype(np.float32)).mean()))
        acts=maxs
    SW=None
    if A.swappos:
        # --swappos 1 (P-SWAP, 2026-11-28): right after reset, exchange the xy positions of the target and one other free object (seeded choice),
        # then re-render without a sim step, so object identity is decoupled from position (the LIBERO-PRO 'swap' perturbation, in our harness)
        _sr=np.random.default_rng(A.seed*1000+ep+29); _oth=[n_ for n_ in R.objects_dict if n_!=name and _free(n_)]
        if _oth:
            _o=_oth[int(_sr.integers(len(_oth)))]; _ja=R.sim.model.get_joint_qpos_addr(R.get_object(_o).joints[-1])[0]
            _a=R.sim.data.qpos[qa:qa+2].copy(); _b=R.sim.data.qpos[_ja:_ja+2].copy(); R.sim.data.qpos[qa:qa+2]=_b; R.sim.data.qpos[_ja:_ja+2]=_a
            R.sim.data.qvel[va:va+6]=0; R.sim.forward()
            _ro=w._format_raw_obs(R._get_observations(force_update=True))
            obs['pixels']={k:v[None] for k,v in _ro['pixels'].items()}; obs['robot_state']={g:{k:np.asarray(v)[None] for k,v in d.items()} for g,d in _ro['robot_state'].items()}
            SW=dict(other=_o,p_target=[float(x) for x in _a],p_other=[float(x) for x in _b])
            SW['ja']=int(_ja)
            if A.cf_probe:
                sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/rt_gate'); from cf_query import cf_obs,restore
                _rs=_site=None; _h0=R.sim.data.site_xpos[R.robots[0].eef_site_id['right'] if isinstance(R.robots[0].eef_site_id,dict) else R.robots[0].eef_site_id].copy()
                _ob,_res,_s0=cf_obs(R,w,qa,_ja,_a,_b); _h1=R.sim.data.site_xpos[R.robots[0].eef_site_id['right'] if isinstance(R.robots[0].eef_site_id,dict) else R.robots[0].eef_site_id].copy(); restore(R,_s0)
                _h2=R.sim.data.site_xpos[R.robots[0].eef_site_id['right'] if isinstance(R.robots[0].eef_site_id,dict) else R.robots[0].eef_site_id].copy()
                np.savez(f'{A.cf_probe}_ep{ep}.npz',real=obs['pixels']['image'][0],cf=_ob['pixels']['image'][0],real_w=obs['pixels']['image2'][0],cf_w=_ob['pixels']['image2'][0],res=_res,h0=_h0,h1=_h1,h2=_h2,pt=_b,po=_a)
    IP=None
    if A.initpos:
        # --initpos CM (P-PRO, LIBERO-PRO-style position perturbation, 2026-11-27): right after reset, move the target CM cm in the first of
        # 8 compass directions (seeded order) that keeps it >= 8 cm from every other object centre, and re-render the observation without a
        # sim step, so with no valid direction (or CM = 0) the episode is identical to an unperturbed run
        _ir=np.random.default_rng(A.seed*1000+ep+17); _cm=(float(_ir.uniform(0,float(A.initpos[4:]))) if A.initpos.startswith('rand') else float(A.initpos))/100; _p0=R.sim.data.body_xpos[bid][:2].copy(); _u=None
        _oth=[R.sim.data.body_xpos[b_][:2].copy() for k_,b_ in R.obj_body_id.items() if k_!=name]
        for _th in _ir.permutation(8)*np.pi/4:
            _c=np.array([np.cos(_th),np.sin(_th)])
            if all(np.linalg.norm(_p0+_cm*_c-q_)>=0.08 for q_ in _oth): _u=_c; break
        # --initpos randX (P-LR collection): the shift is drawn per episode, CM ~ U[0, X] (a fixed CM draws nothing here, so its direction stream is unchanged)
        IP=dict(p0=[float(x) for x in _p0],u=None if _u is None else [float(_u[0]),float(_u[1])],cm=_cm*100)
        if _u is not None and _cm>0:
            R.sim.data.qpos[qa:qa+2]+=_cm*_u; R.sim.data.qvel[va:va+6]=0; R.sim.forward()
            _o=w._format_raw_obs(R._get_observations(force_update=True))
            obs['pixels']={k:v[None] for k,v in _o['pixels'].items()}; obs['robot_state']={g:{k:np.asarray(v)[None] for k,v in d.items()} for g,d in _o['robot_state'].items()}
        IP['p1']=[float(x) for x in R.sim.data.body_xpos[bid][:2]]

    OZ0={k_:float(R.sim.data.body_xpos[b_][2]) for k_,b_ in R.obj_body_id.items()}; OZ={}; FCL=None
    lo,hi=-A.amp/100,A.amp/100
    if A.safe and v>0:  # --safe: shrink the belt range so the target never hits another object (dry run, then restore)
        s0=R.sim.get_state().flatten().copy(); others={k:b for k,b in R.obj_body_id.items() if k!=name}; ref={k:R.sim.data.body_xpos[b].copy() for k,b in others.items()}
        lim=[]
        for sg in (1,-1):
            R.sim.set_state_from_flattened(s0); R.sim.forward(); w0=start; L=A.amp/100
            for k in range(1,int(A.amp/0.25)+1):
                R.sim.data.qpos[qa+A.axis]=start+sg*k*0.0025; R.sim.data.qvel[va+A.axis]=0; R.sim.forward(); env.step(noop_safe)
                moved=max(np.linalg.norm(R.sim.data.body_xpos[b]-ref[o_]) for o_,b in others.items()); rose=R.sim.data.qpos[qa+2]-z0
                if moved>0.003 or rose>0.005: L=max((k-3)*0.0025,0.0); break
            lim.append(L)
        hi,lo=lim[0],-lim[1]; R.sim.set_state_from_flattened(s0); R.sim.forward(); clear.append((hi,lo))
    # TK (--takeover): step at which the teacher took control, None = never
    TGP={}
    CFN=[]
    if A.cf_teacher or A.cf_label: sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/rt_gate'); from cf_query import cf_obs,restore
    def _cf_far(R_,bid_,cm):
        if cm<=0: return True
        _s=R_.robots[0].eef_site_id; _s=_s['right'] if isinstance(_s,dict) else _s
        return float(np.linalg.norm(R_.sim.data.site_xpos[_s][:2]-R_.sim.data.body_xpos[bid_][:2]))>cm/100
    STG['n']=0; STG['g']=-1.0
    prev=obs; plan=None; t_plan=0; pend=None; nxt=0; t=0; acts=0; ok=False; t_ok=None; t_lift=None; grip=-1.0; ninf=0; holds=0; dmin=9.0; TK=None; t_obs=0; AGE=[]
    done=False; FC={}; OB={}; PL=[]; DD.clear()
    JP=dict(t=None,tinfo=None,closed=False,u=None); JRNG=np.random.default_rng(A.seed*1000+ep+13)
    # --dd_mix p (Q-Pi14, 2026-11-27): with --dauto 1, each decision's delay is 2 steps with probability p, else 1 (seeded), instead of the measured compute time
    DMR=np.random.default_rng(A.seed*1000+ep+19)
    # ---- E-0033 state ----
    E33=dict(arr=[],tpos=[],rpos=[],fired=None,t_ev=None,close_t=None,sw_t=None,sw_obj=None,ok_new=False,zmax=0.0,drmin=9.0)
    ER=np.random.RandomState(A.seed*1000+ep+3303); E33['ev_off']=int(ER.randint(5,41)); E33['f2_cm']=0.0; E33['f2_u']=None
    if A.f2: _lo,_hi=[float(x) for x in A.f2.split(',')]; E33['f2_cm']=float(ER.uniform(_lo,_hi))/100; _th=float(ER.uniform(0,2*np.pi)); E33['f2_u']=np.array([np.cos(_th),np.sin(_th)])
    E33['rsign']=int(ER.choice([-1,1])); E33['roff']=0.0; E33['rheld']=False; E33['t_arr0']=None
    if MFAM:  # E-0038: the E-0033 belts are off; mfam.Belt drives the plate (M1) or the bowl (M2)
        MC.build(); MSUC.reset(float(R.sim.data.body_xpos[bid][2])); MV=v; v=0.0; vr=0.0; A.recbelt=0
        if A.m1 and not A.stage: MF.make_carriage(R,RBID,MC.G['plate'],MC.G['table'])  # M1 plate on a frictionless carriage (also at v = 0, the S0 control)
        if A.stage and A.pas and MV>0:
            _PP=[q for q in json.load(open(A.pas)) if q['task']==A.task and q['init']==A.init0+ep][0]; _ang=_PP['angles'][int(np.random.RandomState(A.seed*1000+ep+5151).randint(len(_PP['angles'])))]
            MB=RV.PassStage(R,MC,name,RNM,MV,MRNG[0],MRNG[1],np.random.RandomState(A.seed*1000+ep+4141),tau=A.tau,ctl=MSUC,wait=_PP['wait'],exit_off=_PP['E'],far_off=_PP['F'],angle=_ang); MSUC.reset(float(R.sim.data.body_xpos[bid][2]),MB); MST=dict(run=0,n=0,steps=0,t=None); MSW=[]
        elif A.stage: MB=RV.Stage(R,MC,name,RNM,MV,MRNG[0],MRNG[1],np.random.RandomState(A.seed*1000+ep+4141),tau=A.tau); MSUC.reset(float(R.sim.data.body_xpos[bid][2]),MB); MST=dict(run=0,n=0,steps=0,t=None); MSW=[]
        else: MB=MF.Belt(R,RQA if A.m1 else qa,RVA if A.m1 else va,A.axis,MV,MRNG[0],MRNG[1],A.tau,dt,np.random.RandomState(A.seed*1000+ep+3838),carriage=bool(A.m1),bid=RBID if A.m1 else bid,C=MC,sub=A.m2_belt=='sub'); MST=dict(run=0,n=0,steps=0,t=None); MSW=[]
        MEV=dict(c_gt=None,c_bp=None,c_gp=None,cl=[],rel=[],rel_off=[],n_po=0,n_pt_pre=0,n_g2=0,n_drive=0,n_susp_g2=0,n_susp_up=0,n_susp_tab=0,n_fast=0,n_launch=0,t_launch=None,launch_pre=False,vmax_pre=0.0,vmax_free=0.0,_bp=None,oth_disp={}); MOTH={k_:R.sim.data.body_xpos[b_][:2].copy() for k_,b_ in R.obj_body_id.items() if k_ not in (name,RNM)}; MTR=[]; _pg=-1.0; MHT=dict(t0=None,off=[]); MGL=[False]
    if A.recbelt: vr=v; v=0.0
    else: vr=0.0
    if A.f4:
        _cand=[k_ for k_ in R.obj_body_id if k_!=name and not k_.startswith('basket') and not k_.startswith('main_table') and k_ not in R.obj_of_interest[1:]]
        E33['sw_obj']=_cand[int(ER.randint(len(_cand)))] if _cand else None
    VRNG=np.random.default_rng(A.seed*1000+ep+11); DRNG=np.random.default_rng(A.seed*1000+ep+7); SELK=[]; HY=dict(dec=0,calls=0,acc=1.0-A.hyb_q,pend=None,hold=False); HYR=np.random.default_rng(A.seed*100+ep)
    if XSWAP: P.txt=XSW_TXT0
    PROF['t_loop0']=time.time(); SH=[]; VD=[]
    while acts<maxs and t<A.wallcap and not done and not (A.stay and t>=1200 and MSUC.ws is None) and not getattr(MSUC,'miss',False):
        if XSWAP and t==XSWAP: P.txt=XSW_TXT
        if A.f4 and E33['sw_t'] is None and E33['t_arr0'] is not None and t>=E33['t_arr0']+E33['ev_off'] and t_lift is None and E33['sw_obj']:
            import open_clip as _oc4
            _d4='pick up the '+E33['sw_obj'].rsplit('_',1)[0].replace('_',' ')+' and place it in the basket'
            with torch.no_grad(): P.txt=torch.nn.functional.normalize(P.m.encode_text(_oc4.get_tokenizer('RN50')([_d4]).to(dev)).float(),dim=-1)
            E33['sw_t']=t; E33['sw_desc']=_d4; print('F4 switch at',t,'->',_d4,flush=True)
        OB[t]=obs; OB.pop(t-A.hgap-A.d-3,None)
        if STG['g']>0 and grip<=0: STG['n']+=1
        STG['g']=grip
        if A.gnd_oracle:
            from train_sp import gnd_map
            from robosuite.utils.camera_utils import get_camera_transform_matrix as _gctm, project_points_from_world_to_camera as _pp
            _rc=_pp(R.sim.data.body_xpos[bid][None].astype(np.float64),_gctm(R.sim,'agentview',256,256),256,256)[0]; TGP[t]=np.array([_rc[0]/256,1-_rc[1]/256],np.float32); TGP.pop(t-A.hgap-A.d-3,None)  # observation history; the policy's older frame is A.hgap steps back
        if A.rec or (A.frames and ep==0):
            oc=pre(preprocess_observation(obs))
            if A.rec:
                if LAB is not None and A.vrec:
                    # P-V2: query points on pi0.5's own forward process toward the STUDENT's action: x_t = t n + (1 - t) a_student, with a_student
                    # the head's clean chunk on this frame mapped to pi0.5's normalised space (env units, then (a - mean) / std) and n ~ N(0, I) in that
                    # space, at t = 1, .75, .5, .25. (Mapping the head's raw path instead puts its noise ~9x outside pi0.5's noise scale on rotation dims.)
                    FC[t]=P.feat(oc); _f1=FC[t]; _f0=FC.get(max(t-A.hgap,0),_f1)
                    _xs,_ss,_ys=P.path(oc,pre(preprocess_observation(OB[max(t-A.hgap,0)])),(_f1,_f0)); _am,_ax=P.amin.numpy(),P.amax.numpy()
                    _az=(((_ys+1)/2*(_ax-_am)+_am)-VMU)/VSD; _tq=1.0-_ss; _n=VRNG.standard_normal((len(_tq),)+_az.shape).astype(np.float32)
                    _xq=_tq[:,None,None]*_n+(1-_tq[:,None,None])*_az[None]
                    _r=LAB.vel(oc,_xq,_tq,A.seed*100000+ep*1000+t); _ch=np.asarray(_r['chunk'],dtype=np.float32)
                    REC.setdefault('xq',[]).append(_xq.astype(np.float32)); REC.setdefault('tq',[]).append(_tq.astype(np.float32)); REC.setdefault('vq',[]).append(np.asarray(_r['v'],np.float32)); REC.setdefault('aq',[]).append(np.asarray(_r['a'],np.float32))
                elif LAB is not None and A.pvlab and A.campose:
                    # P-VP1: re-render the current state from the canonical camera for the teacher only, then restore the perturbed camera
                    _c,_p0,_q0=CAM0; R.sim.model.cam_pos[_c]=_p0; R.sim.model.cam_quat[_c]=_q0; R.sim.forward()
                    _raw=R._get_observations(force_update=True); _o=w._format_raw_obs(_raw)
                    _ob={'pixels':{k:v[None] for k,v in _o['pixels'].items()},'robot_state':{g:{k:np.asarray(v)[None] for k,v in d.items()} for g,d in _o['robot_state'].items()}}
                    _c,_p1,_q1=CAM1; R.sim.model.cam_pos[_c]=_p1; R.sim.model.cam_quat[_c]=_q1; R.sim.forward()
                    _ch=LAB.plan(pre(preprocess_observation(_ob)),None)
                elif LAB is not None and A.cf_label and SW is not None and t_lift is None and grip<0 and _cf_far(R,bid,A.cf_near):
                    _ob_cf,_r_cf,_s_cf=cf_obs(R,w,qa,SW['ja'],SW['p_target'],SW['p_other']); restore(R,_s_cf); CFN.append(_r_cf)
                    _ch=LAB.plan(pre(preprocess_observation({**obs,**_ob_cf})) if (A.cf_near<=0 or _r_cf<=1e-3) else oc,None)
                    if os.environ.get('CFQ_BOTH'): _l2=np.full((16,7),np.nan,np.float32); _c2=np.asarray(LAB.plan(oc,None)[:16],np.float32); _l2[:len(_c2)]=_c2; REC.setdefault('lbl2',[]).append(_l2); REC.setdefault('l2t',[]).append(len(REC['F']))
                elif LAB is not None:
                    _ch=LAB.plan(oc,None)
                if LAB is not None:
                    # a teacher with a shorter chunk (OpenVLA-OFT: 8) is padded with NaN rows; train_t2.py fills them from the label 8 steps later
                    _l=np.full((16,7),np.nan,dtype=np.float32); _c=np.asarray(_ch[:16],dtype=np.float32); _l[:len(_c)]=_c
                    REC.setdefault('lbl',[]).append(_l)
                FC[t]=P.feat(oc); FC.pop(t-A.d-A.hgap-3,None); REC['F'].append((FC[t][0]*P.C['Is']).half().cpu().numpy()); REC['st'].append(oc['observation.state'][0].numpy()); REC['ep'].append(ep); REC.setdefault('tk',[]).append(TK is not None)
                if A.rec_tgt:
                    from robosuite.utils.camera_utils import get_camera_transform_matrix as _gctm, project_points_from_world_to_camera as _pp
                    _hh,_ww=oc['observation.images.image'].shape[-2:]; _rc=_pp(R.sim.data.body_xpos[(R.obj_body_id[XB] if (A.xinst and XIN=='B') else bid)][None].astype(np.float64),_gctm(R.sim,'agentview',_hh,_ww),_hh,_ww)[0]
                    REC.setdefault('tg',[]).append(np.array([_rc[0]/_hh,1-_rc[1]/_ww],np.float32))  # the policy image is the render rotated 180 deg: robosuite's projection gives the row directly, the column mirrored (checked on all objects of a scene)
                    if os.environ.get('GND_DBG') and len(REC['tg'])<=3: np.savez(os.environ['GND_DBG']+f"_{len(REC['tg'])}.npz",img=oc['observation.images.image'][0].cpu().numpy(),tg=REC['tg'][-1],target=name,names=np.array(list(R.obj_body_id)),allp=np.stack([_pp(R.sim.data.body_xpos[b_][None].astype(np.float64),_gctm(R.sim,'agentview',_hh,_ww),_hh,_ww)[0]/np.array([_hh,_ww])*np.array([1,-1])+np.array([0,1]) for b_ in R.obj_body_id.values()]))
                # --rmd D1,D2,.. (response-matching distillation data): before the lift, every --rmd_every steps, displace the target by each
                # delta (cm, belt axis) in a frozen copy of the scene, render it (one gripper-holding no-op step), save our features and the
                # teacher's chunk for it, then restore the exact sim state. 'rix' points at the undisplaced record of the same step.
                if A.rmd and LAB is not None and t_lift is None and not held and t%A.rmd_every==0:
                    s0_=R.sim.get_state().flatten().copy(); b_=float(R.sim.data.qpos[qa+A.axis]); nz_=np.zeros((1,7)); nz_[0,6]=grip
                    for dl_ in [float(x)/100 for x in A.rmd.split(',')]:
                        R.sim.set_state_from_flattened(s0_); R.sim.data.qpos[qa+A.axis]=b_+dl_; R.sim.forward(); o2_,*_=env.step(nz_); oc2_=pre(preprocess_observation(o2_))
                        REC.setdefault('rF',[]).append((P.feat(oc2_)[0]*P.C['Is']).half().cpu().numpy()); REC.setdefault('rlbl',[]).append(np.asarray(LAB.plan(oc2_,None)[:16],dtype=np.float32))
                        REC.setdefault('rix',[]).append(len(REC['st'])-1); REC.setdefault('rd',[]).append(dl_)
                    R.sim.set_state_from_flattened(s0_); R.sim.forward()
            if A.frames and ep==0 and t%A.frames_every==0:
                _fr=(oc['observation.images.image'][0].permute(1,2,0).numpy()*255).astype(np.uint8)
                if A.frames_wrist: _fr=np.concatenate([_fr,(oc['observation.images.image2'][0].permute(1,2,0).numpy()*255).astype(np.uint8)],1)
                FR.append(_fr)
        for _ in range(2):  # twice, so a plan can arrive and the next inference start on the same step
            if pend is None and t>=nxt:
                pa=[]; g=grip
                if A.inpaint and A.mode=='async':  # actions that will execute during the next A.d steps (current plan, else hold)
                    for k in range(A.d):
                        ix=t+k-t_plan
                        if plan is not None and ix<P.H: pa.append(plan[ix][:7]); g=float(plan[ix][6])
                        else: pa.append(np.array([0,0,0,0,0,0,g],dtype=np.float32))
                ref=[plan[t+k-t_plan][:7] for k in range(P.H) if plan is not None and t+k-t_plan<P.H] if A.bid>1 else []  # --bid K: old plan's remaining actions, aligned to this plan
                pend=(t,obs,OB[max(t-A.hgap,0)],pa,ref)
                if A.cf_teacher and SW is not None and t_lift is None and grip<0 and _cf_far(R,bid,A.cf_near):
                    _ob_cf,_r_cf,_s_cf=cf_obs(R,w,qa,SW['ja'],SW['p_target'],SW['p_other']); restore(R,_s_cf); CFN.append(_r_cf)
                    if A.cf_near<=0 or _r_cf<=1e-3: pend=(t,{**obs,**_ob_cf})+pend[2:]
                    else: CFN.append(-1.0)
                if A.dauto:  # --dauto: compute now and let the plan arrive after the time it really took (Pi compute, 50 ms per step)
                    _tp=time.time(); _a1=pre(preprocess_observation(obs)); _a2=pre(preprocess_observation(pend[2])); _tq=time.time(); pl_=P.plan(_a1,_a2); PROF['pre']+=_tq-_tp; PROF['plan']+=time.time()-_tq; dd=max(1,int(np.ceil(DDF[min(len(DDF)-1,int(DMR.random()*len(DDF)))]/50.0))) if DDF is not None else (A.dd_lo+int(DMR.random()<A.dd_mix)) if A.dd_mix>0 else max(1,int(np.ceil(P.last_ms/50.0))); pend=pend+(pl_,dd); DD.append(dd)
            if pend is not None and t==pend[0]+(pend[6] if A.dauto else A.d):
                E33['arr'].append((pend[0],t)); t_obs=pend[0]; E33['t_arr0']=t if E33['t_arr0'] is None else E33['t_arr0']
                # --fresh 1 (mechanism probe): same pause, but the plan sees the observation at its arrival, i.e. zero staleness (impossible on hardware)
                o1=pre(preprocess_observation(obs if A.fresh else pend[1])); o0=pre(preprocess_observation(OB[max(t-A.hgap,0)] if A.fresh else pend[2])); plan=pend[5] if A.dauto else (setattr(P.p,'att_override',gnd_map(np.stack([TGP[pend[0]],TGP[max(pend[0]-A.hgap,0)]]))[None]) if A.gnd_oracle else None, P.plan(o1,o0,(FC[pend[0]],FC[max(pend[0]-A.hgap,0)]) if A.rec else None,pre_a=pend[3] if A.inpaint else None,ref=pend[4]))[1]; ninf+=1
                # --takeover L,O (TILDE-style teacher takeover, arXiv 2610.25376; 2026-11-24): once the student has not lifted by step L, or
                # has not succeeded by step O, the labelling teacher (--label_rport) plans for the rest of the episode. L / O are the 99th
                # percentile of t_lift and the 90th percentile of t_ok of the student's own successful episodes (g141), not hand-tuned.
                if A.takeover and LAB is not None:
                    L_,O_=[int(x) for x in A.takeover.split(',')]
                    if TK is None and ((t_lift is None and t>=L_) or (t>=O_ and not ok)): TK=t
                    if TK is not None: plan=np.asarray(LAB.plan(o1,None),dtype=np.float32)
                if FACT and LAB is not None and plan is not None and (FACT!='bcall_pre' or XL['first'] is None):  # bcall_pre (E-0013): compose only until the first certified lift, then pure BCall
                    # FACT_MODE (E-0012, C-0019's zero-fit invalidator, rloop S5): privileged composition. Planar command of every step =
                    # BCall's own planar speed |xy_B| x the privileged expert's unit heading u_E at this state (target = the NAMED object);
                    # 'bcall': z / rotation / gripper from BCall's chunk; 'speedctl': z / rotation / gripper from ExpertP (same planar).
                    _e=np.asarray(LAB.plan(o1,None),dtype=np.float32)[0]; _n=float(np.linalg.norm(_e[:2])); plan=np.array(plan,dtype=np.float32,copy=True)
                    if _n>1e-6:
                        _r=np.linalg.norm(plan[:,:2],axis=1)
                        if FACT=='bcall_pre': _r=np.minimum(_r,_n)  # E-0013: BCall's speed capped by the expert's distance-proportional planar command (no overshoot / dithering at the target)
                        plan[:,:2]=_r[:,None]*(_e[:2]/_n)[None]
                    if FACT=='speedctl': plan[:,2:]=_e[2:][None]
                    FACTN[0]+=1; FACTN[1]+=int(_n>1e-6)
                if A.sel=='oracle' and LAB is not None and getattr(P,'cands',None) is not None:
                    # oracle selector: candidate nearest to pi0.5's first 5 actions on the frame the student planned from (range-normalised squared distance)
                    L_=np.asarray(LAB.plan(o1,None),dtype=np.float32)[:5]; sc_=(P.amax-P.amin).numpy()+1e-6
                    k_=int(np.argmin((((P.cands[:,:5]-L_[None])/sc_)**2).sum((1,2)))); plan=P.cands[k_]; SELK.append(k_)
                if A.mode=='sync': t_plan=t; nxt=t+A.E
                elif A.from_start:  # --from_start 1: asynchronous, but a late plan is executed from its first action when it arrives (not time-aligned); next plan requested after E actions
                    t_plan=t; nxt=t+max(A.E-(pend[6] if A.dauto else A.d),0)
                else: dcur=pend[6] if A.dauto else A.d; t_plan=pend[0]; nxt=t+max(min(A.E,P.H-dcur),dcur)-dcur  # next plan lands before this one runs out, or back-to-back if it cannot
                if A.ens>=0: PL.append((t_plan,plan)); PL[:]=[q for q in PL if t-q[0]<P.H]  # --ens m: ACT temporal ensembling (Zhao et al. 2023)
                if A.hyb and LAB is not None and HY['pend'] is None:
                    # hybrid decision (see --hyb): ULAP accumulator starts at the local fraction rho and its first decision always calls
                    HY['dec']+=1; rho_=1.0-A.hyb_q
                    if A.hyb=='u': call_=P.u>=A.hyb_tau
                    elif A.hyb=='fixed':
                        if HY['dec']==1: call_=True
                        else:
                            HY['acc']+=rho_; call_=HY['acc']<1.0
                            if not call_: HY['acc']-=1.0
                    else: call_=bool(HYR.random()<A.hyb_q)
                    if call_:
                        HY['calls']+=1; HY['pend']=(t+A.hyb_dr,np.asarray(LAB.plan(pre(preprocess_observation(obs)),None),dtype=np.float32),t)
                        HY['hold']=(A.hyb_exec=='hold')
                        nxt=max(nxt,HY['pend'][0]+A.hyb_e-A.d)
                # --jump: first plan arrival computed from an observation taken after the displacement (information latency)
                if A.jump and JP['t'] is not None and JP['tinfo'] is None and pend[0]>JP['t']: JP['tinfo']=t
                pend=None
        if A.hyb and HY['pend'] is not None and t==HY['pend'][0]:
            # the VLA plan arrives: execute it time-aligned to the frame it saw
            plan=HY['pend'][1]; t_plan=(t if HY['hold'] else HY['pend'][2]); HY['pend']=None; HY['hold']=False
        i=t-t_plan
        cand=[(q[1][t-q[0]],q[0]) for q in PL if 0<=t-q[0]<P.H] if A.ens>=0 else []
        if A.hyb and HY['hold']: act=np.array([0,0,0,0,0,0,grip],dtype=np.float64); holds+=1
        elif cand:  # weights exp(-m*k), k=0 for the oldest prediction, as in ACT
            cand.sort(key=lambda z:z[1]); wts=np.exp(-A.ens*np.arange(len(cand))); act=(np.stack([c[0] for c in cand])*wts[:,None]).sum(0)/wts.sum(); act=act.astype(np.float64); grip=float(act[6]); acts+=1
        elif plan is not None and i<min(P.H,A.E if A.mode=='sync' else P.H): act=plan[i].astype(np.float64); grip=float(act[6]); acts+=1; AGE.append(t-t_obs)
        else: act=np.array([0,0,0,0,0,0,grip],dtype=np.float64); holds+=1
        if A.noop: act=np.array([0,0,0,0,0,0,-1.0],dtype=np.float64); grip=-1.0
        if A.oclose and not OCL and t_lift is None:  # S2 probe: privileged close gate. 1: a close outside the grasp window (hand within --oc_r of the bowl centre in xy, height above it <= --oc_z) is held open; 2: also force the close inside the window
            ee_=R.sim.data.site_xpos[R.robots[0].eef_site_id]; ob_=R.sim.data.body_xpos[bid]; win_=float(np.linalg.norm((ee_-ob_)[:2]))<=A.oc_r and float(ee_[2]-ob_[2])<=A.oc_z
            if act[6]>0 and not win_: act=act.copy(); act[6]=-1.0; grip=-1.0
            elif A.oclose==2 and win_ and act[6]<=0: act=act.copy(); act[6]=1.0; grip=1.0
            if act[6]>0 and win_: OCL=True
        if A.retry and t_lift is None:  # S6 probe: missed-grasp recovery. Fingers fully closed (opening < --rt_w) for 4 steps after >= 10 steps of closing and nothing lifted -> force the gripper open for 10 steps, at most --retry times
            fq_=R.sim.data.qpos[R.robots[0]._ref_gripper_joint_pos_indexes]; w_=float(fq_[0]-fq_[1])
            if RT['open_left']>0: act=act.copy(); act[6]=-1.0; grip=-1.0; RT['open_left']-=1; RT['closed']=0; RT['empty']=0
            else:
                RT['closed']=RT['closed']+1 if act[6]>0 else 0; RT['empty']=RT['empty']+1 if (RT['closed']>=10 and w_<A.rt_w) else 0
                if RT['empty']>=4 and RT['n']<A.retry: RT['n']+=1; RT['open_left']=10; act=act.copy(); act[6]=-1.0; grip=-1.0
        if A.dart:
            # DART: perturb the executed arm command; the recorded action is the perturbed one (what was executed)
            act=act.copy(); act[:6]=act[:6]+DSIG[:6]*DRNG.standard_normal(6)
        if A.rec: REC['act'].append(act[:7].astype(np.float32))
        if A.rec_raw:  # --rec_raw PREFIX: raw frames (uint8 256x256, both cameras, as RemoteP sends them), state and executed action at every step; successful episodes with v <= --rec_raw_vmax saved as PREFIX_epN.npz (self-imitation data for a baseline, C23)
            oc_=pre(preprocess_observation(obs)); RAW.append((np.stack([(oc_[k][0].permute(1,2,0).numpy()*255).round().astype(np.uint8) for k in ('observation.images.image','observation.images.image2')]),oc_['observation.state'][0].numpy().astype(np.float32),act[:7].astype(np.float32)))
        # ---- E-0033: F3 receptacle belt, F2 displacement, signals ----
        _rn=R.obj_of_interest[1] if len(R.obj_of_interest)>1 else None
        if _rn is not None and 'rqa' not in E33:
            try: _rj=R.get_object(_rn).joints[-1]; E33['rqa']=R.sim.model.get_joint_qpos_addr(_rj)[0]; E33['rva']=R.sim.model.get_joint_qvel_addr(_rj)[0]; E33['rbid']=R.obj_body_id[_rn]
            except Exception as _e: E33['rqa']=None
        if vr>0 and E33.get('rqa') is not None and not E33['rheld']:
            if t_lift is not None and act[6]<0: E33['rheld']=True  # released the target after lifting: the receptacle stops (release belt)
            else:
                if A.belt=='rand' and ER.rand()<dt/A.tau: E33['rsign']=-E33['rsign']
                _s=vr/100*dt*E33['rsign']
                if not (lo<=E33['roff']+_s<=hi): E33['rsign']=-E33['rsign']; _s=-_s
                if not (lo<=E33['roff']+_s<=hi): _s=0.0
                E33['roff']+=_s; R.sim.data.qpos[E33['rqa']+A.axis]+=_s; R.sim.data.qvel[E33['rva']+A.axis]=_s/dt; R.sim.forward()
        if A.f2 and E33['fired'] is None and ((A.tstar>=0 and t>=A.tstar) or (A.tstar<0 and E33['t_arr0'] is not None and t>=E33['t_arr0']+E33['ev_off'])):
            if t_lift is not None or act[6]>0: E33['fired']=False
            else:
                _p0=R.sim.data.body_xpos[bid][:2].copy(); _oth=[R.sim.data.body_xpos[b_][:2].copy() for k_,b_ in R.obj_body_id.items() if k_!=name]
                _u=E33['f2_u']
                for _k in range(8):  # seeded direction; rotate by 45 deg steps until the new spot is >= 8 cm from every other object
                    _c=np.array([np.cos(np.arctan2(_u[1],_u[0])+_k*np.pi/4),np.sin(np.arctan2(_u[1],_u[0])+_k*np.pi/4)])
                    if all(np.linalg.norm(_p0+E33['f2_cm']*_c-q_)>=0.08 for q_ in _oth): _u=_c; break
                R.sim.data.qpos[qa:qa+2]+=E33['f2_cm']*_u; R.sim.data.qvel[va:va+6]=0; R.sim.forward(); E33['fired']=True; E33['t_ev']=t; E33['f2_u_used']=[float(_u[0]),float(_u[1])]
        if E33.get('t_near15') is None and float(np.linalg.norm(R.sim.data.site_xpos[R.robots[0].eef_site_id]-R.sim.data.body_xpos[bid]))<0.15: E33['t_near15']=t
        E33['tpos'].append(R.sim.data.body_xpos[bid][:3].copy()); E33['zmax']=max(E33['zmax'],float(R.sim.data.body_xpos[bid][2]))
        if E33.get('rbid') is not None:
            E33['rpos'].append(R.sim.data.body_xpos[E33['rbid']][:3].copy()); E33['drmin']=min(E33['drmin'],float(np.linalg.norm(R.sim.data.body_xpos[bid][:2]-R.sim.data.body_xpos[E33['rbid']][:2])))
        if E33['close_t'] is None and act[6]>0: E33['close_t']=t
        if A.f4 and E33['sw_t'] is not None and E33['sw_obj'] and not E33['ok_new']:
            _bk=[k_ for k_ in R.obj_body_id if k_.startswith('basket')]
            if _bk:
                _o=R.sim.data.body_xpos[R.obj_body_id[E33['sw_obj']]]; _b=R.sim.data.body_xpos[R.obj_body_id[_bk[0]]]
                E33['sw_z0']=E33.get('sw_z0',float(_o[2])); E33['sw_zmax']=max(E33.get('sw_zmax',-9.0),float(_o[2]))
                if np.linalg.norm(_o[:2]-_b[:2])<0.07 and _o[2]<_b[2]+0.20 and E33['sw_zmax']-E33['sw_z0']>0.03: E33['ok_new']=True  # in the basket's contain region AND lifted >= 3 cm since the switch (an object that starts beside the basket does not count)
        if A.f4 and not E33.get('geom_orig'):  # calibration of the basket predicate on the ORIGINAL target (must agree with the env's own success)
            _bk=[k_ for k_ in R.obj_body_id if k_.startswith('basket')]
            if _bk:
                _o=R.sim.data.body_xpos[bid]; _b=R.sim.data.body_xpos[R.obj_body_id[_bk[0]]]
                if np.linalg.norm(_o[:2]-_b[:2])<0.07 and _o[2]<_b[2]+0.20: E33['geom_orig']=True
        vcur=0.0
        if MFAM:  # E-0038 belt step (pre-step state) + events + per-step trace
            _f=MC.flags(); _vq=float(np.linalg.norm(R.sim.data.qvel[va:va+3])); _bz=float(R.sim.data.body_xpos[bid][2]); vrc=0.0
            if A.stage: MB.draw(); vrc=MB.u; MSUC.cmd=float(act[6])
            elif A.m1: vrc=MB.step(True)
            else:
                MGL[0]=True if _f['grasp2'] else (MGL[0] and (_f['lf'] or _f['rf']))  # grasp latch: set by a two-finger contact, held while either finger still touches the bowl
                _ok_on=(_f['bt'] or (A.m2_belt=='sub' and _f['bg'] and abs(_bz-MSUC.z0)<0.003)) if A.m2_on=='table' else True; _up=_bz-MSUC.z0>=A.m_lift; _drv=_ok_on and not MGL[0] and not _up
                MEV['n_susp_g2']+=int(MGL[0]); MEV['n_susp_up']+=int(_up); MEV['n_susp_tab']+=int(not _ok_on); vcur=MB.step(_drv,grasped=MGL[0],touch=_f['bg'],on_table=_ok_on); MEV['n_drive']+=int(_drv)
            if _f['bg'] and MEV['c_gt'] is None: MEV['c_gt']=t
            if _f['bp'] and MEV['c_bp'] is None: MEV['c_bp']=t
            if _f['pg'] and MEV['c_gp'] is None: MEV['c_gp']=t
            _bp=R.sim.data.body_xpos[bid].copy(); MEV['n_fast']+=int(MEV.get('_bp') is not None and float(np.linalg.norm(_bp-np.array(MEV['_bp'])))/dt>0.5); _vb=max(_vq,float(np.linalg.norm(_bp-np.array(MEV['_bp'])))/dt if MEV.get('_bp') is not None else 0.0); MEV['_bp']=_bp.tolist()  # n_fast: > 0.5 m/s
            if not (_f['grasp2'] or MGL[0]):  # launch = bowl speed (simulator velocity or displacement over the last step) > 1 m/s while not grasped; pre = no gripper-bowl contact seen so far
                MEV['vmax_free']=round(max(MEV['vmax_free'],_vb),3)
                if MEV['c_gt'] is None: MEV['vmax_pre']=round(max(MEV['vmax_pre'],_vb),3)
                if _vb>1.0:
                    MEV['n_launch']+=1
                    if MEV['t_launch'] is None: MEV['t_launch']=t; MEV['launch_v']=[round(float(x),2) for x in R.sim.data.qvel[va:va+3]]; MEV['launch_z']=round(_bz-MSUC.z0,3); MEV['launch_pre']=MEV['c_gt'] is None
            for k_,p_ in MOTH.items(): MEV['oth_disp'][k_]=max(MEV['oth_disp'].get(k_,0.0),round(float(np.linalg.norm(R.sim.data.body_xpos[R.obj_body_id[k_]][:2]-p_)),4))  # max xy displacement of every non-target object
            MEV['n_po']+=int(_f['po']); MEV['n_pt_pre']+=int(_f['bp'] and not MSUC.lifted); MEV['n_g2']+=int(_f['grasp2'])
            if act[6]>0 and _pg<=0: MEV['cl'].append(t)
            if act[6]<=0 and _pg>0 and MSUC.lifted: MEV['rel'].append(t); MEV['rel_off'].append(round(float(np.linalg.norm(R.sim.data.body_xpos[bid][:2]-R.sim.data.body_xpos[RBID][:2])),4))
            _pg=float(act[6])
            if A.m_test=='held' and MSUC.lifted: act=act.copy(); act[6]=1.0; grip=1.0  # sanity (c): never release after the lift
            if A.m_test=='hold24':  # sanity (d): at the first two-finger grasp below the lift height, hold still with the gripper closed for 24 steps
                if MHT['t0'] is None and _f['grasp2'] and act[6]>0 and not (_bz-MSUC.z0>=A.m_lift): MHT['t0']=t
                if MHT['t0'] is not None:
                    MHT['off'].append([round(float(x),4) for x in (R.sim.data.body_xpos[bid]-R.sim.data.site_xpos[R.robots[0].eef_site_id])]+[int(_f['grasp2']),round(vcur,4)])
                    act=np.array([0,0,0,0,0,0,1.0]); grip=1.0
                    if t>=MHT['t0']+24: acts=maxs  # ends the episode (the loop tests acts<maxs)
            if A.m_test=='settle24':  # gate g4: after a settled grasp (two fingers for 5 steps, finger opening within 1 mm, commanded closed) hold the arm still, gripper closed, 24 steps; then end the episode
                _op=float(abs(np.diff([R.sim.data.qpos[x] for x in R.robots[0]._ref_gripper_joint_pos_indexes])[0])); MSW.append((_f['grasp2'] and act[6]>0,_op)); MSW[:]=MSW[-5:]
                if MHT['t0'] is None and len(MSW)==5 and all(x_[0] for x_ in MSW) and max(x_[1] for x_ in MSW)-min(x_[1] for x_ in MSW)<0.001: MHT['t0']=t
                if MHT['t0'] is not None:
                    _Rm=R.sim.data.site_xmat[R.robots[0].eef_site_id].reshape(3,3); MHT['off'].append([round(float(x),5) for x in _Rm.T@(R.sim.data.body_xpos[bid]-R.sim.data.site_xpos[R.robots[0].eef_site_id])]+[int(_f['grasp2']),round(vcur,4)])
                    act=np.array([0,0,0,0,0,0,1.0]); grip=1.0
                    if t>=MHT['t0']+24: acts=maxs
            MST['run']=MST['run']+1 if (_f['lf']!=_f['rf']) and act[6]<=0 and not _f['bsup'] else 0  # stuck: one finger touches the bowl, gripper commanded open, no support contact, >= 20 steps in a row
            if MST['run']==20:
                MST['n']+=1; MST['steps']+=19
                if MST['t'] is None: MST['t']=t-19
            MST['steps']+=int(MST['run']>=20)
            if A.vid and t%2==0:
                _iv=np.stack([R.sim.render(camera_name=_cn,width=480,height=480)[::-1] for _cn in os.environ.get('VIDCAM','agentview').split(',')]); VD.append((t,np.ascontiguousarray(_iv),int(MSUC.k),int(MSUC.lifted)))
            if A.sheet and t%10==0:
                from robosuite.utils.camera_utils import get_camera_transform_matrix as _gct
                _im=R.sim.render(camera_name='agentview',width=256,height=256)[::-1]; _Mx=_gct(R.sim,'agentview',256,256); _px=_Mx@np.append(R.sim.data.body_xpos[RBID],1.0); _px=_px[:2]/_px[2]; SH.append((t,np.ascontiguousarray(_im),(float(_px[0]),float(_px[1])),int(MSUC.k)))
            if A.mtrace: MTR.append([t]+[round(float(x),4) for x in R.sim.data.body_xpos[bid]]+[round(float(x),4) for x in R.sim.data.body_xquat[bid]]+[round(float(x),4) for x in R.sim.data.body_xpos[RBID]]+[round(float(x),4) for x in R.sim.data.body_xquat[RBID]]+[round(float(x),4) for x in R.sim.data.site_xpos[R.robots[0].eef_site_id]]+[round(float(x),4) for x in R.sim.data.site_xmat[R.robots[0].eef_site_id]]+[round(float(act[6]),2),round(vcur,4),round(vrc,4)]+[int(_f[k_]) for k_ in ('bg','lf','rf','bp','bt','pg','po')]+[MSUC.run,int(MSUC.lifted),round(float(abs(np.diff([R.sim.data.qpos[x] for x in R.robots[0]._ref_gripper_joint_pos_indexes])[0])),5),MB.mode,round(_vb,3),int(_f['bsup'])])
        if v>0 and not held:
            gd=float(np.linalg.norm((R.sim.data.site_xpos[R.robots[0].eef_site_id]-R.sim.data.body_xpos[bid])[:2]))
            if not A.move_obj and R.sim.data.qpos[qa+2]-z0>A.rel: held=True; t_lift=t
            elif not A.move_obj and A.grel and grip>0 and gd<A.grel: held=True; t_grel=t  # --grel r: belt also lets go once the gripper is closing within r m of the object (it holds it)
            else:
                if A.belt=='rand' and br.rand()<dt/A.tau: sign=-sign
                s=v/100*dt*sign
                if not (lo<=off+s<=hi): sign=-sign; s=-s
                if not (lo<=off+s<=hi): s=0.0  # no room at all: the belt stays put
                off+=s; R.sim.data.qpos[qa+A.axis]+=s; R.sim.data.qvel[va+A.axis]=s/dt; R.sim.forward()
                vcur=s/dt
        elif t_lift is None and R.sim.data.qpos[qa+2]-z0>0.005: t_lift=t
        if A.jump and JP['t'] is None and t_lift is None and not JP['closed']:
            if act[6]>0: JP['closed']=True
            else:
                _jcm,_jtr=[float(x)/100 for x in A.jump.split(',')]; _e=R.sim.data.site_xpos[R.robots[0].eef_site_id]; _o=R.sim.data.body_xpos[bid]
                if float(np.linalg.norm((_e-_o)[:2]))<_jtr:
                    _p0=_o[:2].copy(); _oth=[R.sim.data.body_xpos[b_][:2].copy() for k_,b_ in R.obj_body_id.items() if k_!=name]; _u=None
                    for _th in JRNG.permutation(8)*np.pi/4:
                        _c=np.array([np.cos(_th),np.sin(_th)])
                        if all(np.linalg.norm(_p0+_jcm*_c-q_)>=0.08 for q_ in _oth): _u=_c; break
                    # --jump_frac f (P-DD-mix): the jump is real in a seeded fraction f of episodes, a ghost (recorded, not moved) otherwise
                    _gh=A.jump_ghost or (A.jump_frac<1.0 and not (np.random.default_rng(A.seed*1000+ep+23).random()<A.jump_frac))
                    JP.update(t=t,u=None if _u is None else [float(_u[0]),float(_u[1])],p0=[float(x) for x in _p0],ee=[float(x) for x in _e],moved=bool(_u is not None and not _gh))
                    if JP['moved']:
                        R.sim.data.qpos[qa:qa+2]+=_jcm*_u; R.sim.data.qvel[va:va+6]=0; R.sim.forward()
        if A.ff and vcur: act=act.copy(); act[A.axis]+=A.ff*vcur*dt/FF_GAIN  # --ff k: oracle feed-forward, arm co-moves with the belt (k=1: same speed) while the object rides it
        ee=R.sim.data.site_xpos[R.robots[0].eef_site_id]; dmin=min(dmin,float(np.linalg.norm((ee-R.sim.data.body_xpos[bid])[:2])))
        if A.trace:
            # --trace (grounding probe, 2026-11-26): every object's highest rise over the episode, and all hand-object distances at the first close command
            for k_,b_ in R.obj_body_id.items(): OZ[k_]=max(OZ.get(k_,-9.0),float(R.sim.data.body_xpos[b_][2]))
            if FCL is None and act[6]>0:
                e_=R.sim.data.site_xpos[R.robots[0].eef_site_id]; FCL=dict(t=t,d={k_:round(float(np.linalg.norm((R.sim.data.body_xpos[b_]-e_)[:2])),4) for k_,b_ in R.obj_body_id.items()})
        if A.destff:
            # --destff true|placebo (P-DEST-FF, Codex round 14, 2026-12-01; ORACLE HIL input): during a certified carry (robosuite grasp on the
            # target + 1 cm rise, 3 steps) add the feedforward K (p - p0) to the executed horizontal action, p = the destination's actual xy,
            # p0 = its familiar xy in the nominal scene of this base task (--destff_cfg json: K, p0 per task). placebo: same magnitude, seeded
            # direction rotated by U[60, 300] degrees. The correction is applied on the simulator side, so it also wraps --policy pi.
            if 'cfg' not in DFF: DFF['cfg']=json.load(open(A.destff_cfg))
            _gr=R.robots[0].gripper; _gr=_gr['right'] if isinstance(_gr,dict) else _gr
            _okc=bool(R._check_grasp(gripper=_gr,object_geoms=R.get_object(name))) and R.sim.data.body_xpos[bid][2]>=ROLEZ0[0]+0.01
            DFF['run']=DFF.get('run',0)+1 if _okc else 0
            _dk=[k for k in R.obj_of_interest if k!=name and k in R.obj_body_id]
            if DFF['run']>=3 and _dk:
                _p=np.asarray(R.sim.data.body_xpos[R.obj_body_id[_dk[0]]][:2]); _p0=np.asarray(DFF['cfg']['p0'][str(A.task)]); _c=DFF['cfg']['K']*(_p-_p0)
                if A.destff=='placebo':
                    if 'rot' not in DFF: DFF['rot']=np.deg2rad(np.random.default_rng(A.seed*1000+ep+97).uniform(60,300))
                    _r=DFF['rot']; _c=np.array([[np.cos(_r),-np.sin(_r)],[np.sin(_r),np.cos(_r)]])@_c
                act=act.copy(); act[:2]=np.clip(act[:2]+_c,-1,1); DFF['n']=DFF.get('n',0)+1
        if getattr(P,'C',None) is not None and isinstance(P.C,dict) and P.C.get('role_state') in (2,3):  # P-ROLE: causal carry-marker run length
            _fq=R.sim.data.qpos[R.robots[0]._ref_gripper_joint_pos_indexes]; _c=CF.carry_cond(float(act[6]),float(_fq[0]-_fq[1]),R.sim.data.site_xpos[R.robots[0].eef_site_id],R.sim.data.body_xpos[bid],ROLEZ0[0])
            ROLERUN[0]=ROLERUN[0]+1 if _c else 0
        if A.trace: TR.append([t]+[round(float(x),4) for x in R.sim.data.body_xpos[bid]]+[round(float(x),4) for x in R.sim.data.site_xpos[R.robots[0].eef_site_id]]+[round(float(act[6]),2),round(vcur,3),int(held)]+[round(float(x),5) for x in R.sim.data.qpos[R.robots[0]._ref_gripper_joint_pos_indexes]]+[round(float(x),4) for x in act[:3]])  # t, object xyz, hand xyz, gripper command, belt velocity, held, finger joint positions (2), executed xyz action (3; 2026-12-01)
        if A.rtraj:
            # E-0024 opening-motion record: arm qpos (7), per-joint limit margin (rad), MuJoCo contact count, executed command (7).
            _aqi=np.asarray(R.robots[0]._ref_joint_pos_indexes); _aq=R.sim.data.qpos[_aqi]
            if 'ARMLIM' not in dir() or ARMLIM[0] is None:
                _jids=[int(np.where(R.sim.model.jnt_qposadr==int(i_))[0][0]) for i_ in _aqi]; _rng=R.sim.model.jnt_range[_jids]; ARMLIM=[_rng]
            _rng=ARMLIM[0]; _marg=np.minimum(_aq-_rng[:,0],_rng[:,1]-_aq)
            TR2.append([t]+[round(float(x),5) for x in _aq]+[round(float(x),5) for x in _marg]+[int(R.sim.data.ncon)]+[round(float(x),4) for x in act[:7]])
        if A.did and LAB is not None and DID.get('res') is None:
            _gr=R.robots[0].gripper; _gr=_gr['right'] if isinstance(_gr,dict) else _gr
            _ok=bool(R._check_grasp(gripper=_gr,object_geoms=R.get_object(name))) and R.sim.data.body_xpos[bid][2]>=ROLEZ0[0]+0.01
            DID['run']=DID.get('run',0)+1 if _ok else 0
            if DID['run']>=3:
                _s0=R.sim.get_state().flatten().copy(); _dk=[k for k in R.obj_of_interest if k!=name and k in R.obj_body_id]
                def _mov(nm_):  # qpos address of a free-joint (movable) object, else None (fixtures, hinged objects)
                    try: j_=R.get_object(nm_).joints
                    except Exception: return None
                    if not j_: return None
                    ad_=R.sim.model.get_joint_qpos_addr(j_[-1])
                    return ad_[0] if isinstance(ad_,tuple) and ad_[1]-ad_[0]==7 else None
                _jd=_mov(_dk[0]) if _dk else None
                _hp=R.sim.data.site_xpos[R.robots[0].eef_site_id].copy()
                _cand=[n_ for n_ in R.obj_body_id if n_ not in (name,*_dk) and _mov(n_) is not None]
                _cand=sorted(_cand,key=lambda n_:-np.linalg.norm(R.sim.data.body_xpos[R.obj_body_id[n_]][:2]-_hp[:2]))
                _jp=_mov(_cand[0]) if _cand else None
                _ang=np.random.default_rng(A.seed*1000+ep+77).uniform(0,2*np.pi); _u=np.array([np.cos(_ang),np.sin(_ang)])
                _res=dict(t=t,u=_u.tolist(),dest=_dk[0] if _dk else None,placebo=_cand[0] if _cand else None,stu={},tea={})
                for _wn,_ja_ in (('d0',None),('d1',_jd),('pl',_jp)):
                    if _wn!='d0' and _ja_ is None: continue
                    R.sim.set_state_from_flattened(_s0); R.sim.forward()
                    if _ja_ is not None: R.sim.data.qpos[_ja_:_ja_+2]+=A.did_cm/100*_u; R.sim.forward()
                    _o=w._format_raw_obs(R._get_observations(force_update=True)); _ob={'pixels':{k:v[None] for k,v in _o['pixels'].items()},'robot_state':{g:{k:np.asarray(v)[None] for k,v in d.items()} for g,d in _o['robot_state'].items()}}
                    _oc=pre(preprocess_observation({**obs,**_ob})); _ss,_tt=[],[]
                    for _k in range(4):
                        torch.manual_seed(1000+_k); _ss.append(np.asarray(P.plan(_oc,_oc),dtype=np.float32)[:8,:2].tolist())
                        _tt.append(np.asarray(LAB.plan(_oc,None),dtype=np.float32)[:8,:2].tolist())
                    _res['stu'][_wn]=_ss; _res['tea'][_wn]=_tt
                R.sim.set_state_from_flattened(_s0); R.sim.forward(); DID['res']=_res; acts=maxs  # probe done: end the episode
        if A.tangent and LAB is not None and float(act[6])>0 and TG.get('pg',-1.0)<=0:
            # --tangent 1 (P-TANGENT diagnostic, Codex round 4 card, 2026-12-01): at every gripper close command (open -> close) of the driving
            # policy, clone the state; displace the object nearest the hand by +-1 cm in x and in y (no stepping), and query student (4 seeded
            # flow samples) and pi0.5 (4 samples) on each; finite-difference derivative of the mean first-8 xyz actions per direction. The
            # episode continues unchanged; whether the close is followed by a lift is labelled afterwards from the trace.
            def _movT(nm_):
                try: j_=R.get_object(nm_).joints
                except Exception: return None
                if not j_: return None
                ad_=R.sim.model.get_joint_qpos_addr(j_[-1]); return ad_[0] if isinstance(ad_,tuple) and ad_[1]-ad_[0]==7 else None
            _hp=R.sim.data.site_xpos[R.robots[0].eef_site_id].copy(); _mv=[n_ for n_ in R.obj_body_id if _movT(n_) is not None]
            if A.tangent==2:  # P-TANGENT-R: the active task object = a goal predicate's first argument (BDDL), nearest to the hand among those
                _gs=R.parsed_problem.get('goal_state',[]); _act=[g_[1] for g_ in _gs if len(g_)>=2 and g_[1] in _mv]
                _mv=_act or _mv
            _nr=min(_mv,key=lambda n_:np.linalg.norm(R.sim.data.body_xpos[R.obj_body_id[n_]]-_hp)); _ja=_movT(_nr)
            _s0=R.sim.get_state().flatten().copy(); _ev=dict(t=t,obj=_nr,dist=float(np.linalg.norm(R.sim.data.body_xpos[R.obj_body_id[_nr]]-_hp)),D={})
            _prevraw=OB.get(max(t-A.hgap,0),obs)
            for _ax,_sgn,_h in ([(a_,g_,0.01) for a_ in (0,1) for g_ in (1,-1)] if A.tangent==1 else [(a_,g_,h_) for h_ in (0.005,0.01) for a_ in (0,1) for g_ in (1,-1)]):
                if True:
                    R.sim.set_state_from_flattened(_s0); R.sim.forward(); R.sim.data.qpos[_ja+_ax]+=_sgn*_h; R.sim.forward()
                    _o=w._format_raw_obs(R._get_observations(force_update=True)); _ob={'pixels':{k:v[None] for k,v in _o['pixels'].items()},'robot_state':{g:{k:np.asarray(v)[None] for k,v in d.items()} for g,d in _o['robot_state'].items()}}
                    _oc=pre(preprocess_observation({**obs,**_ob})); _op=pre(preprocess_observation(_prevraw)); _ss,_tt=[],[]
                    _K=4 if A.tangent==1 else 8
                    for _k in range(_K):  # tangent 2: samples 0-3 = split A, 4-7 = split B; student seeds shared within a +- pair only
                        torch.manual_seed(4000+_k); _ss.append(np.asarray(P.plan(_oc,_op),dtype=np.float32)[:8,:3])
                        _tt.append(np.asarray(LAB.plan(_oc,None),dtype=np.float32)[:8,:3])
                    _key=f'{_ax}{"+" if _sgn>0 else "-"}'+('' if A.tangent==1 else f'@{_h}')
                    if A.tangent==1: _ev['D'][_key]=dict(stu=np.mean(_ss,0).tolist(),tea=np.mean(_tt,0).tolist(),stu_sd=float(np.std(_ss,0).mean()),tea_sd=float(np.std(_tt,0).mean()))
                    else: _ev['D'][_key]=dict(stuA=np.mean(_ss[:4],0).tolist(),stuB=np.mean(_ss[4:],0).tolist(),teaA=np.mean(_tt[:4],0).tolist(),teaB=np.mean(_tt[4:],0).tolist())
            R.sim.set_state_from_flattened(_s0); R.sim.forward(); TG.setdefault('ev',[]).append(_ev)
        if A.xinst: XL['pos']={k:[round(float(x),4) for x in R.sim.data.body_xpos[R.obj_body_id[k]]] for k in [name,XB]+[k for k in R.obj_body_id if k.startswith('basket')][:1]}  # pre-step (the env resets inside a terminal step)
        if A.xinst and XL['first'] is None:
            _gr=R.robots[0].gripper; _gr=_gr['right'] if isinstance(_gr,dict) else _gr
            for _n,_z in XL['z0'].items():
                if R.sim.data.body_xpos[R.obj_body_id[_n]][2]>=_z+0.02 and bool(R._check_grasp(gripper=_gr,object_geoms=R.get_object(_n))): XL['run'][_n]=XL['run'].get(_n,0)+1
                else: XL['run'][_n]=0
                if XL['run'][_n]>=3 and XL['first'] is None: XL['first']=_n
        if A.tangent:
            TG['pg']=float(act[6])
            for _e in TG.get('ev',[]):  # label each close: did the probed object rise > 2 cm within 30 steps?
                if 'lift' in _e: continue
                if 'z0' not in _e: _e['z0']=float(R.sim.data.body_xpos[R.obj_body_id[_e['obj']]][2])
                if R.sim.data.body_xpos[R.obj_body_id[_e['obj']]][2]>_e['z0']+0.02: _e['lift']=True
                elif t-_e['t']>=30: _e['lift']=False
        if A.didl and LAB is not None and DID.get('res') is None:
            # --didl 1 (P-DID-LONG, Codex round 6, 2026-12-01): same snapshot condition as --didc; both policies cold-start from the clone (no queued
            # actions for either; the student gets the true previous frame as its history), each at its NATIVE protocol (student async E8 d2 NFE4;
            # pi0.5 sync E5 d0), until termination or 160 steps. Geometry validity: the moved plate (and placebo) may make no new contact and must
            # stay inside the box spanned by the scene's movable objects' xy +- 5 cm; the seeded sign is tried first, then the opposite.
            _gr=R.robots[0].gripper; _gr=_gr['right'] if isinstance(_gr,dict) else _gr
            _ok=bool(R._check_grasp(gripper=_gr,object_geoms=R.get_object(name))) and R.sim.data.body_xpos[bid][2]>=ROLEZ0[0]+0.01
            DID['run']=DID.get('run',0)+1 if _ok else 0
            if DID['run']>=3 and 'p0' not in DID: DID['p0']=R.sim.data.body_xpos[bid][:2].copy()
            _dk=[k for k in R.obj_of_interest if k!=name and k in R.obj_body_id]
            if DID['run']>=3 and _dk:
                _bw=R.sim.data.body_xpos[bid][:2].copy(); _pp=R.sim.data.body_xpos[R.obj_body_id[_dk[0]]][:2].copy()
                if np.linalg.norm(_bw-DID['p0'])>=0.08 and np.linalg.norm(_bw-_pp)<=0.12:
                    def _mov(nm_):
                        try: j_=R.get_object(nm_).joints
                        except Exception: return None
                        if not j_: return None
                        ad_=R.sim.model.get_joint_qpos_addr(j_[-1]); return ad_[0] if isinstance(ad_,tuple) and ad_[1]-ad_[0]==7 else None
                    def _pairs(bn_):  # contact pairs (geom ids) that involve body bn_
                        b_=R.obj_body_id[bn_]; out_=set()
                        for ci_ in range(R.sim.data.ncon):
                            c_=R.sim.data.contact[ci_]; g1,g2=int(c_.geom1),int(c_.geom2)
                            if R.sim.model.geom_bodyid[g1]==b_ or R.sim.model.geom_bodyid[g2]==b_: out_.add((min(g1,g2),max(g1,g2)))
                        return out_
                    _s0=R.sim.get_state().flatten().copy(); _hp=R.sim.data.site_xpos[R.robots[0].eef_site_id].copy()
                    _movable=[n_ for n_ in R.obj_body_id if _mov(n_) is not None]; _xy=np.array([R.sim.data.body_xpos[R.obj_body_id[n_]][:2] for n_ in _movable])
                    _lo,_hi=_xy.min(0)-0.05,_xy.max(0)+0.05
                    def _valid_move(bn_,vec_):
                        R.sim.set_state_from_flattened(_s0); R.sim.forward(); before_=_pairs(bn_); ja_=_mov(bn_)
                        R.sim.data.qpos[ja_:ja_+2]+=vec_; R.sim.forward(); after_=_pairs(bn_); p_=R.sim.data.body_xpos[R.obj_body_id[bn_]][:2]
                        ok_=after_<=before_ and bool(np.all(p_>=_lo)) and bool(np.all(p_<=_hi))
                        R.sim.set_state_from_flattened(_s0); R.sim.forward(); return ok_
                    _dir=(_pp-_bw)/max(np.linalg.norm(_pp-_bw),1e-6); _sg=1.0 if np.random.default_rng(A.seed*1000+ep+91).random()<0.5 else -1.0
                    _u=None
                    for _s_ in (_sg,-_sg):
                        if _mov(_dk[0]) is not None and _valid_move(_dk[0],0.08*_s_*np.array([-_dir[1],_dir[0]])): _u=_s_*np.array([-_dir[1],_dir[0]]); break
                    _cand=sorted([n_ for n_ in _movable if n_ not in (name,*_dk)],key=lambda n_:-np.linalg.norm(R.sim.data.body_xpos[R.obj_body_id[n_]][:2]-_hp[:2]))
                    _plc=next((n_ for n_ in _cand if _u is not None and _valid_move(n_,0.08*_u)),None)
                    _res=dict(t=t,bowl=_bw.tolist(),plate=_pp.tolist(),dest=_dk[0],valid=_u is not None,u=(_u.tolist() if _u is not None else None),placebo=_plc,out={})
                    if _u is not None:
                        _prevraw=OB.get(max(t-A.hgap,0),obs)
                        for _pol in ('stu','tea'):
                            for _wn,_bn in (('d0',None),('d1',_dk[0]),('pl',_plc)):
                                if _wn=='pl' and _bn is None: continue
                                R.sim.set_state_from_flattened(_s0); R.sim.forward()
                                if hasattr(env,'_autoreset_envs'): env._autoreset_envs[:]=False
                                if _bn is not None: _ja=_mov(_bn); R.sim.data.qpos[_ja:_ja+2]+=0.08*_u; R.sim.forward()
                                _o=w._format_raw_obs(R._get_observations(force_update=True)); _ob={'pixels':{k:v[None] for k,v in _o['pixels'].items()},'robot_state':{g:{k:np.asarray(v)[None] for k,v in d.items()} for g,d in _o['robot_state'].items()}}
                                _raw={**obs,**_ob}; _hist={0:_raw,-1:_prevraw}; _sc=False; _tc=False; _last=R.sim.data.body_xpos[bid][:2].copy(); _gp=float(grip)  # hold keeps the current gripper command (a -1 hold opened the gripper: g328 student-arm bug)
                                _E,_D=(8,2) if _pol=='stu' else (5,0); _plan=None; _tp=0; _req=[]; _nq=0; _j=0; _k=0
                                for _k in range(160):
                                    if _k==_nq:  # request a plan from the observation at step _k; it becomes executable at _k + _D
                                        _oc=pre(preprocess_observation(_hist[_k])); _op=pre(preprocess_observation(_hist.get(_k-1,_hist[_k])))
                                        if _pol=='stu': torch.manual_seed(3000+_j); _pl=np.asarray(P.plan(_oc,_op),dtype=np.float32)
                                        else: _pl=np.asarray(LAB.plan(_oc,None),dtype=np.float32)
                                        _req.append((_k+_D,_k,_pl)); _j+=1; _nq=_k+(_E-_D if _pol=='stu' else _E)
                                    while _req and _req[0][0]<=_k: _,_tp,_plan=_req.pop(0)
                                    _i=_k-_tp
                                    if _plan is not None and _i<len(_plan) and (_pol=='stu' or _i<_E): _a=_plan[_i].astype(np.float32); _gp=float(_a[6])
                                    else: _a=np.array([0,0,0,0,0,0,_gp],dtype=np.float32)
                                    _last=R.sim.data.body_xpos[bid][:2].copy()
                                    _o2,_r2,_te2,_tr2,_in2=env.step(_a[None])
                                    _sc=bool(np.any(_te2)) or bool(np.any(_in2.get('is_success',False))); _tc=bool(np.any(_tr2))
                                    if _sc or _tc: break
                                    _hist[_k+1]=_o2; _hist.pop(_k-3,None)
                                _fin=(_last if (_sc or _tc) else R.sim.data.body_xpos[bid][:2].copy())
                                _cur=np.asarray(_pp)+(0.08*_u if _wn=='d1' else 0)
                                _res['out'][f'{_pol}_{_wn}']=dict(done=_sc,trunc=_tc,steps=_k+1,fin=_fin.tolist(),d_cur=float(np.linalg.norm(_fin-_cur)),d_orig=float(np.linalg.norm(_fin-_pp)))
                    R.sim.set_state_from_flattened(_s0); R.sim.forward(); DID['res']=_res
                    if hasattr(env,'_autoreset_envs'): env._autoreset_envs[:]=False
                    acts=maxs
        if A.didc and LAB is not None and DID.get('res') is None:
            # --didc 1 (P-DID-CARRY, Codex round 5, 2026-12-01): certified carry (grasp check + 1 cm rise, 3 steps); the snapshot is the first
            # step of that carry at which the bowl has moved >= 8 cm from its pickup xy and the bowl-plate horizontal distance is <= 12 cm.
            # Worlds d0 / d1 (plate moved 8 cm perpendicular to the bowl->plate direction, seeded sign) / pl (farthest non-role movable object
            # moved by the same vector); from each clone each policy runs 40 steps closed loop (replan every 8 steps, synchronous, student
            # flow noise seeded per replan); the bowl's final xy is kept.
            _gr=R.robots[0].gripper; _gr=_gr['right'] if isinstance(_gr,dict) else _gr
            _ok=bool(R._check_grasp(gripper=_gr,object_geoms=R.get_object(name))) and R.sim.data.body_xpos[bid][2]>=ROLEZ0[0]+0.01
            DID['run']=DID.get('run',0)+1 if _ok else 0
            if DID['run']>=3 and 'p0' not in DID: DID['p0']=R.sim.data.body_xpos[bid][:2].copy()
            _dk=[k for k in R.obj_of_interest if k!=name and k in R.obj_body_id]
            if DID['run']>=3 and _dk:
                _bw=R.sim.data.body_xpos[bid][:2].copy(); _pp=R.sim.data.body_xpos[R.obj_body_id[_dk[0]]][:2].copy()
                if np.linalg.norm(_bw-DID['p0'])>=0.08 and np.linalg.norm(_bw-_pp)<=0.12:
                    def _mov(nm_):
                        try: j_=R.get_object(nm_).joints
                        except Exception: return None
                        if not j_: return None
                        ad_=R.sim.model.get_joint_qpos_addr(j_[-1]); return ad_[0] if isinstance(ad_,tuple) and ad_[1]-ad_[0]==7 else None
                    _s0=R.sim.get_state().flatten().copy(); _jd=_mov(_dk[0]); _hp=R.sim.data.site_xpos[R.robots[0].eef_site_id].copy()
                    _cand=sorted([n_ for n_ in R.obj_body_id if n_ not in (name,*_dk) and _mov(n_) is not None],key=lambda n_:-np.linalg.norm(R.sim.data.body_xpos[R.obj_body_id[n_]][:2]-_hp[:2]))
                    _jp=_mov(_cand[0]) if _cand else None; _dir=(_pp-_bw)/max(np.linalg.norm(_pp-_bw),1e-6)
                    _sg=1.0 if np.random.default_rng(A.seed*1000+ep+91).random()<0.5 else -1.0; _u=_sg*np.array([-_dir[1],_dir[0]])
                    _res=dict(t=t,u=_u.tolist(),bowl=_bw.tolist(),plate=_pp.tolist(),dest=_dk[0],placebo=_cand[0] if _cand else None,plate_movable=_jd is not None,fin={})
                    for _pol in ('stu','tea'):
                        for _wn,_ja_ in (('d0',None),('d1',_jd),('pl',_jp)):
                            if _wn!='d0' and _ja_ is None: continue
                            R.sim.set_state_from_flattened(_s0); R.sim.forward()
                            if hasattr(env,'_autoreset_envs'): env._autoreset_envs[:]=False  # a terminated continuation must not auto-reset the next clone
                            if _ja_ is not None: R.sim.data.qpos[_ja_:_ja_+2]+=0.08*_u; R.sim.forward()
                            _o=w._format_raw_obs(R._get_observations(force_update=True)); _ob={'pixels':{k:v[None] for k,v in _o['pixels'].items()},'robot_state':{g:{k:np.asarray(v)[None] for k,v in d.items()} for g,d in _o['robot_state'].items()}}
                            _cur=pre(preprocess_observation({**obs,**_ob})); _prv=_cur; _sc=False
                            for _j in range(5):
                                if _pol=='stu': torch.manual_seed(2000+_j); _ch=np.asarray(P.plan(_cur,_prv),dtype=np.float32)
                                else: _ch=np.asarray(LAB.plan(_cur,None),dtype=np.float32)
                                for _a in _ch[:8]:
                                    _last=R.sim.data.body_xpos[bid][:2].copy()  # the env resets inside the terminal step: keep the pre-step position
                                    _o2,_r2,_te2,_tr2,_in2=env.step(np.asarray(_a,dtype=np.float32)[None])
                                    _sc=bool(np.any(_te2)) or bool(np.any(_tr2)) or bool(np.any(_in2.get('is_success',False)))
                                    if _sc:  # the vector env auto-resets on the next step: keep the bowl where the episode ended (success = placed)
                                        break
                                    _prv=_cur; _cur=pre(preprocess_observation(_o2))
                                if _sc: break
                            _res['fin'][f'{_pol}_{_wn}']=(_last if _sc else R.sim.data.body_xpos[bid][:2]).tolist(); _res.setdefault('done',{})[f'{_pol}_{_wn}']=bool(_sc)
                    R.sim.set_state_from_flattened(_s0); R.sim.forward(); DID['res']=_res
                    if hasattr(env,'_autoreset_envs'): env._autoreset_envs[:]=False
                    if not os.environ.get('DIDC_CONTINUE'): acts=maxs  # DIDC_CONTINUE=1: diagnostic, the episode continues from the restored snapshot
        if A.mblur_ms>0: q0_=R.sim.data.qpos.copy()
        prev=obs; NEED31[0]=(t+1>=nxt-A.hgap-1) or t<4; _ts=time.time(); obs,r,term,trunc,info=env.step(act[None]); t+=1; PROF['step']+=time.time()-_ts; PROF['nstep']+=1
        if A.mblur_ms>0:
            # --mblur_ms T (physical motion blur, 2026-11-24): the camera integrates light over an exposure of T ms ending at capture.
            # Render K sub-frames at states linearly interpolated between the previous and the current control step (50 ms apart),
            # covering the last T ms (robot arm, wrist camera, gripper and the belt-carried object all move), average them, restore.
            s1_=R.sim.get_state().flatten().copy(); q1_=R.sim.data.qpos.copy(); acc_={}
            for k_ in range(A.mblur_k):
                a_=1.0-(k_/max(A.mblur_k-1,1))*min(A.mblur_ms/(1000*dt),1.0)
                R.sim.data.qpos[:]=q0_+(q1_-q0_)*a_; R.sim.forward()
                px_=w._format_raw_obs(R._get_observations(force_update=True))['pixels']
                for kk_,v_ in px_.items(): acc_[kk_]=acc_.get(kk_,0)+np.asarray(v_,dtype=np.float32)
            R.sim.set_state_from_flattened(s1_); R.sim.forward()
            for kk_ in acc_: obs['pixels'][kk_][0]=np.clip(np.round(acc_[kk_]/A.mblur_k),0,255).astype(obs['pixels'][kk_].dtype)
        if 'final_info' in info:
            fi=info['final_info']['is_success']; ok|=bool(np.any(fi))
        if 'is_success' in info: ok|=bool(np.any(info['is_success']))
        if ok and t_ok is None: t_ok=t
        done=bool(term[0] or trunc[0])
    if A.rec_raw and ok and v<=A.rec_raw_vmax and RAW: np.savez_compressed(f'{A.rec_raw}_ep{ep}.npz',img=np.stack([x[0] for x in RAW]),state=np.stack([x[1] for x in RAW]),action=np.stack([x[2] for x in RAW]),task=desc,v=v,t_lift=-1 if t_lift is None else t_lift)
    PROF['t_loop1']=time.time()
    _tp=np.array(E33['tpos']); _rp=np.array(E33['rpos']) if E33['rpos'] else None; _dd=[]
    def _disp(a_,b_,arr_):  # displacement of the tracked object between the observation step and the step its plan arrived
        return [float(np.linalg.norm(arr_[min(b,len(arr_)-1)][:2]-arr_[min(a,len(arr_)-1)][:2])) for a,b in zip(a_,b_)]
    _ao=[a for a,b in E33['arr']]; _ab=[b for a,b in E33['arr']]
    _dt=_disp(_ao,_ab,_tp) if len(_tp) else []; _dr=_disp(_ao,_ab,_rp) if _rp is not None and len(_rp) else []
    _dc=None
    if E33['close_t'] is not None and E33['arr']:
        _pa=[(a,b) for a,b in E33['arr'] if b<=E33['close_t']]
        if _pa: _a,_b=_pa[-1]; _dc=dict(tgt=_disp([_a],[_b],_tp)[0],rec=(_disp([_a],[_b],_rp)[0] if _rp is not None and len(_rp) else None))
    E33R=dict(t_near15=E33.get('t_near15'),fired=E33['fired'],t_ev=E33['t_ev'],f2_cm=E33['f2_cm'],t_arr0=E33['t_arr0'],close_t=E33['close_t'],sw_t=E33['sw_t'],sw_obj=E33['sw_obj'],ok_new=bool(E33['ok_new']),geom_orig=bool(E33.get('geom_orig',False)),zrise=float(E33['zmax']-z0),drmin=E33['drmin'],
              disp_tgt_mean=float(np.mean(_dt)) if _dt else None,disp_rec_mean=float(np.mean(_dr)) if _dr else None,disp_close=_dc,n_dec=len(E33['arr']),roff=E33['roff'],
              tfin=[round(float(x),4) for x in _tp[-1]] if len(_tp) else None,rfin=[round(float(x),4) for x in _rp[-1]] if _rp is not None and len(_rp) else None)
    rows.append(dict(e33=E33R,takeover=TK,retries=RT['n'],ep=ep,v=v,dd=(DD[:] if A.dauto else None),clear=(clear[-1] if A.safe and v>0 else None),ok=bool(ok),t_ok=t_ok,t_lift=t_lift,t=t,acts=acts,holds=holds,ninf=ninf,dmin=dmin,hyb=((HY['calls'],HY['dec']) if A.hyb else None),sel=(SELK if A.sel else None),camth=(CAMTH[-1] if A.campose else None))); print(A.policy,A.task,ep,rows[-1],round(time.time()-t0),flush=True)
    if A.initpos: rows[-1]['initpos']=IP
    if A.swappos: rows[-1]['swap']={k:v for k,v in SW.items() if k!='ja'} if SW else SW
    if A.cf_teacher or A.cf_label: rows[-1]['cf']=dict(n=len([x for x in CFN if x>=0]),ik_max_mm=round(1000*max(CFN),2) if CFN else None,fallback=sum(1 for x in CFN if x<0))
    if A.jump: rows[-1]['jump']={k_:v_ for k_,v_ in JP.items() if k_!='closed'}
    # poi: LIBERO-Goal's objects of interest include fixture regions (no body), skipped (2026-11-28 fix)
    if A.did or A.didc or A.didl: rows[-1]['did']=DID.get('res')
    if A.tangent: rows[-1]['tangent']=TG.get('ev',[])
    if A.destff: rows[-1]['destff']=dict(mode=A.destff,steps=DFF.get('n',0))
    if A.xinst:
        _bk=[k for k in R.obj_body_id if k.startswith('basket')]
        rows[-1]['xinst']=dict(A=name,B=XB,swap=XSW,instr=XIN,first_lift=XL['first'],fin=XL.get('pos'))
    if A.instr_alt>=0: rows[-1]['instr_obj']=a_alt
    if MFAM:
        MEV.pop('_bp',None); MEV['v_removed']=MB.vrm; MEV['n_undo']=MB.n_undo; MEV['n_sub']=MB.n_sub; MEV['n_sub_stop']=MB.n_sub_stop; MEV['belt']=A.m2_belt; MEV['rescans']=MB.rescans; MEV['stuck']=dict(n=MST['n'],steps=MST['steps'],t=MST['t']); rows[-1]['m']=dict(fam=MFAM,v=MV,rng=list(MRNG),ev=MEV,nrev=MB.nrev,arr=[[int(a_),int(b_)] for a_,b_ in E33['arr']],
            suc=dict(t_ok=MSUC.t_ok,lifted=MSUC.lifted,t_lifted=MSUC.t_lifted,t_goal=MSUC.t_goal,n_goal=MSUC.n_goal,n_goal_held=MSUC.n_goal_held,n_rest=MSUC.n_rest,run_end=MSUC.run),
            hold=(MHT if A.m_test in ('hold24','settle24') else None),
            mtr_cols='t,tx,ty,tz,tqw,tqx,tqy,tqz,rx,ry,rz,rqw,rqx,rqy,rqz,ex,ey,ez,exmat(9),grip,v_tgt_cmd,v_rec_cmd,c_bowl_grip,c_bowl_lfinger,c_bowl_rfinger,c_bowl_plate,c_bowl_table,c_plate_grip,c_plate_other,rest_run,lifted,finger_opening,belt_mode(0 none;1 position+velocity;2 velocity),bowl_speed,c_bowl_any_support')
        if A.mtrace: rows[-1]['mtr']=MTR
        if A.stage: rows[-1]['st']=MSUC.log; rows[-1]['st_cols']=RV.COLS; rows[-1]['st_why']=MSUC.why
        if A.stay and A.after: rows[-1]['after']=dict(t_succ=MSUC.xk, n=len(MSUC.xlog), log=MSUC.xlog, frames_t=MSUC.xft)
        if A.stay and A.after and A.e58_frames: os.makedirs(A.e58_frames,exist_ok=True); np.savez_compressed(os.path.join(A.e58_frames,os.path.basename(A.out)[:-5]+f'_e{ep}.npz'),fr=np.stack(MSUC.xf) if MSUC.xf else np.zeros(1),t=np.array(MSUC.xft),t_succ=-1 if MSUC.xk is None else MSUC.xk)
        rows[-1]['age']=AGE; rows[-1]['arr']=[list(map(int,x)) for x in E33['arr']];rows[-1]['dd_asked']=(DD[:] if A.dauto else [A.d]*len(E33['arr']))
        if A.vid and VD: np.savez_compressed(A.vid+f'_e{ep}.npz',fr=np.stack([x[1] for x in VD]),t=np.array([x[0] for x in VD]),k=np.array([x[2] for x in VD]),lifted=np.array([x[3] for x in VD]))
        if A.sheet and SH: np.savez_compressed(A.sheet+f'_e{ep}.npz',fr=np.stack([x[1] for x in SH]),t=np.array([x[0] for x in SH]),px=np.array([x[2] for x in SH]),k=np.array([x[3] for x in SH]))
        if A.stage and A.pas: rows[-1]['p8']=dict(angle=getattr(MB,'angle',None),E=getattr(MB,'E',None),F=getattr(MB,'F',None),wait=getattr(MB,'wait',None),t_go=getattr(MB,'t_go',None),t_exit=getattr(MB,'t_exit',None),t_far=getattr(MB,'t_far',None),t_lift_sub=getattr(MB,'t_lift_sub',None),n_full=len(MB.full) if hasattr(MB,'full') else None,off_end=float(MB.off),phase=getattr(MB,'phase',None),miss=bool(getattr(MSUC,'miss',False)),t_miss=getattr(MSUC,'t_miss',None),k_end=MSUC.k,lifted=MSUC.lifted,t_lifted=MSUC.t_lifted)
        if A.stay: rows[-1]['stay']=dict(acc={str(k_):v_ for k_,v_ in MSUC.acc.items()},breaks=MSUC.breaks,rel=[[x_['k'],round(x_['off'],4),round(x_['tilt'],2)] for x_ in MSUC.snaps if x_['kind']=='rel'])
        if A.snaps: import pickle; os.makedirs(A.snaps,exist_ok=True); pickle.dump(dict(task=A.task,init=A.init0+ep,seed=A.seed+ep,src=os.path.basename(A.out)[:-5],trial=0,snaps=MSUC.snaps),open(os.path.join(A.snaps,os.path.basename(A.out)[:-5]+f'_e{ep}.pkl'),'wb'))
        if A.e41_frames: os.makedirs(A.e41_frames,exist_ok=True); np.savez_compressed(os.path.join(A.e41_frames,os.path.basename(A.out)[:-5]+f'_e{ep}.npz'),fr=np.stack([x_[1] for x_ in MSUC.fr]),t=np.array([x_[0] for x_ in MSUC.fr]),run=MSUC.run,ok=MSUC.ok)
    if A.trace: rows[-1]['fin_all']={k_:[round(float(x),4) for x in R.sim.data.body_xpos[R.obj_body_id[k_]]] for k_ in R.obj_body_id}  # E-0015: final position of every object (placement of a non-target bowl)
    if A.trace: rows[-1].update(rise={k_:round(OZ[k_]-OZ0[k_],4) for k_ in OZ0},first_close=FCL,target=name,tr=TR,poi={k:[round(float(x),4) for x in R.sim.data.body_xpos[R.obj_body_id[k]]] for k in R.obj_of_interest if k in R.obj_body_id},z0=round(float(z0),4))
    if A.rtraj: rows[-1]['tr2']=TR2; rows[-1]['armnom']=int(A.armnom)
if A.rlrec: np.savez(A.rlrec,img=np.stack(RL['img']),st=np.stack(RL['st']),a0=np.stack(RL['a0']),act=np.stack(RL['act']),ep=np.array(RL['ep']),t=np.array(RL['t']),ok=np.array([r['ok'] for r in rows]),excl=np.array([r['t_lift'] is not None and r['t_lift']<30 for r in rows]),task=A.task,desc=desc)
if A.feat_pair and FP: np.savez(A.feat_pair,hef=np.stack([x[0] for x in FP]),flt=np.stack([x[1] for x in FP]),state=np.stack([x[2] for x in FP]))
if A.rec: np.savez(A.rec,**({'lbl':np.stack(REC['lbl'])} if REC.get('lbl') else {}),**({k:np.stack(REC[k]) for k in ('rF','rlbl','rix','rd')} if REC.get('rF') else {}),**({'tk':np.array(REC['tk'])} if REC.get('tk') else {}),**({'tg':np.stack(REC['tg'])} if REC.get('tg') else {}),**({'lbl2':np.stack(REC['lbl2']),'l2t':np.array(REC['l2t'])} if REC.get('lbl2') else {}),**({k:np.stack(REC[k]) for k in ('xq','tq','vq','aq')} if REC.get('vq') else {}),F=np.stack(REC['F']),st=np.stack(REC['st']),act=np.stack(REC['act']),ep=np.array(REC['ep']),ok=np.array([r['ok'] for r in rows]),task=A.task,desc=desc,xinst=(A.xinst or ''))
if A.frames: np.savez_compressed(A.frames,fr=np.stack(FR),ok=rows[0]['ok'],t_ok=rows[0]['t_ok'] or -1)
A.dev=_dev_req
if A.policy=='pi': A.ckpt=A.ckpt or os.environ.get('PI_HEAD','')  # board runs: record the head file the Pi server loaded (chain exports PI_HEAD; Codex audit 2026-12-01)
PROF['t_end']=time.time()
if os.environ.get('E40_DUMP') and getattr(P,'dump',None): np.savez_compressed(os.path.join(os.environ['E40_DUMP'],os.path.basename(A.out)[:-5]+'.npz'),**{k:np.stack([d_[k] for d_ in P.dump]) for k in P.dump[0]})
if os.environ.get('E31_ACTS')=='1' and getattr(P,'acts',None): np.save(A.out.replace('.json','.act.npy'),np.stack(P.acts))
import subprocess as _sp; _gc=_sp.run(['bash',os.path.join(os.path.dirname(os.path.abspath(__file__)),'gpu_ok.sh'),os.environ.get('E38_GL','0')]).returncode  # E-0038: no output if the GPU is gone (episodes after the loss are not failures)
if _gc: print('GPU_LOST: output not written',flush=True); os._exit(75)
_fo=open(A.out+'.tmp','w'); json.dump(dict(runtime=getattr(P,'rt',None),e40_noise=os.environ.get('E40_NOISE'),prof=PROF,prof_dec=getattr(P,'prof',None),args=vars(A),desc=desc,pi_ms=getattr(P,'ms',None),rows=rows,rate=float(np.mean([r['ok'] for r in rows]))),_fo); _fo.close(); os.replace(A.out+'.tmp',A.out); print('RATE',np.mean([r['ok'] for r in rows]))
