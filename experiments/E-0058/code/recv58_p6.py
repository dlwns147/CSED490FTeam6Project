# E-0058 p6 copy of recv58.py on recv_e58 (rule 7). Original: E-0058: E-0043 recv.Stay with control kept on after the stay window is reached. Everything before the first success is E-0043's code (recv.Stay.check, called unchanged).
# After it: the plate keeps being driven (detach is switched off), the episode ends `after` env steps later, and the scene is logged every step (bowl on plate / hand contact /
# table contact, hand-to-bowl distance, hand height, gripper opening, gripper command) and both cameras every 10 steps.
import numpy as np
from recv_e58 import *
from recv_e58 import Stay
class StayX(Stay):
    def __init__(s, R, w, name, rname, hold, lift, C, W=3, after=100): s.after = after; s.xk = None; s.xlog = []; s.xf = []; s.xft = []; Stay.__init__(s, R, w, name, rname, hold, lift, C, W=W)
    def reset(s, z0, stage=None):
        Stay.reset(s, z0, stage); s.xk = None; s.xn = 0; s.xts = None; s.xlog = []; s.xf = []; s.xft = []; s.nt = 0
        if stage is not None: stage.detach = lambda: None  # the plate keeps moving after the success
    def snap_frames(s):
        R = s.R; s.xf.append(np.concatenate([R.sim.render(camera_name=c, width=256, height=256)[::-1] for c in ('agentview', 'sideview')], 1)); s.xft.append(s.nt)
    def check(s):
        R = s.R
        if s.z0 is None: return False
        if s.xk is None:
            if s.ts != R.timestep and s.cams == () and s.nt % 10 == 0: s.snap_frames()
            if s.ts != R.timestep: s.nt += 1
            r = Stay.check(s)
            if r: s.xk = s.nt; s.xn = 0; s.xts = R.timestep; s.done = False  # first success: keep going
            return False
        if s.xts != R.timestep:
            s.xts = R.timestep; s.xn += 1; s.nt += 1; s.C.ts = None; f = s.C.flags(); d = R.sim.data; bb, pb = R.obj_body_id[s.name], R.obj_body_id[s.rname]
            bp, pp = d.body_xpos[bb], d.body_xpos[pb]; e = d.site_xpos[R.robots[0].eef_site_id]
            table = bool(f['bt']); hand = bool(f['bg']); on = bool(f['bp'] and not table)  # contact flags of this step only (the parent's per-step contact counter S is not reset after the success)
            s.xlog.append([s.xn, int(on), int(hand), int(table), round(float(np.hypot(*(e[:2] - bp[:2]))), 4), round(float(e[2] - bp[2]), 4), round(float(np.hypot(*(bp[:2] - pp[:2]))), 4), round(s.opening(), 4), round(float(s.cmd), 3)])
            if s.xn % 10 == 0: s.snap_frames()
        return s.xn >= s.after
