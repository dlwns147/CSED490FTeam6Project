"""E-0028 first-chunk query. Called from rt_eval_fc.py right after env.reset (and the optional --armnom 1) of ONE cell.
For each pose (perturbed = as reset, then nominal = home arm pose substituted, objects untouched) and each noise seed 0,1,2:
  student (BCall, P.plan, torch seed = A.seed+ep+1000003*ns, exactly as rt_eval_exp.py at t=0) and teacher (pi0.5 server, seed=ns)
record the first 8 actions. Heading convention (frozen here, see manifest.md):
  u_t(pose)   = unit planar vector hand(pose) -> target object (the bowl picked first), world xy
  theta_c     = atan2 of the summed xy of the first 8 actions (action xy axes = world xy, OSC delta in the robot-base frame, base not rotated)
  e           = wrap(theta_c - theta_t)
  d           = hand_pert - hand_nom (planar start offset); s = sign(cross(u_t(nominal hand), d))   [+1: offset lies left of the nominal approach line]
  signed err  = s * e   (positive = chunk rotated toward the start-offset side = under-correction)
--synth 1: held-out nominal cell; after the nominal render the hand is driven +0.1 m in x with OSC and the chunk re-queried.
"""
import json, math, os, numpy as np


def wrap(a): return (a + math.pi) % (2 * math.pi) - math.pi


def heading_rec(chunk8, hand, tgt, d, un):
    a = np.asarray(chunk8, float)[:, :2].sum(0)
    th_c = math.atan2(a[1], a[0]); u = np.asarray(tgt[:2]) - np.asarray(hand[:2]); th_t = math.atan2(u[1], u[0])
    cr = un[0] * d[1] - un[1] * d[0]; s = 0.0 if abs(cr) < 1e-9 else float(np.sign(cr))
    e = wrap(th_c - th_t)
    return dict(theta_c=th_c, theta_t=th_t, e=e, s=s, signed=s * e, planar_norm=float(np.linalg.norm(a)),
                sat=bool((np.abs(np.asarray(chunk8)[:, :3]) >= 0.99).any()), sat_frac=float((np.abs(np.asarray(chunk8)[:, :3]) >= 0.99).mean()))


def run(g):
    A, R, w, P, pre, ppo, obs, ep, desc, bid, name = (g[k] for k in ('A', 'R', 'w', 'P', 'pre', 'preprocess_observation', 'obs', 'ep', 'desc', 'bid', 'name'))
    import socket, pickle, struct, torch
    site = R.robots[0].eef_site_id
    hand = lambda: R.sim.data.site_xpos[site].copy()
    tgt = R.sim.data.body_xpos[bid].copy()
    objs0 = {k: R.sim.data.body_xpos[b].copy() for k, b in R.obj_body_id.items()}
    c = socket.create_connection(('127.0.0.1', A.tport)); c.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    def _rd(n):
        b = bytearray()
        while len(b) < n:
            d_ = c.recv(n - len(b))
            if not d_: raise ConnectionError('teacher server closed')
            b += d_
        return bytes(b)
    def io(msg):
        b = pickle.dumps(msg); c.sendall(struct.pack('!I', len(b)) + b); n = struct.unpack('!I', _rd(4))[0]; return pickle.loads(_rd(n))
    def query(o, pose, extra):
        o1 = pre(ppo(o))
        img = {k: (o1[k][0].permute(1, 2, 0).numpy() * 255).round().clip(0, 255).astype(np.uint8) for k in ('observation.images.image', 'observation.images.image2')}
        st = o1['observation.state'][0].numpy().astype(np.float32)
        io(dict(reset=True, task=desc))
        out = []
        for ns in (0, 1, 2):
            torch.manual_seed(A.seed + ep + 1000003 * ns)
            stu = np.asarray(P.plan(o1, o1), dtype=np.float32)
            tea = np.asarray(io(dict(images=img, state=st, task=desc, seed=ns))['chunk'], dtype=np.float32)
            out.append(dict(pose=pose, ns=ns, student=stu[:16].tolist(), teacher=tea[:16].tolist(), state=st.tolist(), **extra))
        return out
    def nominal_obs():
        _aq = np.asarray(R.robots[0]._ref_joint_pos_indexes); _av = np.asarray(R.robots[0]._ref_joint_vel_indexes); _home = np.asarray(R.robots[0].init_qpos, dtype=float)
        R.sim.data.qpos[_aq] = _home[:len(_aq)]; R.sim.data.qvel[_av] = 0.0; R.sim.forward()
        _o = w._format_raw_obs(R._get_observations(force_update=True))
        o = dict(obs); o['pixels'] = {k: v[None] for k, v in _o['pixels'].items()}
        o['robot_state'] = {gg: {k: np.asarray(v)[None] for k, v in d.items()} for gg, d in _o['robot_state'].items()}
        return o
    res = dict(task=A.task, desc=desc, target=name, tgt=tgt.tolist(), args=dict(seed=A.seed, ep=ep, init0=A.init0, ckpt=A.ckpt, armnom=A.armnom), rows=[])
    h_p = hand(); q_p = R.sim.data.qpos[np.asarray(R.robots[0]._ref_joint_pos_indexes)].tolist()
    rows = []
    if not A.synth:
        rows += query(obs, 'perturbed', dict(hand=h_p.tolist(), arm_q=q_p))
        o_nom = nominal_obs(); h_n = hand()
        iso = dict(max_obj_shift=max(float(np.abs(R.sim.data.body_xpos[b] - objs0[k]).max()) for k, b in R.obj_body_id.items()), desc_same=True,
                   max_arm_q_delta=float(np.abs(np.array(q_p) - R.sim.data.qpos[np.asarray(R.robots[0]._ref_joint_pos_indexes)]).max()))
        rows += query(o_nom, 'nominal', dict(hand=h_n.tolist(), arm_q=R.sim.data.qpos[np.asarray(R.robots[0]._ref_joint_pos_indexes)].tolist()))
        d = (h_p - h_n)[:2]; hn = h_n; res['iso'] = iso
    else:  # synthetic +0.1 m x offset from the nominal pose (hand driven with OSC, gripper closed command as in the rollouts)
        o_nom = nominal_obs() if not A.armnom else obs
        h_n = hand(); rows += query(o_nom, 'nominal', dict(hand=h_n.tolist(), arm_q=[]))
        import numpy as _np; o = o_nom; n = 0
        while hand()[0] - h_n[0] < 0.1 and n < 60:
            o, *_ = g['env'].step(_np.array([[1.0, 0, 0, 0, 0, 0, -1.0]], dtype=_np.float32)); n += 1
        for _ in range(4): o, *_ = g['env'].step(_np.array([[0, 0, 0, 0, 0, 0, -1.0]], dtype=_np.float32))
        h_s = hand(); rows += query(o, 'synthetic_x', dict(hand=h_s.tolist(), arm_q=[], drive_steps=n))
        d = (h_s - h_n)[:2]; hn = h_n; res['iso'] = dict(drive_steps=n, offset=d.tolist())
    un = (tgt[:2] - hn[:2]); un = un / np.linalg.norm(un)
    res['d'] = d.tolist(); res['un'] = un.tolist()
    for r in rows:
        for m in ('student', 'teacher'):
            r['hd_' + m] = heading_rec(np.array(r[m])[:8], r['hand'], tgt, d, un)
    res['rows'] = rows
    json.dump(res, open(A.out, 'w'))
    print('FIRSTCHUNK done', A.task, len(rows), flush=True)
