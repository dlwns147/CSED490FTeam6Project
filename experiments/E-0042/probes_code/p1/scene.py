# E-0042: the physics environment (perturbed LIBERO-Plus cell) and a second, unperturbed environment used only to draw pictures of copied states.
# Pictures are drawn lazily: the simulator's render call is replaced by a snapshot of the physics data at the moment the benchmark takes its
# camera sample (first 2 ms of each control step), so a picture drawn later from the snapshot equals the benchmark's own picture of that step.
import os, re, numpy as np, mujoco
from PIL import Image
from libero.libero import benchmark, get_libero_path
from libero.libero.envs import OffScreenRenderEnv
from libero.libero.envs import env_wrapper as EW
import robosuite.macros as macros
from phases import Hold
CAMS = ('agentview', 'robot0_eye_in_hand'); HW = 256
FAM = lambda i: 'Background' if i <= 288 else 'Camera' if 600 < i < 1100 else 'Sensor'  # for the 45 panel ids (benchmark task_classification.json)
HANDLE = {'flat_stove': ('body', '{}_button'), 'white_cabinet_bottom': ('geom', '{}_g40'), 'microwave': ('geom', '{}_g14')}  # knob hinge body, bar of the bottom drawer's handle, bar of the door handle
def corrupt(img, sev):  # ControlEnv.step of LIBERO-Plus, same dispatch; draws from the global numpy stream
    p = Image.fromarray(img)
    if sev <= 10: return EW.motion_blur(p, severity=sev)
    f, s = ((EW.gaussian_blur, 10) if sev <= 20 else (EW.zoom_blur, 20) if sev <= 30 else (EW.fog, 30) if sev <= 40 else (EW.glass_blur, 40))
    return f(p, severity=sev - s).astype(np.uint8)
class Scene:
    def __init__(s, cell):
        B = benchmark.get_benchmark_dict()['libero_10'](); tk = B.tasks[cell]; s.cell, s.name, s.desc = cell, tk.name, tk.language
        s.init = B.get_task_init_states(cell); base = re.split(r'_table_\d|_tb_\d|_view_', tk.name)[0]; D = os.path.join(get_libero_path('bddl_files'), tk.problem_folder)
        assert os.path.exists(f'{D}/{base}.bddl'), base
        k = dict(camera_heights=HW, camera_widths=HW); s.base = base
        s.P = OffScreenRenderEnv(bddl_file_name=f'{D}/{tk.bddl_file}', **k); s.P.reset()
        s.C = OffScreenRenderEnv(bddl_file_name=f'{D}/{base}.bddl', **k); s.C.reset()
        s.plain = re.search(r'\(:language\s+(.*?)\)', open(f'{D}/{base}.bddl').read(), re.S)[1].strip()  # probe p1: the sentence written in the base task's own definition
        s.nprop = {e: len(s.env(e).object_property_initializers) for e in 'PC'}; s.sev = s.P.noise; assert s.C.noise == 0
        s.snap = {}; s.nrend = 0
    def env(s, v): return (s.P if v == 'P' else s.C).env
    def reset(s, init, seed, native=False):
        """As LiberoEnv.reset in a fresh process: seed, reset, set the initial state, 10 no-op steps. native=True leaves the benchmark's own pictures and corruption on."""
        np.random.seed(seed)
        for v, e in (('C', s.C), ('P', s.P)):  # the benchmark's list of joint samplers grows at every reset and shifts the fixture draws: cut it back to its length in a fresh process
            del e.env.object_property_initializers[s.nprop[v]:]; e.env.horizon = 10 ** 8; e.seed(seed)
            if v == 'P': e.noise = s.sev if native else 0
            s.env(v).sim._render_context_offscreen.gl_ctx.make_current(); e.reset()
        s.R = s.P.env; s.native = native; s.snap = {}; s.cur = None; s._r0 = s.R.sim.render; s.R.sim.render = s._hook; s.compare_models()
        raw = s.P.set_init_state(s.init[init % len(s.init)])
        for _ in range(10): raw, *_ = s.P.step([0, 0, 0, 0, 0, 0, -1])
        for r in s.R.robots: r.controller.use_delta = True
        s.setup(); s.t = 0; s._keep(raw); return raw
    def _hook(s, **kw):
        if kw.get('camera_name') == CAMS[0]:
            m, d = s.R.sim.model._model, s.R.sim.data._data; D = s._spare() ; mujoco.mj_copyData(D, m, d); s.cur = (D, m.site_rgba.copy())
        if s.native: s.R.sim._render_context_offscreen.gl_ctx.make_current(); return s._r0(**kw)
        return np.zeros((kw['height'], kw['width'], 3), np.uint8)
    def _spare(s):
        s.pool = [x for x in getattr(s, 'pool', []) if x[0] is s.R.sim.model._model] or [(s.R.sim.model._model, mujoco.MjData(s.R.sim.model._model)) for _ in range(6)]
        used = {id(v[0]) for v in s.snap.values()} | ({id(s.cur[0])} if s.cur else set()); return next(d for _, d in s.pool if id(d) not in used)
    def _keep(s, raw): s.snap[s.t] = s.cur; s.cur = None; [s.snap.pop(k) for k in list(s.snap) if k < s.t - 2]
    def step(s, act):
        raw, _, done, _ = s.P.step(act); s.t += 1; s._keep(raw); return raw, bool(done)
    def draw(s, t, v, seed=None):
        """Pictures of step t in view v, benchmark orientation: {agentview, wrist}. Sensor corruption (view P, third-person picture only) from its own stream (seed)."""
        D, rgba = s.snap[t]; R = s.env(v); m = R.sim.model._model; cx = R.sim._render_context_offscreen; out = {}; old = m.site_rgba.copy(); m.site_rgba[:] = rgba; mujoco.mj_camlight(m, D); cx.gl_ctx.make_current()
        for c in CAMS:
            cx.cam.type = mujoco.mjtCamera.mjCAMERA_FIXED; cx.cam.fixedcamid = R.sim.model.camera_name2id(c); vp = mujoco.MjrRect(0, 0, HW, HW)
            mujoco.mjv_updateScene(m, D, cx.vopt, cx.pert, cx.cam, mujoco.mjtCatBit.mjCAT_ALL, cx.scn); mujoco.mjr_render(viewport=vp, scn=cx.scn, con=cx.con)
            im = np.empty((HW, HW, 3), np.uint8); mujoco.mjr_readPixels(rgb=im, depth=None, viewport=vp, con=cx.con); out[c] = im[::{'opengl': 1, 'opencv': -1}[macros.IMAGE_CONVENTION]].copy(); s.nrend += 1
        m.site_rgba[:] = old
        if v == 'P' and s.sev and seed is not None:
            st = np.random.get_state(); np.random.seed(seed); out[CAMS[0]] = np.asarray(corrupt(out[CAMS[0]], s.sev)); np.random.set_state(st)
        return out
    def compare_models(s):
        """Physics models of the two environments: which arrays differ (must be pictures only: textures, materials, cameras)."""
        a, b = s.R.sim.model._model, s.C.env.sim.model._model; diff = {}
        for k in dir(a):
            if k.startswith('_') or k in ('names', 'paths', 'vis', 'stat', 'opt', 'signature', 'text_data', 'tuple_data', 'name_numericadr', 'names_map', 'ptr', 'buffer', 'nbuffer', 'nnames', 'npaths', 'nnames_map'): continue
            try: x, y = getattr(a, k), getattr(b, k)
            except Exception: continue
            if isinstance(x, np.ndarray):
                if x.shape != y.shape: diff[k] = 'shape'
                elif not np.array_equal(x, y): diff[k] = float(np.abs(x.astype(float) - y.astype(float)).max())
            elif isinstance(x, (int, float)) and x != y: diff[k] = (x, y)
        s.modeldiff = diff; ok = re.compile(r'^(n?tex|n?mat|cam_|geom_matid|geom_rgba|name_|light_|n?text|ngeom_unused)'); s.physdiff = {k: v for k, v in diff.items() if not ok.match(k)}
        assert all(getattr(a, n) == getattr(b, n) for n in ('nq', 'nv', 'nbody', 'ngeom', 'nsite', 'ncam', 'nlight', 'nmesh')), 'the two scenes have different sizes'
        nm = lambda M, n, t: [mujoco.mj_id2name(M, t, i) for i in range(n)]
        for n, t in (('ngeom', mujoco.mjtObj.mjOBJ_GEOM), ('nbody', mujoco.mjtObj.mjOBJ_BODY), ('nsite', mujoco.mjtObj.mjOBJ_SITE), ('nq', mujoco.mjtObj.mjOBJ_JOINT)): assert nm(a, min(getattr(a, n), a.njnt if n == 'nq' else 10 ** 9), t) == nm(b, min(getattr(b, n), b.njnt if n == 'nq' else 10 ** 9), t), n
    # ---- goals -------------------------------------------------------------------------------------------------------------------------------
    def setup(s):
        R = s.R; s.goals = [list(g) for g in R.parsed_problem['goal_state']]; s.ob = []; s.fx = []; s.jn = []; s.hold = None
        for g in s.goals:
            if g[0] in ('in', 'on'): s.ob.append(dict(g=g, name=g[1], dest=g[2], disc=g[2] not in R.object_sites_dict))
            else:
                key = next(k for k in HANDLE if g[1].startswith(k) or (k == 'white_cabinet_bottom' and g[1].startswith('white_cabinet') and 'bottom' in g[1])); fn = g[1].replace('_bottom_region', ''); kind, pat = HANDLE[key]; nm = pat.format(fn)
                j = {'flat_stove': f'{fn}_button', 'white_cabinet_bottom': f'{fn}_bottom_level', 'microwave': f'{fn}_microjoint'}[key]; s.fx.append(dict(g=g, kind=kind, id=(R.sim.model.body_name2id if kind == 'body' else R.sim.model.geom_name2id)(nm), name=nm, joint=j)); s.jn.append(R.sim.model.get_joint_qpos_addr(j))
        s.gr = R.robots[0].gripper; s.eef = R.robots[0].eef_site_id; s.gq = R.robots[0]._ref_gripper_joint_pos_indexes
    def state(s):
        """Everything the phase rule and the logs need, from the simulator state after the last step. Call once per step (Hold keeps a short memory)."""
        R, d = s.R, s.R.sim.data; o = []; f = []; q = d.qpos[s.gq]; op = float(q[0] - q[1]); hand = d.site_xpos[s.eef].copy(); s.hold = s.hold or [Hold() for _ in s.ob]
        for x, H in zip(s.ob, s.hold):
            b = R.obj_body_id[x['name']]; touch = bool(R._check_grasp(gripper=s.gr, object_geoms=R.get_object(x['name']))); held = H(touch, op, d.body_xpos[b], hand); pred = bool(R._eval_predicate(x['g']))
            if x['disc']: c = d.body_xpos[R.obj_body_id[x['dest']]]; ax = np.zeros((2, 3)); half = [0.03, -1, -1]
            else: c = d.get_site_xpos(x['dest']); ax = np.asarray(d.get_site_xmat(x['dest']))[:2]; half = np.asarray(R.object_sites_dict[x['dest']].size, float)
            o.append(dict(pos=d.body_xpos[b].copy(), quat=d.body_xquat[b].copy(), xy=d.body_xpos[b][:2].copy(), touch=touch, held=held, pred=pred, deliv=pred and not held, dpos=np.array(c), c=np.array(c[:2]), ax=np.array(ax), half=np.array(half, float)))
        for x in s.fx:
            p = (d.body_xpos if x['kind'] == 'body' else d.geom_xpos)[x['id']]; f.append(dict(pos=p.copy(), xy=p[:2].copy(), done=bool(R._eval_predicate(x['g']))))
        return dict(hand=hand, handq=d.site_xmat[s.eef].copy(), opening=op, fing=np.array(q), objs=o, fixt=f, joint=np.array([d.qpos[a] for a in s.jn]))
