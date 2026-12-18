# p2 shared: camera projection / lift (MuJoCo convention), cells, arms, trace loading.
import numpy as np, json
W = H = 256
CELLS = [685, 736, 744, 800, 817, 827, 877, 920, 934, 950, 971, 982, 1012, 1047, 1090]
TASK = {685: 'soup+tomato', 736: 'stove+moka', 744: 'stove+moka', 800: 'bowl-drawer', 817: 'bowl-drawer', 827: 'bowl-drawer', 877: 'book-caddy', 920: 'book-caddy',
        934: 'mug+pudding', 950: 'mug+pudding', 971: 'soup+cheese', 982: 'soup+cheese', 1012: 'soup+cheese', 1047: 'two-moka', 1090: 'mug-microwave'}
PAIRS = {'full': ('PP', 'CC'), 'far1': ('PP', 'CP'), 'far2': ('PC', 'CC'), 'near1': ('PP', 'PC'), 'near2': ('CP', 'CC')}  # (moved arm, clean arm): they differ in the one view only (far / near) or both
D_ACT = 2  # a plan made from the observation of step t_d is first used at step t_d + 2 (run_cell.py)
def project(pos, xmat, fovy, X):
    """Pixel (col, row) of world point X. Pixel coordinates as mjr_readPixels returns them: col from the left, row from the BOTTOM; pixel centre of index i is i + 0.5.
    Camera frame: x right, y up, looks along -z. xmat: 3x3, columns = camera axes in the world."""
    f = (H / 2) / np.tan(np.radians(fovy) / 2); c = xmat.T @ (np.asarray(X) - pos)
    return np.array([W / 2 + f * c[0] / -c[2], H / 2 + f * c[1] / -c[2]]), -c[2]
def lift(pos, xmat, fovy, uv, z):
    """World point on the horizontal plane Z = z seen at pixel uv from the camera."""
    f = (H / 2) / np.tan(np.radians(fovy) / 2); r = xmat @ np.array([(uv[0] - W / 2) / f, (uv[1] - H / 2) / f, -1.0]); s = (z - pos[2]) / r[2]
    return pos + s * r
def load(d, c, i, a, keys):
    z = np.load(f'{d}/c{c}_i{i}_{a}.npz'); return {k: z[k] for k in keys if k in z.files}
def first_diff(dM, dC):
    """First decision (time t) taken in both arms with different views, and whether the decision schedules agree before it. dec rows: (t, near, view, forced)."""
    mC = {int(r[0]): r for r in dC}
    for r in dM:
        t = int(r[0])
        if t not in mC: return None
        if r[2] != mC[t][2]: return int(t), int(r[1]), int(mC[t][1])
    return None
