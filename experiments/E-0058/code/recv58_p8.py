# E-0058 p8: a plate that passes ONCE. Built on recv_e58.Stage (unchanged servo, forces, gravity compensation) and recv58_p6.StayX (scorer unchanged).
# PassStage: before the lift flag the plate stands still at its start; after the lift it waits `wait` env steps, then moves at v in the stage's own drawn direction
#   (s.sign, drawn once in Stage.__init__ from the stage rng = same in every arm), keeps going out to `far` (> exit E), makes the one full reversal there (counted in s.full, the
#   reversal the 3 s stay must contain) and returns. No random reversals (draw() does not draw), no end-of-range bounce.
# StayP: StayX + the miss rule: once the plate is farther than E + `margin` from its start along the path and no stay window is running (bowl not supported on it) the episode is a
#   MISS and ends (done flag) - the plate's way back is never offered as a second chance.
import numpy as np
from recv58_p6 import *
from recv58_p6 import StayX
from recv_e58 import Stage, qmul
import inspect, mujoco, textwrap
_src = textwrap.dedent(inspect.getsource(Stage.substep))  # Stage.substep with the path axis replaced by a unit vector s.nv in the table plane (everything else unchanged)
for _o, _n in (("e[s.axis] -= s.off", "e -= s.nv * s.off"), ("abs(float(e[s.axis]))", "abs(float(e @ s.nv))"), ("abs(float(vp[s.axis]))", "abs(float(vp @ s.nv))"), ("e[s.axis] += s.off", "e += s.nv * s.off"), ("ud = np.zeros(3); ud[s.axis] = s.u", "ud = s.nv * s.u"), ("ad = np.zeros(3); ad[s.axis] = s.a", "ad = s.nv * s.a")):
    assert _src.count(_o) == 1, _o; _src = _src.replace(_o, _n)
_g = dict(globals()); exec(_src, _g); _substep_vec = _g['substep']


class PassStage(Stage):
    def __init__(s, R, C, name, rname, v_cms, lo, hi, rng, ctl=None, wait=0, exit_off=0.3, far_off=0.5, angle=0.0, **kw):
        Stage.__init__(s, R, C, name, rname, v_cms, lo, hi, rng, **kw); s.angle = float(angle); s.nv = np.array([np.cos(np.deg2rad(angle)), np.sin(np.deg2rad(angle)), 0.0])
        s.ctl, s.wait, s.E, s.F = ctl, int(wait), float(exit_off), float(far_off); s.dir = 1; s.sign = 1; s.phase = 0; s.t_lift_sub = None; s.t_go = None; s.t_exit = None; s.t_far = None; s.nsub_env = 25

    def command(s):
        lifted = s.ctl is not None and s.ctl.lifted
        if lifted and s.t_lift_sub is None: s.t_lift_sub = s.t
        go = lifted and (s.t - s.t_lift_sub) >= s.wait * s.nsub_env
        if go and s.t_go is None: s.t_go = s.t; s.phase = 1
        stop = s.u * s.u / (2 * s.amax) + 1e-4
        if s.phase == 1 and s.dir * s.off + stop >= s.F: s.phase = 2; s.sign = -s.dir; s.nrev += 1; s.t_far = s.t
        if s.phase == 0: tgt = 0.0
        elif s.phase == 1: tgt = s.dir * s.v
        else: tgt = -s.dir * s.v
        if s.phase >= 1 and s.t_exit is None and s.dir * s.off >= s.E: s.t_exit = s.t
        du = np.clip(tgt - s.u, -s.amax * s.dts, s.amax * s.dts); s.a = du / s.dts; s.off += (s.u + du / 2) * s.dts; s.u += du; s.t += 1
        if abs(s.u) >= s.v - 1e-6:
            g = int(np.sign(s.u))
            if s.last is not None and g != s.last: s.full.append((s.ramp, s.t))
            s.last = g; s.ramp = s.t

    def draw(s): s.newstep()  # no random reversal

    def substep(s): _substep_vec(s)

    def out(s, margin=0.03): return s.phase >= 1 and s.dir * s.off >= s.E + margin


class StayP(StayX):
    def reset(s, z0, stage=None): StayX.reset(s, z0, stage); s.miss = False; s.t_miss = None

    def check(s):
        r = StayX.check(s)
        if s.z0 is None or s.xk is not None or s.miss or s.ok: return r
        st = s.st
        if hasattr(st, 'out') and st.out() and s.ws is None and s.lifted:
            s.miss = True; s.t_miss = s.k; s.done = True; return False  # the runner's loop ends on s.miss; s.ok stays False (the env must not read it as a success)
        return r
