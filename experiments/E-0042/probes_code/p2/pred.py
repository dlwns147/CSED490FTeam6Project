# p2 steps 2-3: camera poses, known-answer test (rendered marker vs projection), target visibility, predicted displacement d per state and pair. Reads NO command (act) from any trace.
import sys, os, json, hashlib, numpy as np, mujoco
sys.path.insert(0, os.environ['E42CODE']); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *; from scene import Scene, CAMS
TR, OUT = sys.argv[1], sys.argv[2]; KEYS = ('dec', 'near', 'cause', 'opos', 'fpos', 'ne_t', 'ne_qpos', 'ne_body_pos', 'ne_body_quat', 'plan_t')
def cam(S, v):
    R = S.env(v); m, d = R.sim.model._model, R.sim.data._data; mujoco.mj_forward(m, d); k = m.cam_bodyid; cid = R.sim.model.camera_name2id(CAMS[0])
    return dict(pos=d.cam_xpos[cid].copy(), mat=d.cam_xmat[cid].reshape(3, 3).copy(), fovy=float(m.cam_fovy[cid]), mode=int(m.cam_mode[cid]))
def marker(S, v, X, rad=0.015):
    """centroid (col, row-from-bottom) of a sphere drawn at X in view v, found by differencing renders with and without it."""
    R = S.env(v); m, d = R.sim.model._model, R.sim.data._data; cx = R.sim._render_context_offscreen; cx.gl_ctx.make_current(); cid = R.sim.model.camera_name2id(CAMS[0]); ims = []
    for withm in (0, 1):
        cx.cam.type = mujoco.mjtCamera.mjCAMERA_FIXED; cx.cam.fixedcamid = cid; vp = mujoco.MjrRect(0, 0, W, H); mujoco.mjv_updateScene(m, d, cx.vopt, cx.pert, cx.cam, mujoco.mjtCatBit.mjCAT_ALL, cx.scn)
        if withm:
            g = cx.scn.geoms[cx.scn.ngeom]; mujoco.mjv_initGeom(g, mujoco.mjtGeom.mjGEOM_SPHERE, np.array([rad, 0, 0]), np.asarray(X, float), np.eye(3).flatten(), np.array([1, 0, 1, 1], np.float32)); cx.scn.ngeom += 1
        mujoco.mjr_render(viewport=vp, scn=cx.scn, con=cx.con); im = np.empty((H, W, 3), np.uint8); mujoco.mjr_readPixels(rgb=im, depth=None, viewport=vp, con=cx.con); ims.append(im.astype(int))
    mk = np.abs(ims[1] - ims[0]).sum(-1) > 60
    if mk.sum() < 5: return None, 0
    rr, cc = np.nonzero(mk); return np.array([cc.mean() + 0.5, rr.mean() + 0.5]), int(mk.sum())
def vis(S, cm, X, tgt):
    """target visible from camera: pixel inside the frame (8 px margin) and the first visual-group-1 surface hit by the ray to the target belongs to the target's body (or lies within 3 cm of it)."""
    uv, dist = project(cm['pos'], cm['mat'], cm['fovy'], X); inf = bool(8 <= uv[0] < W - 8 and 8 <= uv[1] < H - 8)
    m, d = S.R.sim.model._model, S.R.sim.data._data; vec = (np.asarray(X) - cm['pos']); L = np.linalg.norm(vec); gid = np.zeros(1, np.int32)
    hit = mujoco.mj_ray(m, d, cm['pos'], vec / L, np.array([0, 1, 0, 0, 0, 0], np.uint8), 1, -1, gid)
    if hit < 0 or gid[0] < 0: return inf, False, None
    hb = int(m.geom_bodyid[gid[0]]); tb = tgt['body']; anc = hb
    while True:
        if anc == tb: return inf, True, hit - L
        if anc == 0: break
        anc = int(m.body_parentid[anc])
    return inf, bool(abs(hit - L) < 0.03), hit - L
res = dict(cams={}, known={}, pred=[]); sc = {}
for c in CELLS:
    S = Scene(c); S.reset(0, 5000); cn, cmv = cam(S, 'C'), cam(S, 'P'); res['cams'][c] = dict(nominal={k: np.asarray(v).tolist() for k, v in cn.items()}, moved={k: np.asarray(v).tolist() for k, v in cmv.items()}, task=S.name)
    tr = {(i, a): load(TR, c, i, a, KEYS) for i in (0, 1) for a in ('PP', 'PC', 'CP', 'CC')}
    # known-answer: markers 10 cm above the targets and on a 3x3 table grid, both views, vs the projection
    pts = []
    for i in (0, 1):
        z = tr[i, 'CC']; k = int(z['near'].argmax()); ca = str(z['cause'][k]); x0 = (z['opos'][0, int(ca[1])] if ca[0] == 'a' else z['fpos'][0, int(ca[1])]); pts.append(x0 + [0, 0, 0.10])
    hx = pts[0]; pts += [hx + [dx, dy, 0.0] for dx in (-0.1, 0, 0.1) for dy in (-0.1, 0.1)]
    errs = []
    for X in pts:
        for v, cm in (('C', cn), ('P', cmv)):
            uv, _ = project(cm['pos'], cm['mat'], cm['fovy'], X); mk, npx = marker(S, v, X)
            if mk is not None and 0 < uv[0] < W and 0 < uv[1] < H: errs.append(dict(cell=c, view=v, proj=uv.tolist(), seen=mk.tolist(), err=float(np.linalg.norm(uv - mk)), npix=npx))
    res['known'][c] = errs
    # round trip lift(project(X)) = X at its own height
    rt = max(np.abs(lift(cm['pos'], cm['mat'], cm['fovy'], project(cm['pos'], cm['mat'], cm['fovy'], X)[0], X[2]) - X).max() for X in pts for cm in (cn, cmv)); res['known'][c].append(dict(roundtrip_max_m=float(rt)))
    for i in (0, 1):
        zc = tr[i, 'CC']; k0 = int(zc['near'].argmax()); ca = str(zc['cause'][k0]); kind, idx = ca[0], int(ca[1])
        R = S.R; tb = (R.obj_body_id[S.ob[idx]['name']] if kind == 'a' else (S.fx[idx]['id'] if S.fx[idx]['kind'] == 'body' else int(R.sim.model._model.geom_bodyid[S.fx[idx]['id']])))
        S.reset(i, 5000 + i); fds = {pn: first_diff(tr[i, aM]['dec'], tr[i, aC]['dec']) for pn, (aM, aC) in PAIRS.items()}
        for pn, (aM, aC) in sorted(PAIRS.items(), key=lambda kv: (fds[kv[0]] or (10 ** 9,))[0]):
            fd = fds[pn]
            if fd is None: res['pred'].append(dict(cell=c, init=i, pair=pn, skipped='no decision with different views')); continue
            t_d, nM, nC = fd; zM = tr[i, aM]
            X = (zM['opos'][t_d, idx] if kind == 'a' else zM['fpos'][t_d, idx]).copy()
            # state of step t_d for the visibility test: t=0 is the reset state; later the stored near-entry state
            m, d = S.R.sim.model._model, S.R.sim.data._data; Xs = (S.R.sim.data.body_xpos[S.R.obj_body_id[S.ob[idx]['name']]].copy() if kind == 'a' else None)
            if t_d > 0:
                j = np.nonzero(zM['ne_t'] == t_d)[0] if 'ne_t' in zM else []
                if len(j): m.body_pos[:] = zM['ne_body_pos'][j[0]]; m.body_quat[:] = zM['ne_body_quat'][j[0]]; d.qpos[:] = zM['ne_qpos'][j[0]]; mujoco.mj_forward(m, d)
                else: d = None
            um, _ = project(cmv['pos'], cmv['mat'], cmv['fovy'], X); u0, _ = project(cn['pos'], cn['mat'], cn['fovy'], X); Xp = lift(cn['pos'], cn['mat'], cn['fovy'], um, X[2]); dd = (Xp - X)
            e = dict(cell=c, init=i, task=TASK[c], pair=pn, moved_arm=aM, clean_arm=aC, t_d=t_d, near_moved=nM, near_clean=nC, target=ca, X=X.tolist(), d_xy=dd[:2].tolist(), d_norm=float(np.linalg.norm(dd[:2])), pix_nominal=u0.tolist(), pix_moved=um.tolist(),
                     state_check_m=None if Xs is None or t_d else float(np.abs(Xs - X).max()))
            if d is None: e.update(vis_checked=False)
            else:
                e.update(vis_checked=True); (a1, b1, h1), (a2, b2, h2) = vis(S, cn, X, dict(body=tb)), vis(S, cmv, X, dict(body=tb)); e.update(in_frame_nominal=a1, in_frame_moved=a2, visible_nominal=b1, visible_moved=b2, ray_gap_nominal=h1, ray_gap_moved=h2)
            res['pred'].append(e)
    print('cell', c, 'done', flush=True); S.P.close(); S.C.close()
# prediction file: only the predictions (no command, no outcome)
pred = dict(convention='d = lift_nominal(project_moved(X), z=X_z) - X, horizontal; pixel coordinates as mjr_readPixels (row from bottom)', pred=res['pred']); s = json.dumps(pred, sort_keys=True, indent=1); open(f'{OUT}/p2_pred.json', 'w').write(s)
json.dump(dict(cams=res['cams'], known=res['known']), open(f'{OUT}/p2_cams_known.json', 'w'), indent=1)
print('p2_pred.json sha256', hashlib.sha256(s.encode()).hexdigest())
