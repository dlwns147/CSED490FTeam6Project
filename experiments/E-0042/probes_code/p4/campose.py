# p4: camera pose family 'view a b c d e' of the LIBERO-Plus Camera cells, as a function of the nominal agentview pose (pos, mat = camera axes as columns, mujoco/robosuite convention).
# a: orbit azimuth (deg, about the vertical axis through the look-at point L on the table plane), b: elevation orbit (deg, about the horizontal axis through L perpendicular to the viewing azimuth),
# c: distance (% of the nominal distance to L along the same direction), d, e: small camera-frame rotations (deg) about the camera's own axes. L = (0, 0, 0.8) as fitted to the 15 measured cells (test_campose.py).
import numpy as np
L0 = np.array([0.0, 0.0, 0.8])
def rz(t): c, s = np.cos(t), np.sin(t); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])
def rot_axis(ax, t):
    ax = ax / np.linalg.norm(ax); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K
def apply(pos, mat, a, b, c, d, e, sgn=(1, 1, 1, 1), L=L0):
    pos = np.asarray(pos, float); mat = np.asarray(mat, float); A = np.deg2rad(sgn[0] * a); B = np.deg2rad(sgn[1] * b); p = pos - L; M = mat.copy()
    Rz = rz(A); p = Rz @ p; M = Rz @ M
    h = np.cross([0, 0, 1.0], np.array([p[0], p[1], 0.0])); h = h if np.linalg.norm(h) > 1e-9 else np.array([0, 1.0, 0])  # horizontal axis perpendicular to the radial direction
    Re = rot_axis(h, -B); p = Re @ p; M = Re @ M
    p = p * (c / 100.0); Mc = M
    Rd = rot_axis(Mc[:, 1], np.deg2rad(sgn[2] * d)); Re2 = rot_axis(Mc[:, 0], np.deg2rad(sgn[3] * e)); Mc = Re2 @ Rd @ Mc
    return p + L, Mc
def rel(pos0, mat0, pos1, mat1):
    R = np.asarray(mat1) @ np.asarray(mat0).T; ang = np.degrees(np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1))); return float(ang), float(np.linalg.norm(np.asarray(pos1) - np.asarray(pos0)))
