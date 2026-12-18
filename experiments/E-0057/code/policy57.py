# E-0057: the E-0042 p4 policy path (policy.py) with the head chosen by an argument, the instruction set per unit, and the four Euler updates' norms returned.
import os, sys, numpy as np, torch
S = '/SSD/dl_imp_vla'; PR = '/NAS/SJ/POSTECH/dl_imp/project'; os.environ['MODE'] = 'flow'; sys.path[:0] = [PR + '/vla_gate', PR + '/enc_sweep']
NFE = 4; KEYS = ('observation.images.image', 'observation.images.image2')
from lerobot.envs.utils import preprocess_observation
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env_pre_post_processors
pre, _ = make_env_pre_post_processors(LiberoEnv(task='libero_10', task_ids=[0], observation_height=256, observation_width=256), None)
def observation(pix, rs):  # identical to E-0042 policy.observation
    return pre(preprocess_observation({'pixels': {'image': pix['agentview'][None], 'image2': pix['robot0_eye_in_hand'][None]}, 'robot_state': {'eef': {'pos': rs[0][None], 'quat': rs[1][None], 'mat': np.eye(3)[None]}, 'gripper': {'qpos': rs[2][None], 'qvel': np.zeros((1, 2))}, 'joints': {'pos': np.zeros((1, 7)), 'vel': np.zeros((1, 7))}}}))
_CLIP = {}
class Head:
    def __init__(s, ckpt, dev):
        from train_sp import SpPolicy; from enc import trunk; import open_clip
        C = torch.load(f'{S}/ckpt/{ckpt}', weights_only=False, map_location='cpu'); s.C = C; s.dev = dev; s.ckpt = ckpt; s.H = C['H']; s.p = SpPolicy(H=s.H, w=C['w'], blocks=C['blocks'], tsa=C['tsa'], state=8).eval()
        if dev not in _CLIP:
            m, _, _ = open_clip.create_model_and_transforms('RN50', pretrained='openai', device=dev); m.eval(); _CLIP[dev] = (m, open_clip.get_tokenizer('RN50'))
        m, s.tok = _CLIP[dev]; s.enc_txt = lambda d: torch.nn.functional.normalize(m.encode_text(s.tok([d]).to(dev)).float(), dim=-1)
        s.trunk, s.size, G, s._m = trunk(C['feat'], dev); y, x = torch.meshgrid(torch.linspace(-1, 1, G), torch.linspace(-1, 1, G), indexing='ij'); s.p.xy = torch.stack([x.flatten(), y.flatten()], -1)
        s.p.load_state_dict(C['sd']); s.p.to(dev); Z = np.load(f"{S}/feat/{C['feat']}_pca.npz"); s.P = torch.tensor(Z['P'], device=dev); s.mu = torch.tensor(Z['mu'], device=dev); s.sm, s.ss, s.amin, s.amax = [torch.tensor(C[k]) for k in ('smean', 'sstd', 'amin', 'amax')]
        s.mean = torch.tensor([0.48145466, 0.4578275, 0.40821073], device=dev).view(1, 3, 1, 1); s.std = torch.tensor([0.26862954, 0.26130258, 0.27577711], device=dev).view(1, 3, 1, 1)
    def set_text(s, desc):
        with torch.no_grad(): s.txt = s.enc_txt(desc)
        ids = s.tok([desc])[0].tolist(); s.token_ids = ids; s.n_tokens = int(sum(1 for i in ids if i != 0)); return s.token_ids
    def prep(s, x): return (torch.nn.functional.interpolate(x.float().to(s.dev), size=(s.size, s.size), mode='bicubic', align_corners=False, antialias=True).clamp(0, 1) - s.mean) / s.std
    def feat(s, o):
        r = []
        with torch.no_grad():
            for k in KEYS: h = s.trunk(s.prep(o[k].float())).float(); h = h.permute(0, 2, 3, 1).reshape(1, -1, h.shape[1]); r.append((h - s.mu) @ s.P / s.C['Is'])
        return torch.stack(r, 1)
    def inputs(s, o1, o0): return torch.stack([s.feat(o1), s.feat(o0)], 1), torch.stack([((o['observation.state'] - s.sm) / s.ss).to(s.dev) for o in (o1, o0)], 1)
    def plan(s, o1, o0, seed=None):
        """(chunk (16, 7) in environment units, norms of the four Euler updates (normalised action units), first-step update)."""
        img, st = s.inputs(o1, o0)
        if seed is not None: torch.manual_seed(seed)
        P = s.p
        with torch.no_grad():  # SpPolicy.act (MODE flow) with the update norms recorded; the same arithmetic and the same random stream
            a = torch.randn(1, P.H, P.A, device=img.device); dt = 1 / NFE; nr = []
            for i in range(NFE):
                t = torch.full((1,), i * dt, device=img.device); u = dt * P.vel(img, st, s.txt, a, t); nr.append(float(u.norm())); a = a + u
        a = a.cpu(); return ((a + 1) / 2 * (s.amax - s.amin) + s.amin).numpy()[0], nr
