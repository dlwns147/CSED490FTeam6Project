# E-0039 continuous-motion families (prereg rev after review_1), shared by rt_eval_e39.py and the sanity scripts (same code path).
#  Belt: random-reversal 1-D drive along the y axis; see class Belt.
#  M1: the plate rides the belt for the whole episode (never stops). Success = REST for m_hold steps in a row:
#      bowl-plate contact, bowl origin not below the plate origin by > 1 cm (the bowl origin sits ~at the plate origin height when resting on it), no bowl-gripper contact (any gripper geom), no bowl-table contact,
#      AND provenance: before the window the bowl was lifted >= m_lift above its start height, or carried for 5 steps in a two-finger grasp
#      touching nothing else (needed for bowls that start above the plate: cabinet top, drawer, stove, ramekin, cookie box).
#  M2: the bowl is driven by the belt only while (on the table [m2_on=table] or anywhere [m2_on=rest]) and not two-finger grasped
#      (both finger bodies touch it) and its rise above its start height is < m_lift. Success = LIBERO goal predicate (On(bowl, plate))
#      AND no bowl-gripper contact AND no bowl-table contact AND the M1 lift provenance, m_hold steps in a row.
#  The env's own success latch / termination is replaced by this check (R._check_success and the wrapper's check_success are patched),
#  so an episode ends only when the custom check passes (t_ok = last step of the window) or at the cap.
import numpy as np, mujoco


def body_names(R):
    m = R.sim.model
    return [m.body_id2name(i) for i in range(m.nbody)]


class Contacts:
    """Per-step contact flags between groups of geoms, memoised per R.timestep."""

    def __init__(s, R, name, rname):
        s.R, s.name, s.rname = R, name, rname; s.build()

    def build(s):
        R = s.R; m = R.sim.model; bn = body_names(R)
        gb = np.asarray(m.geom_bodyid)
        def grp(pred): return set(int(g) for g in range(m.ngeom) if pred(bn[gb[g]]))
        s.G = dict(bowl=grp(lambda b: b.startswith(s.name + '_')), plate=grp(lambda b: b.startswith(s.rname + '_')),
                   table=grp(lambda b: b == 'table'), grip=grp(lambda b: b.startswith('gripper0_')),
                   lf=grp(lambda b: b in ('gripper0_leftfinger', 'gripper0_finger_joint1_tip')),
                   rf=grp(lambda b: b in ('gripper0_rightfinger', 'gripper0_finger_joint2_tip')))
        others = [k for k in R.obj_body_id if k not in (s.name, s.rname)]
        s.G['other'] = grp(lambda b: any(b.startswith(o + '_') for o in others))
        s.ts = None; s.f = {}

    def flags(s):
        R = s.R
        if s.ts == R.timestep and s.f: return s.f
        s.ts = R.timestep; d = R.sim.data; G = s.G
        f = dict(bp=False, bg=False, bt=False, lf=False, rf=False, pg=False, po=False, bsup=False)
        for i in range(d.ncon):
            c = d.contact[i]; a, b = int(c.geom1), int(c.geom2)
            for x, y in ((a, b), (b, a)):
                if x in G['bowl']:
                    if y in G['plate']: f['bp'] = True
                    if y in G['grip']: f['bg'] = True
                    if y in G['table']: f['bt'] = True
                    if y in G['lf']: f['lf'] = True
                    if y in G['rf']: f['rf'] = True
                    if y not in G['grip'] and y not in G['bowl']: f['bsup'] = True  # bowl touches anything but the gripper (a support)
                if x in G['plate']:
                    if y in G['grip']: f['pg'] = True
                    if y in G['other']: f['po'] = True
        f['grasp2'] = f['lf'] and f['rf']
        s.f = f; return f


def make_carriage(R, bid, gids_body, gids_table, mass_k=20.0):
    """M1 plate carriage: the plate floats on a frictionless invisible carriage. Gravity compensated (Belt.step applies an upward force
    m g to the plate body through xfrc_applied; MuJoCo's body_gravcomp is ignored when set at run time), no plate-table
    contact (collision bit 2: the plate geoms get contype = conaffinity = 2, every other non-table geom gets bit 2 added, the table keeps bit 1),
    mass and inertia x mass_k (it is not shoved by light objects between control steps). Contacts with the bowl, other objects and the robot
    stay physical. Re-applied after every env.reset (robosuite may rebuild the model)."""
    m = R.sim.model
    if m.body_gravcomp[bid] == 1.0: return False  # already applied to this model (body_gravcomp used only as the marker)
    m.body_gravcomp[bid] = 1.0; m.body_mass[bid] *= mass_k; m.body_inertia[bid] *= mass_k
    for g in range(m.ngeom):
        if m.geom_contype[g] == 0 and m.geom_conaffinity[g] == 0: continue  # visual-only geoms stay non-colliding
        if g in gids_body: m.geom_contype[g] = 2; m.geom_conaffinity[g] = 2
        elif g not in gids_table: m.geom_contype[g] |= 2; m.geom_conaffinity[g] |= 2
    return True


def bowl_contacts(R, C):
    """Live contacts of the target bowl (not memoised; call after sim.forward): ({scene body: smallest contact distance}, touches gripper).
    Scene = everything except the bowl, the table and the gripper."""
    d = R.sim.data; gb = R.sim.model.geom_bodyid; S = {}; g = False
    for i in range(d.ncon):
        c = d.contact[i]; x, y = int(c.geom1), int(c.geom2)
        for p, q in ((x, y), (y, x)):
            if p in C.G['bowl'] and q not in C.G['bowl']:
                if q in C.G['grip']: g = True
                elif q not in C.G['table']: k = int(gb[q]); S[k] = min(S.get(k, 1.0), float(c.dist))
    return S, g


def worse(new, old):
    """True if a bowl pose makes a scene contact that was not there, or pushes an existing one deeper (> 0.1 mm)."""
    return any(k not in old or v < old[k] - 1e-4 for k, v in new.items())


class Belt:
    """Random-reversal belt for one free body (qpos address qa, qvel address va).
    M1 (carriage=True, with make_carriage): each env step re-pins the plate pose (start x, z, orientation; y = start + offset) and sets its velocity
    to (0, v, 0, 0, 0, 0); the physics step then carries the plate (and, by friction, what rests on it) by v dt.
    M2 (the bowl; prereg revision after review_2, item 4), per env step:
      gripper touches the bowl: only the bowl's velocity along the belt is set, its position is never written (mode 2);
      else: qpos += v dt and that velocity (mode 1). A write that would create a new bowl-scene contact (or deepen one) is undone and the belt
        reverses (no drive in that step); a write that would put the bowl into the gripper is undone and only the velocity is set (mode 2);
      range = absolute y interval. After a gripper touch it is cut to the collision-free part at the present place; a bowl that was touched and left
        the table gets a new interval, the collision-free part of +-10 cm around where it lies (forward-kinematics scan, 2.5 mm steps, 5 mm margin);
      sub=True (exec_4, prereg revision after exec_3): mode 2 drives the bowl at every physics substep (25 per env step) as a real conveyor would: a
        force along the belt, F = mu N + m (v - v_bowl) / dt_sub, limited to [0, 2 mu N] (mu, N = live bowl-table friction and normal force). mu N
        cancels the sliding friction of the still table, so the net push is at most mu N, what a moving belt surface can transmit; a finger that
        blocks or presses harder than that holds the bowl. No position and no velocity write in mode 2. The force ends for the rest of the env step
        when both fingers touch the bowl or a new bowl-scene contact appears (the belt then reverses), and is 0 while the table carries nothing.
        With a gripper touch the caller counts the bowl as on the table up to 3 mm above its start height (a push lifts it by ~0.2 mm for a step).
        sub=False (the exec_3 belt): one velocity write per env step; table friction (mu g = ~1 g) stops the bowl after ~0.5 mm, i.e. ~1 cm/s.
      not driven (two-finger latch, off the table, >= 3 cm up): mode 0; at the latch, what is left of the belt velocity is removed."""

    def __init__(s, R, qa, va, axis, v_cms, lo, hi, tau, dt, rng, carriage=False, bid=None, C=None, sub=False):
        s.R, s.qa, s.va, s.axis, s.v, s.lo, s.hi, s.tau, s.dt, s.rng, s.car, s.C = R, qa, va, axis, v_cms / 100.0, lo, hi, tau, dt, rng, carriage, C
        s.sign = int(rng.choice([-1, 1])); s.off = 0.0; s.nrev = 0; s.q0 = R.sim.data.qpos[qa:qa + 7].copy(); s.bid = bid; s.vlast = 0.0; s.vrm = []
        y = float(s.q0[axis]); s.ylo, s.yhi = y + lo, y + hi; s.stale = None; s.mode = 0; s.n_undo = 0; s.rescans = []; s.use_sub = bool(sub) and not carriage and s.v > 0; s.vsub = None; s.mass = float(R.sim.model.body_mass[bid]) if bid is not None else 0.0; s.dts = float(R.sim.model.opt.timestep); s.n_sub = 0; s.n_sub_stop = 0
        R._e38_belt = s
        if s.use_sub and not hasattr(R, '_e38_pre'):  # hook: _pre_action runs right before every sim.step
            R._e38_pre = R._pre_action
            def pre(action, policy_step=False): R._e38_pre(action, policy_step); R._e38_belt.substep()
            R._pre_action = pre

    def substep(s):
        if s.use_sub: s.R.sim.data.xfrc_applied[s.bid, s.axis] = 0.0
        if s.vsub is None: return
        R = s.R; d = R.sim.data; G = s.C.G; lf = rf = False; muN = 0.0; m_, d_ = R.sim.model._model, d._data; f6 = np.zeros(6)
        for i in range(d.ncon):
            c = d.contact[i]; a, b = int(c.geom1), int(c.geom2)
            for x, y in ((a, b), (b, a)):
                if x in G['bowl']:
                    lf |= y in G['lf']; rf |= y in G['rf']
                    if y in G['table']: mujoco.mj_contactForce(m_, d_, i, f6); muN += float(c.friction[0]) * max(float(f6[0]), 0.0)
        hit = worse(bowl_contacts(R, s.C)[0], s.base)
        if (lf and rf) or hit:
            s.vsub = None; s.n_sub_stop += 1
            if hit: s.sign = -s.sign; s.nrev += 1
            return
        sg = np.sign(s.vsub); F = min(max(muN + s.mass * (abs(s.vsub) - sg * float(d.qvel[s.va + s.axis])) / s.dts, 0.0), 2 * muN)  # 0 while the table carries nothing
        d.xfrc_applied[s.bid, s.axis] = sg * F; s.n_sub += 1

    def scan(s, dropped):
        """Collision-free y interval at the present place (kinematic, state restored)."""
        R = s.R; d = R.sim.data; st = R.sim.get_state().flatten().copy(); j = s.qa + s.axis; y = float(d.qpos[j]); base, _ = bowl_contacts(R, s.C); L = []
        for sg in (-1, 1):
            k = 1
            while k <= 40:
                d.qpos[j] = y + sg * k * 0.0025; R.sim.forward()
                if worse(bowl_contacts(R, s.C)[0], base): break
                k += 1
            L.append(0.10 if k > 40 else max((k - 1) * 0.0025 - 0.005, 0.0))
        R.sim.set_state_from_flattened(st); R.sim.forward()
        lo, hi = y - L[0], y + L[1]
        s.ylo, s.yhi = (lo, hi) if dropped else (max(lo, s.ylo), min(hi, s.yhi)); s.rescans.append([int(dropped), round(s.ylo - y, 4), round(s.yhi - y, 4)])

    def ok(s, y, ds): return y + 1.15 * ds <= s.yhi if ds > 0 else y + 1.15 * ds >= s.ylo  # the bowl moves ~10% more than commanded

    def step(s, drive=True, grasped=False, touch=False, on_table=True):
        """Advance one env step; returns the commanded velocity (m/s), 0 when not driven. s.mode: 0 none, 1 position write + velocity, 2 velocity only."""
        if s.rng.rand() < s.dt / s.tau: s.sign = -s.sign; s.nrev += 1  # reversal draw every step (driven or not), so the stream stays aligned
        d = s.R.sim.data; s.mode = 0; s.vsub = None
        if s.car:
            ds = s.v * s.dt * s.sign if (drive and s.v > 0) else 0.0
            if ds and not (s.lo <= s.off + ds <= s.hi): s.sign = -s.sign; ds = -ds; s.nrev += 1
            if ds and not (s.lo <= s.off + ds <= s.hi): ds = 0.0
            q = s.q0.copy(); q[s.axis] += s.off; d.qpos[s.qa:s.qa + 7] = q; d.qvel[s.va:s.va + 6] = 0; d.qvel[s.va + s.axis] = ds / s.dt
            d.xfrc_applied[s.bid, :] = 0; d.xfrc_applied[s.bid, 2] = float(s.R.sim.model.body_mass[s.bid]) * 9.81  # gravity compensation
            s.off += ds; s.R.sim.forward(); s.mode = int(ds != 0); return ds / s.dt
        if s.v == 0: return 0.0
        j, jv = s.qa + s.axis, s.va + s.axis
        if touch: s.stale = s.stale or 'touch'
        if s.stale and not on_table: s.stale = 'drop'
        if not drive:
            if grasped and s.vlast:
                vy = float(d.qvel[jv]); sg = np.sign(s.vlast); cut = min(max(vy * sg, 0.0), abs(s.vlast)); d.qvel[jv] = vy - sg * cut; s.R.sim.forward(); s.vrm.append(round(cut, 4))
            s.vlast = 0.0; return 0.0
        if s.stale and not touch: s.scan(s.stale == 'drop'); s.stale = None
        y = float(d.qpos[j]); ds = s.v * s.dt * s.sign
        if not s.ok(y, ds): s.sign = -s.sign; ds = -ds; s.nrev += 1
        if not s.ok(y, ds): s.vlast = 0.0; return 0.0
        v0 = float(d.qvel[jv]); s.mode = 2
        if not touch:
            base, _ = bowl_contacts(s.R, s.C); d.qpos[j] = y + ds; s.R.sim.forward(); new, g = bowl_contacts(s.R, s.C); s.mode = 1
            if worse(new, base): d.qpos[j] = y; d.qvel[jv] = v0; s.R.sim.forward(); s.sign = -s.sign; s.nrev += 1; s.n_undo += 1; s.mode = 0; s.vlast = 0.0; return 0.0
            if g: d.qpos[j] = y; s.mode = 2
        s.vlast = ds / s.dt
        if s.use_sub and s.mode == 2: s.R.sim.forward(); s.vsub = ds / s.dt; s.base = bowl_contacts(s.R, s.C)[0]
        else: d.qvel[jv] = ds / s.dt; s.R.sim.forward()
        return ds / s.dt


class Success:
    """Custom success check for M1 / M2 (see header). Patches the env; call reset() after every env.reset()."""

    def __init__(s, R, w, fam, name, rname, qa, hold, lift, C):
        s.R, s.w, s.fam, s.name, s.rname, s.qa, s.hold, s.lift, s.C = R, w, fam, name, rname, qa, hold, lift, C
        s.orig = type(R)._check_success
        R._check_success = s.check; w._env.check_success = s.check
        s.reset(None)

    def reset(s, z0):
        s.z0 = z0; s.run = 0; s.ts = None; s.ok = False; s.lifted = False; s.t_lifted = None; s.carry = 0
        s.n_goal = 0; s.n_goal_held = 0; s.t_goal = None; s.n_rest = 0; s.t_ok = None; s.goal = False; s.rest = False

    def check(s):
        R = s.R
        if s.z0 is None: return False  # during env.reset, before reset(z0)
        if s.ts != R.timestep:  # once per env step, on the post-physics state
            s.ts = R.timestep; f = s.C.flags(); d = R.sim.data
            bz = float(d.body_xpos[R.obj_body_id[s.name]][2]); pz = float(d.body_xpos[R.obj_body_id[s.rname]][2])
            s.carry = s.carry + 1 if (f['grasp2'] and not f['bsup']) else 0
            if not s.lifted and (bz - s.z0 >= s.lift or s.carry >= 5): s.lifted = True; s.t_lifted = int(R.timestep)  # lift: >= m_lift above start, or carried in a two-finger grasp with no support contact for 5 steps (bowls that start above the plate height)
            s.goal = bool(s.orig(R))  # LIBERO goal predicate On(bowl, plate)
            s.n_goal += int(s.goal); s.n_goal_held += int(s.goal and f['bg'])
            if s.goal and s.t_goal is None: s.t_goal = int(R.timestep)
            if s.fam == 'M1': s.rest = f['bp'] and bz >= pz - 0.01 and not f['bg'] and not f['bt'] and s.lifted
            else: s.rest = s.goal and not f['bg'] and not f['bt'] and s.lifted  # lift-and-release condition of M1 (prereg revision after review_2, item 7)
            s.n_rest += int(s.rest)
            s.run = s.run + 1 if s.rest else 0
            if not s.ok and s.run >= s.hold: s.ok = True; s.t_ok = int(R.timestep)
        return s.ok


def free_range(R, env, qa, va, bid, C, axis=1, amax=0.10, step=0.0025, back=3, noop=None, settle=10):
    """Clearance dry run (no arm motion; the plate on the M1 carriage, make_carriage applied by the caller): move the plate along +-axis in
    `step` increments (pose pinned as Belt does, gravity compensated, one no-op env step each); stop at the first contact of the plate with
    another object (C.G['other']) or the target bowl, or a > 3 mm move of any other object. Returns (lo, hi, info); state restored."""
    sI = R.sim.get_state().flatten().copy(); q0 = R.sim.data.qpos[qa:qa + 7].copy(); mg = float(R.sim.model.body_mass[bid]) * 9.81
    def pin(off):
        d = R.sim.data; q = q0.copy(); q[axis] += off; d.qpos[qa:qa + 7] = q; d.qvel[va:va + 6] = 0; d.xfrc_applied[bid, :] = 0; d.xfrc_applied[bid, 2] = mg; R.sim.forward()
    for _ in range(settle): pin(0.0); env.step(noop)  # let resting objects settle first, so settling is not read as a plate push
    s0 = R.sim.get_state().flatten().copy()
    others = {k: b for k, b in R.obj_body_id.items() if b != bid}; ref = {k: R.sim.data.body_xpos[b].copy() for k, b in others.items()}
    lim = []; info = {}
    for sg in (1, -1):
        R.sim.set_state_from_flattened(s0); R.sim.forward(); L = amax; why = None
        for k in range(1, int(round(amax / step)) + back + 1):
            pin(sg * k * step); env.step(noop)
            C.ts = None; f = C.flags(); moved = max((np.linalg.norm(R.sim.data.body_xpos[b] - ref[o]), o) for o, b in others.items())
            if f['po'] or f['bp'] or moved[0] > 0.003:
                why = 'contact_other' if f['po'] else 'contact_target' if f['bp'] else 'moved:' + moved[1]
                L = max((k - back) * step, 0.0); break
        lim.append(min(L, amax)); info['+' if sg > 0 else '-'] = why
    R.sim.set_state_from_flattened(sI); R.sim.data.xfrc_applied[bid, :] = 0; R.sim.forward()
    return -lim[1], lim[0], info
