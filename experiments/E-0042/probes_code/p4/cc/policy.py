# E-0042: the LIBERO-10 head (t2_l10_dagger3bcall.pt) as in rt_gate/rt_eval_exp.py class SpP (features, normalisation, 4 Euler steps), without its options.
import os, sys, numpy as np, torch
S = '/SSD/dl_imp_vla'; PR = '/NAS/SJ/POSTECH/dl_imp/project'; os.environ['MODE'] = 'flow'; sys.path[:0] = [PR + '/vla_gate', PR + '/enc_sweep']
CKPT = os.environ.get('P4CKPT', 't2_l10_dagger3bcall.pt'); NFE = 4; KEYS = ('observation.images.image', 'observation.images.image2')
from lerobot.envs.utils import preprocess_observation
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env_pre_post_processors
pre, _ = make_env_pre_post_processors(LiberoEnv(task='libero_10', task_ids=[0], observation_height=256, observation_width=256), None)
def observation(pix, rs):
    """pix: {agentview, robot0_eye_in_hand} uint8 in benchmark orientation; rs: (eef pos, eef quat, finger qpos)."""
    return pre(preprocess_observation({'pixels': {'image': pix['agentview'][None], 'image2': pix['robot0_eye_in_hand'][None]}, 'robot_state': {'eef': {'pos': rs[0][None], 'quat': rs[1][None], 'mat': np.eye(3)[None]}, 'gripper': {'qpos': rs[2][None], 'qvel': np.zeros((1, 2))}, 'joints': {'pos': np.zeros((1, 7)), 'vel': np.zeros((1, 7))}}}))
class Head:
    H = 16
    def __init__(s, desc, dev):
        from train_sp import SpPolicy; from enc import trunk; import open_clip
        C = torch.load(f'{S}/ckpt/{CKPT}', weights_only=False, map_location='cpu'); s.C = C; s.dev = dev; s.H = C['H']; s.p = SpPolicy(H=s.H, w=C['w'], blocks=C['blocks'], tsa=C['tsa'], state=8).eval()
        m, _, _ = open_clip.create_model_and_transforms('RN50', pretrained='openai', device=dev); m.eval(); tok = open_clip.get_tokenizer('RN50'); s.enc_txt = lambda d: torch.nn.functional.normalize(m.encode_text(tok([d]).to(dev)).float(), dim=-1)
        with torch.no_grad(): s.txt = s.enc_txt(desc)
        s.trunk, s.size, G, s._m = trunk(C['feat'], dev); y, x = torch.meshgrid(torch.linspace(-1, 1, G), torch.linspace(-1, 1, G), indexing='ij'); s.p.xy = torch.stack([x.flatten(), y.flatten()], -1)
        s.p.load_state_dict(C['sd']); s.p.to(dev); Z = np.load(f"{S}/feat/{C['feat']}_pca.npz"); s.P = torch.tensor(Z['P'], device=dev); s.mu = torch.tensor(Z['mu'], device=dev); s.sm, s.ss, s.amin, s.amax = [torch.tensor(C[k]) for k in ('smean', 'sstd', 'amin', 'amax')]
        s.mean = torch.tensor([0.48145466, 0.4578275, 0.40821073], device=dev).view(1, 3, 1, 1); s.std = torch.tensor([0.26862954, 0.26130258, 0.27577711], device=dev).view(1, 3, 1, 1)
    def prep(s, x): return (torch.nn.functional.interpolate(x.float().to(s.dev), size=(s.size, s.size), mode='bicubic', align_corners=False, antialias=True).clamp(0, 1) - s.mean) / s.std
    def feat(s, o):
        r = []
        with torch.no_grad():
            for k in KEYS: h = s.trunk(s.prep(o[k].float())).float(); h = h.permute(0, 2, 3, 1).reshape(1, -1, h.shape[1]); r.append((h - s.mu) @ s.P / s.C['Is'])
        return torch.stack(r, 1)
    def inputs(s, o1, o0): return torch.stack([s.feat(o1), s.feat(o0)], 1), torch.stack([((o['observation.state'] - s.sm) / s.ss).to(s.dev) for o in (o1, o0)], 1)
    def sample(s, img, st, n=1, seed=None):
        """n chunks (n, 16, 7) in environment units; seed=None draws from the running torch stream."""
        if seed is not None: torch.manual_seed(seed)
        with torch.no_grad(): a = s.p.act(img.repeat(n, 1, 1, 1, 1), st.repeat(n, 1, 1), s.txt.repeat(n, 1), steps=NFE).cpu()
        return ((a + 1) / 2 * (s.amax - s.amin) + s.amin).numpy()
    def plan(s, o1, o0, seed=None): return s.sample(*s.inputs(o1, o0), 1, seed)[0]
