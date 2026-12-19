# E-0058 p6 copy of E-0043/code/recv.py (rule 7 of results/p6_rules.md, version 2). Only class Stay differs: Stay.check also tracks bowl contact with any physical entity other than
# plate (all geoms of the plate's bodies), bowl itself, hand (gripper0_*, existing 'hand' test) and robot base (robot0_base, robot0_link0, mount0_*): table (existing), fixtures, other movable objects, arm links = 'other'.
# 'other' resets the stay timer (break label 'other') and blocks a stay from starting. Base contact alone is ignored. Rest (and its success rule) is unchanged.
# E-0041: a receptacle (plate) that keeps moving until success is judged. Shared by rt_eval_e41.py and the scripted gate tests.
# Check 1 (first g4 and g3 runs) asked only for no hand-bowl contact and a tilt < 20 deg; a reader rejected open fingers left around the rim and a bowl leaning over the plate edge at 18 deg.
# Stage: the plate is bolted to a motor stage. A smooth commanded path y*(t) (constant speed, random reversals as a bounded-acceleration ramp) is
#   followed by a critically damped servo FORCE, updated at every physics substep (2 ms). Nothing ever writes the pose or the velocity of the plate
#   or of the bowl, so the bowl is carried by plate-bowl friction only and a hand that pushes the plate meets a finite, smooth force.
#   Stage mass M (the plate alone weighs 11.5 g) with matching inverse weights, gravity compensated, no plate-table contact (the stage carries it).
# Rest: success = for `hold` consecutive env steps: the bowl touches the plate (in >= 13 of the 25 substeps; a 5.6 g bowl micro-hops) and nothing else in the scene (no table, no object, no gripper),
#   the gripper is commanded open and its opening > 2 cm, the hand has left the bowl (check 2: grip site >= 2 cm above the bowl rim or >= 5 cm outside it), the bowl is upright within 12 deg, and its velocity relative to the plate is < vrel
#   (displacement in the plate's frame over the env step / 50 ms; the per-substep value has harmless g*dt = 2 cm/s contact chatter and is only logged); the bowl was lifted before (E-0038 provenance rule); if the stage runs (v > 0) the plate's
#   measured path length in that window is >= 0.7 v t. All quantities are relative to the plate. LIBERO's own goal predicate is logged only.
import numpy as np, mujoco


def qmul(a, b):
    w, x, y, z = a; W, X, Y, Z = b
    return np.array([w*W-x*X-y*Y-z*Z, w*X+x*W+y*Z-z*Y, w*Y-x*Z+y*W+z*X, w*Z+x*Y-y*X+z*W])


COLS = 't,cmd_off,cmd_v,act_off,px,py,pz,bx,by,bz,upz,ex,ey,ez,grip,opening,err,err_lat,pen,vb_max,vrel_max,vrel_step,f_handplate,f_bowlplate,n_bp,c_bp,c_bg,c_bt,c_pg,c_po,only,rest,run,goal'.split(',')


class Stage:
    def __init__(s, R, C, name, rname, v_cms, lo, hi, rng, tau=1.0, amax=1.0, mass=20.0, omega=63.0, ikick=10.0, axis=1):
        s.R, s.C, s.axis, s.v, s.lo, s.hi, s.rng, s.tau, s.amax, s.M, s.w = R, C, axis, v_cms / 100.0, lo, hi, rng, tau, amax, mass, omega
        s.bid, s.bb = R.obj_body_id[rname], R.obj_body_id[name]; m = R.sim.model; s.dts = float(m.opt.timestep)
        s.va = m.get_joint_qvel_addr(R.get_object(rname).joints[-1])[0]; s.vb = m.get_joint_qvel_addr(R.get_object(name).joints[-1])[0]
        if m.body_gravcomp[s.bid] != 1.0:  # once per compiled model (marker only; MuJoCo ignores a run-time gravcomp here)
            k = mass / float(m.body_mass[s.bid]); m.body_gravcomp[s.bid] = 1.0
            m.body_mass[s.bid] *= k; m.body_subtreemass[s.bid] *= k; m.body_subtreemass[0] += mass * (1 - 1 / k); m.body_inertia[s.bid] *= k * ikick; m.body_invweight0[s.bid][0] /= k; m.body_invweight0[s.bid][1] /= k * ikick
            m.dof_invweight0[s.va:s.va + 3] /= k; m.dof_invweight0[s.va + 3:s.va + 6] /= k * ikick
            assert not any((int(m.geom_contype[g]) | int(m.geom_conaffinity[g])) & 2 for g in range(m.ngeom))
            for g in range(m.ngeom):  # the plate meets every colliding geom except the table; pairs without the plate are unchanged
                if m.geom_contype[g] == 0 and m.geom_conaffinity[g] == 0: continue
                if g in C.G['plate']: m.geom_contype[g] = 2; m.geom_conaffinity[g] = 0
                elif g not in C.G['table']: m.geom_conaffinity[g] |= 2
        R.sim.forward(); d = R.sim.data
        s.p0 = d.body_xpos[s.bid].copy(); s.q0 = d.body_xquat[s.bid].copy(); s.off = 0.0; s.u = 0.0; s.a = 0.0; s.nrev = 0; s.run = True; s.vrm = []; s.n_undo = s.n_sub = s.n_sub_stop = s.mode = 0; s.rescans = []  # the last five: fields the E-0038 runner logs
        s.sign = int(rng.choice([-1, 1])); s.f6 = np.zeros(6); s.t = 0; s.full = []; s.last = None; s.ramp = 0; s.newstep()  # t = substeps run; full = (start, end) of every completed full reversal
        R._e41 = s
        if not hasattr(R, '_e41_pre'):
            R._e41_pre = R._pre_action
            def pre(action, policy_step=False):
                R._e41_pre(action, policy_step)
                if getattr(R, '_e41', None) is not None: R._e41.substep()
            R._pre_action = pre

    def newstep(s): s.S = dict(err=0.0, lat=0.0, pen=0.0, vb=0.0, vr=0.0, fg=0.0, fb=0.0, n=0, path=0.0, hp=0, hb=0, nbp=0, tb=0); d = s.R.sim.data; s.rel0 = (d.body_xpos[s.bb] - d.body_xpos[s.bid]).copy()

    def vmean(s): d = s.R.sim.data; return float(np.linalg.norm(d.body_xpos[s.bb] - d.body_xpos[s.bid] - s.rel0)) / 0.05

    def command(s):
        """Advance the commanded path by one substep."""
        if not s.run or s.v == 0: tgt = 0.0
        else:
            stop = s.u * s.u / (2 * s.amax) + 1e-4
            if s.u > 0 and s.off + stop >= s.hi and s.sign > 0: s.sign = -1; s.nrev += 1
            if s.u < 0 and s.off - stop <= s.lo and s.sign < 0: s.sign = 1; s.nrev += 1
            tgt = s.sign * s.v
        du = np.clip(tgt - s.u, -s.amax * s.dts, s.amax * s.dts); s.a = du / s.dts; s.off += (s.u + du / 2) * s.dts; s.u += du; s.t += 1
        if s.v > 0:
            if abs(s.u) >= s.v - 1e-6:
                g = int(np.sign(s.u))
                if s.last is not None and g != s.last: s.full.append((s.ramp, s.t))
                s.last = g; s.ramp = s.t

    def draw(s):
        """One reversal draw per env step (always drawn, used only at full speed), so the path is a function of the seed alone."""
        r = s.rng.rand() < 0.05 / s.tau
        if r and abs(s.u) >= s.v - 1e-6 and s.v > 0: s.sign = -s.sign; s.nrev += 1
        s.newstep()

    def substep(s):
        R = s.R; d = R.sim.data; m = R.sim.model; S = s.S
        # measure the state (after the previous substep) against the command of that moment
        p = d.body_xpos[s.bid]; e = p - s.p0; e = e.copy(); e[s.axis] -= s.off
        vp = d.qvel[s.va:s.va + 3].copy(); vb = d.qvel[s.vb:s.vb + 3].copy(); n = np.linalg.norm
        S['err'] = max(S['err'], float(n(e))); S['lat'] = max(S['lat'], abs(float(e[s.axis]))); S['vb'] = max(S['vb'], float(n(vb))); S['vr'] = max(S['vr'], float(n(vb - vp))); S['path'] += abs(float(vp[s.axis])) * s.dts; S['n'] += 1
        G = s.C.G; fg = np.zeros(3); fb = 0.0; bp = 0
        for i in range(d.ncon):
            c = d.contact[i]; a, b = int(c.geom1), int(c.geom2)
            for x, y in ((a, b), (b, a)):
                if x in G['plate']:
                    if y in G['bowl']: bp = 1; S['pen'] = max(S['pen'], -float(c.dist)); mujoco.mj_contactForce(m._model, d._data, i, s.f6); fb += abs(float(s.f6[0]))
                    if y in G['grip']: S['hp'] = 1; mujoco.mj_contactForce(m._model, d._data, i, s.f6); fg += abs(float(s.f6[0])) * np.array(c.frame[:3])
                if x in G['bowl'] and y in G['grip']: S['hb'] = 1
                if x in G['bowl'] and y in G['table']: S['tb'] = 1
        S['fg'] = max(S['fg'], float(n(fg))); S['fb'] = max(S['fb'], fb); S['nbp'] += bp
        s.command()
        e = s.p0 - p; e = e.copy(); e[s.axis] += s.off; ud = np.zeros(3); ud[s.axis] = s.u; ad = np.zeros(3); ad[s.axis] = s.a
        F = s.M * (s.w ** 2 * e + 2 * s.w * (ud - vp) + ad); F[2] += s.M * 9.81
        q = d.body_xquat[s.bid]; qe = qmul(s.q0, np.array([q[0], -q[1], -q[2], -q[3]])); qe = qe * np.sign(qe[0] or 1.0)
        W = d.cvel[s.bid][:3]; X = d.ximat[s.bid].reshape(3, 3); I = X @ np.diag(m.body_inertia[s.bid]) @ X.T
        d.xfrc_applied[s.bid, :3] = F; d.xfrc_applied[s.bid, 3:] = I @ (s.w ** 2 * 2 * qe[1:] - 2 * s.w * W)

    def detach(s): s.R._e41 = None


class Rest:
    """Success in the plate's frame (see header). Replaces the env latch; call reset() after every env.reset()."""
    def __init__(s, R, w, name, rname, hold, lift, C, vrel=0.02, tilt=12.0):
        s.R, s.w, s.name, s.rname, s.hold, s.lift, s.C, s.vrel, s.cos = R, w, name, rname, hold, lift, C, vrel, np.cos(np.deg2rad(tilt))
        s.orig = type(R)._check_success; R._check_success = s.check; w._env.check_success = s.check; s.latch = True; s.cams = (); s.reset(None)

    def reset(s, z0, stage=None):
        s.z0 = z0; s.st = stage; s.run = 0; s.ts = None; s.ok = False; s.lifted = False; s.t_lifted = None; s.carry = 0; s.path = []
        s.n_goal = 0; s.n_goal_held = 0; s.t_goal = None; s.n_rest = 0; s.t_ok = None; s.goal = False; s.rest = False; s.f = {}; s.why = {}; s.cmd = -1.0; s.log = []; s.done = False; s.fr = []
        d = s.R.sim.data; s.up0 = None if z0 is None else d.body_xmat[s.R.obj_body_id[s.name]].reshape(3, 3).T @ np.array([0, 0, 1.0])  # body axis that points up while the bowl stands
        if z0 is not None:  # rim height and radius in the bowl frame
            m = s.R.sim.model; bb = s.R.obj_body_id[s.name]; X = np.array([d.body_xmat[bb].reshape(3, 3).T @ (d.geom_xpos[g] - d.body_xpos[bb]) for g in s.C.G['bowl'] if m.geom_contype[g] or m.geom_conaffinity[g]])
            h = X @ s.up0; top = h > h.max() - 0.008; s.hrim = float(h.max()) + 0.01; s.rrim = float(np.linalg.norm(X[top] - np.outer(h[top], s.up0), axis=1).mean()) + 0.005

    def hand_away(s, bp, upz):
        e = s.R.sim.data.site_xpos[s.R.robots[0].eef_site_id]
        return float(e[2]) >= float(bp[2]) + s.hrim * upz + 0.02 or float(np.hypot(*(e[:2] - bp[:2]))) >= s.rrim + 0.05

    def opening(s): return float(abs(np.diff([s.R.sim.data.qpos[x] for x in s.R.robots[0]._ref_gripper_joint_pos_indexes])[0]))

    def check(s):
        R = s.R
        if s.z0 is None: return False
        if s.done: return s.ok and s.latch  # the episode is over; the env is resetting
        if s.ts != R.timestep:
            s.ts = R.timestep; s.C.ts = None; f = s.C.flags(); d = R.sim.data; bb, pb = R.obj_body_id[s.name], R.obj_body_id[s.rname]
            bz = float(d.body_xpos[bb][2]); gb = s.C.G['bowl']; other = False
            for i in range(d.ncon):
                a, b = int(d.contact[i].geom1), int(d.contact[i].geom2)
                for x, y in ((a, b), (b, a)):
                    if x in gb and y not in gb and y not in s.C.G['plate'] and y not in s.C.G['grip']: other = True
            s.carry = s.carry + 1 if (f['grasp2'] and not f['bsup']) else 0
            if not s.lifted and (bz - s.z0 >= s.lift or s.carry >= 5): s.lifted = True; s.t_lifted = int(R.timestep)
            s.goal = bool(s.orig(R)); s.n_goal += int(s.goal); s.n_goal_held += int(s.goal and f['bg'])
            if s.goal and s.t_goal is None: s.t_goal = int(R.timestep)
            S = s.st.S; upz = float((d.body_xmat[bb].reshape(3, 3) @ s.up0)[2])
            s.f = dict(sup=S['nbp'] >= 13, only=not other, clear=not f['bg'] and not S['hb'], open=s.cmd <= 0 and s.opening() > 0.02, away=s.hand_away(d.body_xpos[bb], upz), up=upz >= s.cos, slow=s.st.vmean() < s.vrel, lifted=s.lifted)
            s.rest = all(s.f.values()); s.n_rest += int(s.rest); s.run = s.run + 1 if s.rest else 0; s.path = (s.path + [S['path']])[-s.hold:]
            mv = s.st.v == 0 or sum(s.path) >= 0.7 * s.st.v * 0.05 * s.hold; s.f['moving'] = mv
            if not s.ok and s.run >= s.hold and mv: s.ok = True; s.t_ok = int(R.timestep)
            pp, bp = d.body_xpos[pb], d.body_xpos[bb]; e = d.site_xpos[R.robots[0].eef_site_id]
            if not s.done: s.log.append([round(float(x), 5) for x in (len(s.log), s.st.off, s.st.u, pp[1] - s.st.p0[1], *pp, *bp, upz, *e, s.cmd, s.opening(), S['err'], S['lat'], S['pen'], S['vb'], S['vr'], s.st.vmean(), S['fg'], S['fb'], S['nbp'], *[int(f[x]) for x in ('bp', 'bg', 'bt', 'pg', 'po')], int(not other), int(s.rest), s.run, int(s.goal))]); s.why = {k: int(v) for k, v in s.f.items()}
            if s.cams and not s.done and (len(s.log) % 5 == 0 or s.ok and s.latch): s.fr.append((len(s.log), np.concatenate([R.sim.render(camera_name=c, width=384, height=384)[::-1] for c in s.cams], 1))); s.fr = s.fr[-13:]
            if s.ok and s.latch and not s.done: s.done = True; s.st.detach()  # the vector env resets inside the terminal step: no servo there
        return s.ok and s.latch


class Stay(Rest):
    """Revision 1 (g3c): stability is observed. After a release the bowl must stay on the moving plate, touching neither hand nor table, for W seconds that
    contain one full reversal of the plate (no reversal asked at speed 0). No tilt and no centre limit. t_ok = first step of the window (robot steps since
    the episode start). Every W in WS is tracked (acc[W] = [window start, pass step]); the episode ends at W = s.W. States are saved at each release and at each pass."""
    WS = (2, 3, 4)

    def __init__(s, R, w, name, rname, hold, lift, C, W=3): s.W = W; s.start_cap = 10 ** 9; Rest.__init__(s, R, w, name, rname, hold, lift, C)

    def reset(s, z0, stage=None): Rest.reset(s, z0, stage); s.ws = None; s.acc = {}; s.held = False; s.snaps = []; s.k = 0; s.breaks = []

    def other_contact(s, d):
        """True when a bowl geom touches a geom that is not the bowl, the plate, the gripper, the table or the robot base (fixture, other object, arm link)."""
        if getattr(s, '_oth', None) is None:
            G = s.C.G; m = s.R.sim.model; n = int(m.ngeom)
            if 'base' in G: base = set(G['base'])
            else:
                gb = np.asarray(m.geom_bodyid); nm = lambda g: m.body_id2name(int(gb[g])) or ''
                base = set(g for g in range(n) if nm(g).startswith(('robot0_base', 'robot0_link0', 'mount0_')))
            s._oth = set(range(n)) - set(G['bowl']) - set(G['plate']) - set(G['grip']) - set(G['table'] if 'table' in G else ()) - base
        gb_ = s.C.G['bowl']
        for i in range(d.ncon):
            c = d.contact[i]; a, b = int(c.geom1), int(c.geom2)
            if (a in gb_ and b in s._oth) or (b in gb_ and a in s._oth): return True
        return False

    def snap(s, kind):
        d = s.R.sim.data; g = s.st; st = g.rng.get_state(); bp, pp = d.body_xpos[g.bb], d.body_xpos[g.bid]
        s.snaps.append(dict(kind=kind, k=s.k, qpos=d.qpos.copy(), qvel=d.qvel.copy(), warm=d.qacc_warmstart.copy(), p0=g.p0.copy(), q0=g.q0.copy(), mot=np.array([g.off, g.u, g.a, g.sign, g.v * 100, g.lo, g.hi, g.last or 0]), rk=st[1].copy(), rpos=st[2],
                            z0=s.z0, up0=s.up0.copy(), off=float(np.hypot(*(bp - pp)[:2])), tilt=float(np.degrees(np.arccos(np.clip((d.body_xmat[g.bb].reshape(3, 3) @ s.up0)[2], -1, 1))))))

    def check(s):
        R = s.R
        if s.z0 is None: return False
        if s.done: return s.ok and s.latch
        if s.ts != R.timestep:
            s.ts = R.timestep; s.k += 1; s.C.ts = None; f = s.C.flags(); d = R.sim.data; S = s.st.S; bz = float(d.body_xpos[s.st.bb][2])
            s.carry = s.carry + 1 if (f['grasp2'] and not f['bsup']) else 0
            if not s.lifted and (bz - s.z0 >= s.lift or s.carry >= 5): s.lifted = True; s.t_lifted = s.k
            s.goal = bool(s.orig(R)); s.n_goal += int(s.goal); s.n_goal_held += int(s.goal and f['bg'])
            if s.goal and s.t_goal is None: s.t_goal = s.k
            table = f['bt'] or S['tb']; hand = f['bg'] or S['hb']; on = (S['nbp'] > 0 or f['bp']) and not table; opened = s.cmd <= 0 and s.opening() > 0.02
            oth = s.other_contact(d)
            if hand and s.lifted: s.held = True
            if table: s.held = False
            if s.held and opened and not hand and on: s.held = False; s.snap('rel')
            if s.ws is not None and (hand or not on or oth): s.breaks.append([s.ws, s.k, 'hand' if hand else 'table' if table else 'other' if oth else 'air']); s.ws = None
            if s.ws is None and on and not hand and not oth and opened and s.lifted: s.ws = s.k; s.rest0 = s.st.t
            s.run = 0 if s.ws is None else s.k - s.ws + 1; s.rest = s.run > 0; s.n_rest += int(s.rest)
            rev = s.rest and (s.st.v == 0 or any(a >= s.rest0 and b <= s.st.t for a, b in s.st.full))
            for W in s.WS:
                if W not in s.acc and s.rest and rev and s.run * 0.05 >= W - 1e-9 and s.ws <= s.start_cap: s.acc[W] = [s.ws, s.k]; s.snap(f'acc{W}')
            if not s.ok and s.W in s.acc: s.ok = True; s.t_ok = s.acc[s.W][0]
            s.f = dict(on=on, hand=hand, table=table, open=opened, lifted=s.lifted, reversal=bool(rev))
            upz = float((d.body_xmat[s.st.bb].reshape(3, 3) @ s.up0)[2]); pp, bp = d.body_xpos[s.st.bid], d.body_xpos[s.st.bb]; e = d.site_xpos[R.robots[0].eef_site_id]
            other = any((int(c.geom1) in s.C.G['other'] and int(c.geom2) in s.C.G['bowl']) or (int(c.geom2) in s.C.G['other'] and int(c.geom1) in s.C.G['bowl']) for c in (d.contact[i] for i in range(d.ncon)))
            s.log.append([round(float(x), 5) for x in (len(s.log), s.st.off, s.st.u, pp[1] - s.st.p0[1], *pp, *bp, upz, *e, s.cmd, s.opening(), S['err'], S['lat'], S['pen'], S['vb'], S['vr'], s.st.vmean(), S['fg'], S['fb'], S['nbp'], int(f['bp']), int(hand), int(table), int(f['pg']), int(f['po']), int(not other), int(s.rest), s.run, int(s.goal))]); s.why = {k: int(v) for k, v in s.f.items()}
            if s.ok and s.latch: s.done = True; s.st.detach()
        return s.ok and s.latch
