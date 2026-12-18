# E-0042 phase rule (prereg, Design). Used by the runner (from simulator state) and by the recomputation from logs (same function, logged numbers).
# One step's inputs: hand xy, finger opening (m), per goal object: xy, held (class Hold), delivered (its own goal
#   predicate of the benchmark true and not held); per destination: region centre xy, region axes and half sizes;
#   per fixture goal (knob / drawer / door): handle xy, done (its goal predicate).
# NEAR (a), entry: no goal object held, fingers open (opening >= OPEN), hand within R of an undelivered goal object or of a handle whose goal is
#   not done; each such thing becomes a target. (a) lasts while the hand is within R of a target, whatever the fingers do and also if the target is
#   delivered or done meanwhile, and ends when a goal object is secured: held for 10 steps, or held and 3 cm above its height at the start of the hold.
# NEAR (b): a goal object held and the hand within R of that object's destination.
# Destination distance: 'region' = horizontal distance to the footprint of the goal region in the benchmark's success check (0 inside it);
#   for a plate the success check is a disc of 3 cm around its centre. 'centre' = distance to the centre (the other reading; logged, not used).
import numpy as np
R = 0.08; OPEN = 0.04; DISC = 0.03
def dist_dest(h, c, ax, half, mode='region'):
    """h, c: xy. ax: 2x3 array, the xy parts of the region's three axes; half: 3 half sizes (a disc: half = [r, -1, -1])."""
    d = np.asarray(h, float) - np.asarray(c, float)
    if mode == 'centre': return float(np.hypot(*d))
    if half[1] < 0: return float(max(np.hypot(*d) - half[0], 0.0))
    ext = np.abs(np.asarray(ax, float)) @ np.asarray(half, float)  # the regions are axis-aligned up to a few degrees: half extent in world x and y
    return float(np.hypot(*np.maximum(np.abs(d) - ext, 0.0)))
class Phase:
    """The phase of one episode; call once per step (it keeps a memory). Returns (near, cause): 'a<k>' object, 'f<k>' handle, 'b<k>' destination.
    objs: list of dict(pos, held, deliv, c, ax, half); fixt: list of dict(xy, done)."""
    LIFT, STEPS = 0.03, 10
    def __init__(s, mode='region'): s.mode = mode; s.tgt = []; s.n = {}; s.z = {}
    def __call__(s, hand, opening, objs, fixt):
        near = lambda xy: np.hypot(hand[0] - xy[0], hand[1] - xy[1]) <= R; held = [k for k, o in enumerate(objs) if o['held']]
        for k, o in enumerate(objs): s.n[k] = s.n.get(k, 0) + 1 if o['held'] else 0; s.z[k] = s.z[k] if s.n[k] > 1 else o['pos'][2]
        if any(s.n[k] >= s.STEPS or objs[k]['pos'][2] - s.z[k] >= s.LIFT for k in held): s.tgt = []  # secured: (a) is over
        s.tgt = [c for c in s.tgt if near((objs if c[0] == 'a' else fixt)[int(c[1:])]['pos' if c[0] == 'a' else 'xy'])]
        if not held and opening >= OPEN:  # entry
            new = [f'a{k}' for k, o in enumerate(objs) if not o['deliv'] and near(o['pos'])] + [f'f{k}' for k, f in enumerate(fixt) if not f['done'] and near(f['xy'])]; s.tgt += [c for c in new if c not in s.tgt]
        b = [k for k in held if dist_dest(hand, objs[k]['c'], objs[k]['ax'], objs[k]['half'], s.mode) <= R]
        return (True, s.tgt[0]) if s.tgt else (True, f'b{b[0]}') if b else (False, '')
class Hold:
    """'Held' for one goal object (one instance per episode and object; call once per step). Starts when both finger pads touch it (robosuite
    _check_grasp) or, because pots and cans are sometimes carried on one pad or the finger body, when for 3 steps in a row it has been 1 cm or more above its start height
    and moved with the hand (> 2 mm per step, < 1 mm relative to the hand) with the fingers not fully open (< 7 cm). Goes on until, since the last such step, the fingers have opened by 1 cm or
    the object has moved 3 cm relative to the hand (two-pad contact drops out for single steps in most carries)."""
    OPENED, SLIP = 0.01, 0.03
    def __init__(s): s.ref = None; s.last = None; s.n = 0; s.z0 = None
    def __call__(s, touch, opening, pos, hand):
        pos, rel = np.array(pos, float), np.array(pos, float) - np.asarray(hand, float); s.z0 = pos[2] if s.z0 is None else s.z0
        c = s.last is not None and opening < 0.07 and pos[2] - s.z0 > 0.01 and np.linalg.norm(pos - s.last[0]) > 0.002 and np.linalg.norm(rel - s.last[1]) < 0.001; s.n = s.n + 1 if c else 0; s.last = (pos, rel)
        if touch or s.n >= 3: s.ref = (opening, rel)
        elif s.ref is not None and (opening > s.ref[0] + s.OPENED or np.linalg.norm(rel - s.ref[1]) > s.SLIP): s.ref = None
        return s.ref is not None
