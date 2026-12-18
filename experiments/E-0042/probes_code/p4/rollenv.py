# p4 shared: the rollouts' environment (lerobot LiberoEnv, standard LIBERO), reset exactly as rt_eval_e33.py (init0+ep, seed+ep), optional camera orbit exactly as its --campose.
import os, sys, numpy as np
S = '/SSD/dl_imp_vla'; PR = '/NAS/SJ/POSTECH/dl_imp/project'; os.environ['MODE'] = 'flow'; sys.path[:0] = [PR + '/vla_gate', PR + '/enc_sweep']
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env, make_env_pre_post_processors; from lerobot.envs.utils import preprocess_observation
class Roll:
    def __init__(s, task, suite='libero_10'):
        cfg = LiberoEnv(task=suite, task_ids=[task], observation_height=256, observation_width=256); s.env = make_env(cfg, n_envs=1)[suite][task]; s.pre, _ = make_env_pre_post_processors(cfg, None)
        s.w = s.env.envs[0]; s.R = s.w._env.env; s.R.horizon = 10 ** 8; s.task = task
        s.allow = set(); s._r0 = s.R.sim.render; s.R.sim.render = s._hook  # steps draw nothing; a picture is drawn only for the cameras in s.allow (the benchmark's render call, unchanged, for those)
        qa = s.R.robots[0]._ref_joint_pos_indexes; s.cid = s.R.sim.model.camera_name2id('agentview'); s.p0 = s.R.sim.model.cam_pos[s.cid].copy(); s.q0 = s.R.sim.model.cam_quat[s.cid].copy()
    def _hook(s, *a, **kw):
        cam = kw.get('camera_name', a[2] if len(a) > 2 else None); h = kw.get('height', a[1] if len(a) > 1 else 256); w_ = kw.get('width', a[0] if len(a) > 0 else 256)
        if cam in s.allow: return s._r0(*a, **kw)
        return np.zeros((h, w_, 3), np.uint8) if not kw.get('depth') else (np.zeros((h, w_, 3), np.uint8), np.zeros((h, w_), np.float32))
    def draw(s, cams):
        """processed observation of the current state with the given cameras drawn (the others are zeros)."""
        s.allow = set(cams)
        try: return s.proc(s.rerender())
        finally: s.allow = set()
    def _free(s, n):
        try: return isinstance(s.R.sim.model.get_joint_qpos_addr(s.R.get_object(n).joints[-1]), tuple) and n in s.R.obj_body_id
        except Exception: return False
    def reset(s, init, seed):
        s.w.init_state_id = init; s.set_cam(None); obs, _ = s.env.reset(seed=[seed])
        c = [n for n in s.R.obj_of_interest if s._free(n)] or [n for n in s.R.objects_dict if s._free(n)]; qa = s.R.sim.model.get_joint_qpos_addr(s.R.get_object(c[0]).joints[-1])[0]; s.z0 = float(s.R.sim.data.qpos[qa + 2]); return obs
    def set_cam(s, th_dz):
        """th_dz = (theta_deg, dz) as --campose of rt_eval_e33 (orbit about the vertical axis through the point the camera looks at on the table plane z0, raise by dz); None = nominal. No physics step."""
        m = s.R.sim.model; m.cam_pos[s.cid] = s.p0; m.cam_quat[s.cid] = s.q0
        if th_dz is not None:
            th = np.deg2rad(th_dz[0]); p = s.p0.copy(); w, x, y, z = s.q0
            M = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
            f = -M[:, 2]; z0 = s.z0; L = p + ((z0 - p[2]) / f[2]) * f; Rz = np.array([[np.cos(th), -np.sin(th), 0], [np.sin(th), np.cos(th), 0], [0, 0, 1]])
            p2 = L + Rz @ (p - L); p2[2] += th_dz[1]; M2 = Rz @ M
            qw = np.sqrt(max(1e-12, 1 + M2[0, 0] + M2[1, 1] + M2[2, 2])) / 2; q = np.array([qw, (M2[2, 1]-M2[1, 2])/(4*qw), (M2[0, 2]-M2[2, 0])/(4*qw), (M2[1, 0]-M2[0, 1])/(4*qw)])
            m.cam_pos[s.cid] = p2; m.cam_quat[s.cid] = q / np.linalg.norm(q)
        s.R.sim.forward()
    def rerender(s):
        """The observation of the current state under the current camera, without a physics step (as the armnom branch of rt_eval_e33)."""
        o = s.w._format_raw_obs(s.R._get_observations(force_update=True)); return {'pixels': {k: v[None] for k, v in o['pixels'].items()}, 'robot_state': {g: {k: np.asarray(v)[None] for k, v in d.items()} for g, d in o['robot_state'].items()}}
    def proc(s, obs): return s.pre(preprocess_observation(obs))

from campose import apply as _apply
def mat_of(q):
    w, x, y, z = q; return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
def quat_of(M):
    """Shepperd's method: rotation matrix -> unit quaternion (w, x, y, z), stable for every rotation."""
    t = np.trace(M)
    if t > 0: s = np.sqrt(t + 1) * 2; q = [s / 4, (M[2, 1]-M[1, 2]) / s, (M[0, 2]-M[2, 0]) / s, (M[1, 0]-M[0, 1]) / s]
    elif M[0, 0] > M[1, 1] and M[0, 0] > M[2, 2]: s = np.sqrt(1 + M[0, 0] - M[1, 1] - M[2, 2]) * 2; q = [(M[2, 1]-M[1, 2]) / s, s / 4, (M[0, 1]+M[1, 0]) / s, (M[0, 2]+M[2, 0]) / s]
    elif M[1, 1] > M[2, 2]: s = np.sqrt(1 + M[1, 1] - M[0, 0] - M[2, 2]) * 2; q = [(M[0, 2]-M[2, 0]) / s, (M[0, 1]+M[1, 0]) / s, s / 4, (M[1, 2]+M[2, 1]) / s]
    else: s = np.sqrt(1 + M[2, 2] - M[0, 0] - M[1, 1]) * 2; q = [(M[1, 0]-M[0, 1]) / s, (M[0, 2]+M[2, 0]) / s, (M[1, 2]+M[2, 1]) / s, s / 4]
    q = np.array(q); return q / np.linalg.norm(q)
import mujoco
def _cl(R): mujoco.mj_camlight(R.R.sim.model._model, R.R.sim.data._data)  # updates camera / light world poses only (sim.forward() would rewrite the solver warm start and make later steps differ)
def set_pose(R, a, b, c):
    """The agentview camera of the Plus parametrisation 'view a b c 0 0' (campose.apply, validated on the 15 measured cells), from the nominal pose of this scene; no physics step."""
    m = R.R.sim.model; M0 = mat_of(R.q0); p, M = _apply(R.p0, M0, a, b, c, 0, 0, (1, 1, 1, -1)); m.cam_pos[R.cid] = p; m.cam_quat[R.cid] = quat_of(M); _cl(R)
def set_nominal(R): m = R.R.sim.model; m.cam_pos[R.cid] = R.p0; m.cam_quat[R.cid] = R.q0; _cl(R)
Roll.set_pose = set_pose; Roll.set_nominal = set_nominal
