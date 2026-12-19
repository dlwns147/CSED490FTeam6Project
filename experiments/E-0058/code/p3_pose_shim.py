# E-0058 p3 Part B pose intervention, installed by p3_run.py around the unchanged released evaluator (LIBERO OffScreenRenderEnv).
# env: P3_OBJ (object to move), P3_POSE (json: {init: {object: [x,y,z,qw,qx,qy,qz]}}, the settled pose in the OTHER stack; empty = no move, trace only), P3_TRACE (jsonl out), INIT_OFF.
# After the 10th wait step following set_init_state the object's free-joint pose is overwritten, velocities zeroed, forward(), observation re-rendered.
# Trace per episode: injected pose, first object lifted >= 2 cm, nearest bowl to the gripper at the first close command, steps.
import os, json, atexit, numpy as np
from libero.libero.envs import OffScreenRenderEnv as E
OBJ = os.environ['P3_OBJ']; POSE = json.load(open(os.environ['P3_POSE'])) if os.environ.get('P3_POSE') else None
OUT = os.environ['P3_TRACE']; OFF = int(os.environ.get('INIT_OFF', '0')); NW = 10
_ss, _st = E.set_init_state, E.step
S = dict(n=-1, k=0, rec=None)
def _free_bodies(R): return {n: i for n, i in R.obj_body_id.items()}
def _fin():
    if S['rec'] is not None:
        with open(OUT, 'a') as f: f.write(json.dumps(S['rec']) + '\n')
        S['rec'] = None
atexit.register(_fin)
def set_init_state(self, st):
    _fin(); S['n'] += 1; S['k'] = 0; S['rec'] = dict(init=OFF + S['n'], obj=OBJ, moved=POSE is not None, first_lift=None, first_close=None, steps=0)
    S['z0'] = None
    return _ss(self, st)
def step(self, a):
    obs, r, d, i = _st(self, a); R = self.env; S['k'] += 1; rec = S['rec']
    if rec is None: return obs, r, d, i
    sim = R.sim; bid = _free_bodies(R)
    if S['k'] == NW:
        rec['pose_before'] = [float(x) for x in sim.data.body_xpos[bid[OBJ]]]
        if POSE is not None:
            p = POSE[str(rec['init'])][OBJ]; m = sim.model; j = m.body_jntadr[bid[OBJ]]; q = m.jnt_qposadr[j]; v = m.jnt_dofadr[j]
            sim.data.qpos[q:q + 7] = p[:7]; sim.data.qvel[v:v + 6] = 0; sim.forward()
            obs = R._get_observations(force_update=True)
        rec['pose_after'] = [float(x) for x in sim.data.body_xpos[bid[OBJ]]]
        S['z0'] = {n: float(sim.data.body_xpos[i_][2]) for n, i_ in bid.items()}
    elif S['k'] > NW:
        rec['steps'] += 1; t = S['k'] - NW
        if rec['first_close'] is None and a[6] > 0:
            e = sim.data.site_xpos[R.robots[0].eef_site_id]
            dd = {n: float(np.linalg.norm(sim.data.body_xpos[i_] - e)) for n, i_ in bid.items() if 'bowl' in n}
            rec['first_close'] = dict(step=t, nearest=min(dd, key=dd.get), dist_cm={k: round(100 * v, 2) for k, v in dd.items()})
        if rec['first_lift'] is None:
            for n, i_ in bid.items():
                if sim.data.body_xpos[i_][2] - S['z0'][n] >= 0.02: rec['first_lift'] = dict(step=t, obj=n); break
    return obs, r, d, i
E.set_init_state = set_init_state; E.step = step
