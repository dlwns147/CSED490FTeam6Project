# E-0043: TurboVLA input / output steps shared by the Pi server and the GPU server (same code on both machines), written after the official evaluator
# (turbovla/evaluation/policy.py, suite_policy.py): pixels * 1/255, minus mean, over std, CHW, two views; state (x - mean) / (std + 1e-6); arm actions back to environment units, gripper sign.
import numpy as np
class IO:
    def __init__(s, aux):
        z = np.load(aux); s.z = {k: z[k] for k in z.files}; s.names = [str(x) for x in s.z['names']]
        s.m, s.sd, s.r = s.z['imean'].reshape(3, 1, 1), s.z['istd'].reshape(3, 1, 1), np.float32(s.z['resc'])
    def text(s, task): i = s.names.index(task); return s.z['tt'][i:i + 1], s.z['kpm'][i:i + 1], s.z['sam'][i:i + 1]
    def pre(s, a, b, state):
        pix = np.stack([((x.astype(np.float32) * s.r).transpose(2, 0, 1) - s.m) / s.sd for x in (a, b)])[None]
        return np.ascontiguousarray(pix, dtype=np.float32), ((np.asarray(state, np.float32).reshape(-1) - s.z['smean']) / (s.z['sstd'] + np.float32(1e-6)))[None].astype(np.float32)
    def post(s, y):
        y = np.nan_to_num(np.asarray(y, np.float32).reshape(-1, 7), nan=0.0, posinf=1.0, neginf=-1.0); lo, hi = s.z['amin'][:6], s.z['amax'][:6]
        arm = np.float32(0.5) * (y[:, :6] + np.float32(1.0)) * (hi - lo) + lo; return np.concatenate([arm, np.where(y[:, 6:7] < 0, -1.0, 1.0)], 1).astype(np.float32)
