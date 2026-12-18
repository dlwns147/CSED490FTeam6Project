# Sanity 2: the two pictures of a copied state differ only by the perturbation, and drawing leaves the physics unchanged.
# sanity_pics.py SMOKE_DIR OUT_DIR FRAMES CELL...   Replays the logged actions of the PP episode (init 10) and draws both views at FRAMES spread steps.
#  Sensor: P before corruption = C, pixel for pixel (both cameras).   Camera: wrist P = C; third-person P drawn from C's camera pose = C.
#  Background: same geometry (segmentation equal, both cameras); pixel difference on surfaces whose material and texture are the same in both scenes, and on the changed ones.
import sys, os, json, numpy as np, mujoco
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from scene import Scene, CAMS, HW, FAM
src, out, nf = sys.argv[1], sys.argv[2], int(sys.argv[3]); os.makedirs(out, exist_ok=True)
H = lambda S: b''.join(np.array(getattr(S.R.sim.data._data, k)).tobytes() for k in ('qpos', 'qvel', 'qacc', 'qacc_warmstart', 'ctrl', 'qfrc_applied', 'xpos', 'xquat', 'geom_xpos', 'geom_xmat', 'site_xpos', 'cam_xpos', 'light_xpos', 'efc_force')) + S.R.sim.model._model.site_rgba.tobytes() + S.R.sim.model._model.cam_pos.tobytes()
def seg(S, t, v, c):
    R = S.env(v); m = R.sim.model._model; cx = R.sim._render_context_offscreen; mujoco.mj_camlight(m, S.snap[t][0]); cx.gl_ctx.make_current(); cx.cam.type = mujoco.mjtCamera.mjCAMERA_FIXED; cx.cam.fixedcamid = R.sim.model.camera_name2id(c); vp = mujoco.MjrRect(0, 0, HW, HW)
    mujoco.mjv_updateScene(m, S.snap[t][0], cx.vopt, cx.pert, cx.cam, mujoco.mjtCatBit.mjCAT_ALL, cx.scn); cx.scn.flags[mujoco.mjtRndFlag.mjRND_SEGMENT] = cx.scn.flags[mujoco.mjtRndFlag.mjRND_IDCOLOR] = 1; mujoco.mjr_render(viewport=vp, scn=cx.scn, con=cx.con); cx.scn.flags[mujoco.mjtRndFlag.mjRND_SEGMENT] = cx.scn.flags[mujoco.mjtRndFlag.mjRND_IDCOLOR] = 0
    im = np.empty((HW, HW, 3), np.uint8); mujoco.mjr_readPixels(rgb=im, depth=None, viewport=vp, con=cx.con); s = im.astype(int) @ np.array([1, 256, 65536])
    lut = np.full(cx.scn.ngeom + 2, -1); [lut.__setitem__(cx.scn.geoms[i].segid + 1, cx.scn.geoms[i].objid if cx.scn.geoms[i].objtype == mujoco.mjtObj.mjOBJ_GEOM else -2) for i in range(cx.scn.ngeom) if cx.scn.geoms[i].segid != -1]; return lut[np.minimum(s, len(lut) - 1)]
def same_geoms(S):
    def sig(m, g):
        k = m.geom_matid[g]; tx = [] if k < 0 else [i for i in np.atleast_1d(m.mat_texid[k]) if i >= 0]
        ts = [bytes(m.tex_data[m.tex_adr[i]:m.tex_adr[i] + m.tex_height[i] * m.tex_width[i] * m.tex_nchannel[i]]) for i in tx]; return (m.geom_rgba[g].tobytes(), k >= 0 and (m.mat_rgba[k].tobytes(), m.mat_texrepeat[k].tobytes(), m.mat_specular[k], m.mat_reflectance[k], m.mat_emission[k], m.mat_shininess[k]), [hash(t) for t in ts])
    a, b = S.P.env.sim.model._model, S.C.env.sim.model._model; return np.array([sig(a, g) == sig(b, g) for g in range(a.ngeom)])
res = []
for c in map(int, sys.argv[4:]):
    S = Scene(c); Z = np.load(f'{src}/c{c}_i10_PP.npz'); J = json.load(open(f'{src}/c{c}_i10_PP.json')); S.reset(10, J['seed']); n = len(Z['act']); pick = set(np.linspace(0, n - 2, nf).astype(int).tolist()); fam = FAM(c); same = same_geoms(S) if fam == 'Background' else None; rows = []; dev = 0.0
    for t in range(n - 1):
        dev = max(dev, float(np.abs(S.state()['hand'] - Z['hand'][t]).max()))
        if t in pick:
            h = H(S); p, q, p0 = S.draw(t, 'P', 123 + t), S.draw(t, 'C', 1), S.draw(t, 'P'); r = dict(cell=c, family=fam, t=t, agent_diff=float(np.abs(p[CAMS[0]].astype(int) - q[CAMS[0]]).mean()), wrist_diff=float(np.abs(p[CAMS[1]].astype(int) - q[CAMS[1]]).mean()))
            if fam == 'Sensor': r['before_corruption_equal'] = all(np.array_equal(p0[k], q[k]) for k in CAMS); r['same_seed_same_picture'] = np.array_equal(S.draw(t, 'P', 123 + t)[CAMS[0]], p[CAMS[0]])
            if fam == 'Camera':
                m, m2 = S.P.env.sim.model._model, S.C.env.sim.model._model; i = S.P.env.sim.model.camera_name2id(CAMS[0]); o = m.cam_pos[i].copy(), m.cam_quat[i].copy(); r['camera_moved_cm'] = round(100 * float(np.linalg.norm(m.cam_pos[i] - m2.cam_pos[i])), 1); m.cam_pos[i], m.cam_quat[i] = m2.cam_pos[i], m2.cam_quat[i]; r['equal_from_clean_pose'] = np.array_equal(S.draw(t, 'P')[CAMS[0]], q[CAMS[0]]); m.cam_pos[i], m.cam_quat[i] = o; r['wrist_equal'] = np.array_equal(p[CAMS[1]], q[CAMS[1]])
            if fam == 'Background':
                for k, cm in zip(('agent', 'wrist'), CAMS):
                    a, b = seg(S, t, 'P', cm), seg(S, t, 'C', cm); ok = (a >= 0) & same[np.maximum(a, 0)]; d = np.abs(p[cm].astype(int) - q[cm]).mean(-1); r[k + '_geometry_equal'] = bool(np.array_equal(a, b)); r[k + '_diff_same_surfaces'] = float(d[ok].mean()) if ok.any() else None; r[k + '_max_same'] = float(d[ok].max()) if ok.any() else None; r[k + '_diff_changed'] = float(d[~ok].mean()) if (~ok).any() else None; r[k + '_share_changed'] = float((~ok).mean())
            r['physics_unchanged'] = H(S) == h; rows.append(r)
            if len(rows) in (2, nf - 1): Image.fromarray(np.concatenate([np.concatenate([x[k][::-1, ::-1] for k in CAMS], 1) for x in (p, q)], 1)).save(f'{out}/c{c}_t{t}.png')  # P third-person, P wrist, C third-person, C wrist
        S.step(Z['act'][t])
    print(c, fam, 'frames', len(rows), 'replay deviation from the log (m)', dev, flush=True); res += rows
json.dump(res, open(out + '/sanity_pics.json', 'w'), indent=0)
for f in ('Background', 'Camera', 'Sensor'):
    r = [x for x in res if x['family'] == f]
    if r: print(f, len(r), {k: (all(x[k] for x in r) if isinstance(r[0][k], bool) else [round(g([x[k] for x in r if x[k] is not None]), 3) for g in (min, np.mean, max)]) for k in r[0] if k not in ('cell', 'family', 't')})
