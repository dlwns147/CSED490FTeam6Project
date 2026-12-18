# p4 shared: the rollouts' environment (lerobot LiberoEnv, standard LIBERO), reset exactly as rt_eval_e33.py (init0+ep, seed+ep), optional camera orbit exactly as its --campose.
import os, sys, numpy as np, mujoco
import robosuite.macros as macros
S = '/SSD/dl_imp_vla'; PR = '/NAS/SJ/POSTECH/dl_imp/project'; os.environ['MODE'] = 'flow'; sys.path[:0] = [PR + '/vla_gate', PR + '/enc_sweep']
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env, make_env_pre_post_processors; from lerobot.envs.utils import preprocess_observation
class Roll:
    def __init__(s, task, suite='libero_10'):
        cfg = LiberoEnv(task=suite, task_ids=[task], observation_height=256, observation_width=256); s.env = make_env(cfg, n_envs=1)[suite][task]; s.pre, _ = make_env_pre_post_processors(cfg, None)
        s.w = s.env.envs[0]; s.R = s.w._env.env; s.R.horizon = 10 ** 8; s.task = task
        s.snap = {}; s.cur = None; s.t = 0; s.last = None; cls = type(s.R.sim)
        if not hasattr(Roll, '_orig_render'): Roll._orig_render = cls.render
        Roll._active = s; cls.render = lambda sim, *a, **kw: Roll._active._hook(sim, *a, **kw)  # class level: the sim a hard reset builds is hooked too
        s.cid = s.R.sim.model.camera_name2id('agentview'); s.p0 = s.R.sim.model.cam_pos[s.cid].copy(); s.q0 = s.R.sim.model.cam_quat[s.cid].copy()
    def _hook(s, sim, *a, **kw):
        """The benchmark's own render call, replaced by a snapshot of the physics data at that moment (as probes_code/p1/scene.py): a picture drawn later from the snapshot equals the benchmark's picture of that step."""
        cam = kw.get('camera_name', a[2] if len(a) > 2 else None); h = kw.get('height', a[1] if len(a) > 1 else 256); w_ = kw.get('width', a[0] if len(a) > 0 else 256)
        if cam == 'agentview':
            m, d = sim.model._model, sim.data._data; D = s._spare(sim); mujoco.mj_copyData(D, m, d); s.cur = (D, m.site_rgba.copy())
        return np.zeros((h, w_, 3), np.uint8) if not kw.get('depth') else (np.zeros((h, w_, 3), np.uint8), np.zeros((h, w_), np.float32))
    def _spare(s, sim):
        m = sim.model._model; s.pool = [x for x in getattr(s, 'pool', []) if x[0] is m] or [(m, mujoco.MjData(m)) for _ in range(6)]
        used = {id(v[0]) for v in s.snap.values()} | ({id(s.cur[0])} if s.cur else set()); return next(d for _, d in s.pool if id(d) not in used)
    def keep(s):
        s.snap[s.t] = s.cur; s.cur = None; [s.snap.pop(k) for k in list(s.snap) if k < s.t - 2]
    def step(s, act):
        obs, *_ = s.env.step(act[None].astype(np.float32)); s.t += 1; s.keep(); s.last = obs; return obs
    def draw_snap(s, t, cams=('agentview',)):
        """Pictures of the state at step t from the current camera model, benchmark orientation (uint8 HxWx3 per camera)."""
        D, rgba = s.snap[t]; m = s.R.sim.model._model; cx = s.R.sim._render_context_offscreen; out = {}; old = m.site_rgba.copy(); m.site_rgba[:] = rgba; mujoco.mj_camlight(m, D); cx.gl_ctx.make_current()
        for c in cams:
            cx.cam.type = mujoco.mjtCamera.mjCAMERA_FIXED; cx.cam.fixedcamid = s.R.sim.model.camera_name2id(c); vp = mujoco.MjrRect(0, 0, 256, 256)
            mujoco.mjv_updateScene(m, D, cx.vopt, cx.pert, cx.cam, mujoco.mjtCatBit.mjCAT_ALL, cx.scn); mujoco.mjr_render(viewport=vp, scn=cx.scn, con=cx.con)
            im = np.empty((256, 256, 3), np.uint8); mujoco.mjr_readPixels(rgb=im, depth=None, viewport=vp, con=cx.con); out[c] = im[::{'opengl': 1, 'opencv': -1}[macros.IMAGE_CONVENTION]].copy()
        m.site_rgba[:] = old; return out
    def proc_pics(s, pics, obs=None):
        """Processed observation (same path as live) with the given pictures in place of the (empty) ones of obs."""
        o = dict(obs if obs is not None else s.last); px = dict(o['pixels'])
        if 'agentview' in pics: px['image'] = pics['agentview'][None]
        if 'robot0_eye_in_hand' in pics: px['image2'] = pics['robot0_eye_in_hand'][None]
        o['pixels'] = px; return s.proc(o)
    def _free(s, n):
        try: return isinstance(s.R.sim.model.get_joint_qpos_addr(s.R.get_object(n).joints[-1]), tuple) and n in s.R.obj_body_id
        except Exception: return False
    def reset(s, init, seed):
        s.w.init_state_id = init; s.snap = {}; s.cur = None; s.t = 0; s.pool = []
        obs, _ = s.env.reset(seed=[seed]); s.R = s.w._env.env; s.set_cam(None); s.keep(); s.last = obs; s.R.horizon = 10 ** 8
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
