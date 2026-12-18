# E-0038 continuous-motion families, shared by rt_eval_e38.py and the sanity tests (same code path).
#  M1: the receptacle rides the random-reversal belt for the whole episode (E-0033 --recbelt without the release stop).
#      Success = target contained in the receptacle for --m_hold steps in a row: LIBERO's own goal predicate (On(target, receptacle):
#      contact, target above, xy centres < 3 cm) AND the target is not grasped by the gripper (a held object is not "contained").
#  M2: the target rides the belt until it is >= --m_lift above its rest height; it rides again once it is back near rest height
#      (< --m_drop above it) and not grasped. Success = the original LIBERO goal (unchanged env check).
import numpy as np, mujoco


def gripper(R):
    g = R.robots[0].gripper
    return g['right'] if isinstance(g, dict) else g


def grasped(R, name):
    return bool(R._check_grasp(gripper=gripper(R), object_geoms=R.get_object(name)))


def touch(R, a, b):
    """True if any geom of MujocoModel / name a touches any geom of b."""
    try:
        return bool(R.check_contact(a, b))
    except Exception:
        return False


def quat(R, bid):
    return [round(float(x), 4) for x in R.sim.data.body_xquat[bid]]


def site_quat(R, sid):
    q = np.zeros(4)
    mujoco.mju_mat2Quat(q, np.asarray(R.sim.data.site_xmat[sid], dtype=np.float64).reshape(9))
    return [round(float(x), 4) for x in q]


class M1Success:
    """Patches the env so that its success (termination) is the M1 criterion. The robosuite step calls R._check_success
    several times per step (reward, done, wrapper); the run counter advances once per R.timestep."""

    def __init__(s, R, w, name, rname, hold):
        s.R, s.w, s.name, s.rname, s.hold = R, w, name, rname, hold
        s.orig = type(R)._check_success  # LIBERO goal predicate (Spatial: On(target, receptacle))
        s.reset()
        R._check_success = s.check
        w._env.check_success = s.check

    def reset(s):
        s.run = 0; s.ts = None; s.ok = False; s.t_first_on = None; s.n_on = 0; s.n_on_held = 0; s.goal = False; s.cont = False; s.held = False

    def check(s):
        R = s.R
        if s.ts != R.timestep:  # once per env step, on the post-physics state
            s.ts = R.timestep
            s.goal = bool(s.orig(R)); s.held = grasped(R, s.name) if s.goal else False
            s.cont = s.goal and not s.held
            s.n_on += int(s.goal); s.n_on_held += int(s.goal and s.held)
            if s.goal and s.t_first_on is None: s.t_first_on = int(R.timestep)
            s.run = s.run + 1 if s.cont else 0
            s.ok = s.ok or s.run >= s.hold
        return s.ok


class M2State:
    """Riding state of the target in M2. riding -> lifted when rise >= lift; lifted -> riding when rise < drop and not grasped."""

    def __init__(s, lift, drop):
        s.lift, s.drop = lift, drop; s.riding = True; s.lifts = []; s.drops = []

    def update(s, R, name, rise, t):
        if s.riding and rise >= s.lift:
            s.riding = False; s.lifts.append(t)
        elif not s.riding and rise < s.drop and not grasped(R, name):
            s.riding = True; s.drops.append(t)
        return s.riding
