# E-0058 p6 Part 2 (copy of p5_scorer_fixtures.py, scorer = code/recv_e58.py with rule 7; nine p5 fixtures + the review's cases). Original header: E-0058 p5 Part 4: fixtures for the moving-plate scorer (E-0043/code/recv.py Stay, as used through recv58.StayX). Drives Stay.check with scripted per-step contact flags
# on a fake simulator (no physics): valid stay, interrupted stays (hand, table), stays across the 60.00 s deadline, a bowl hanging from a fixture while touching the plate, no reversal, 2.95 s.
# Expected = the p5 protocol's "Score" rule. Usage: p5_scorer_fixtures.py OUT.json   (python with numpy + mujoco importable; E-0043/code on the path)
import sys, json, numpy as np
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import recv_e58 as recv
DT = 0.05  # fake geoms: 0,1 bowl; 2,5 plate; 3 gripper; 4 other movable object; 6 fixture; 7 robot base; 8 table; 9 arm link
class D: pass
def make():
    d = D(); d.body_xmat = np.tile(np.eye(3).reshape(1, 9), (4, 1)); d.body_xpos = np.array([[0, 0, .9], [0, 0, .8], [1, 1, 1], [0, 0, 1.5]], float); d.geom_xpos = np.zeros((10, 3))
    d.site_xpos = np.array([[0, 0, 1.3]]); d.qpos = np.array([0.04, 0.0]); d.ncon = 0; d.contact = []; d.qvel = np.zeros(2); d.qacc_warmstart = np.zeros(2)
    m = D(); m.geom_contype = np.ones(10, int); m.geom_conaffinity = np.ones(10, int); m.ngeom = 10; sim = D(); sim.data, sim.model = d, m
    class RR:
        def _check_success(self): return False
    R = RR(); R.sim = sim; R.obj_body_id = {'bowl': 0, 'plate': 1}; rb = D(); rb.eef_site_id = 0; rb._ref_gripper_joint_pos_indexes = [0, 1]; R.robots = [rb]; R.timestep = 0
    w = D(); w._env = D()
    C = D(); C.G = {'bowl': [0, 1], 'plate': [2, 5], 'grip': [3], 'other': [4], 'table': [8], 'base': [7]}; C.ts = None; C.fl = {}; C.flags = lambda: C.fl
    st = D(); st.S = dict(err=0, lat=0, pen=0, vb=0, vr=0, fg=0, fb=0, n=0, path=0, hp=0, hb=0, nbp=25, tb=0); st.bb, st.bid, st.t, st.v, st.full = 0, 1, 0.0, 0.1, []
    st.rng = np.random.RandomState(0); st.p0 = np.zeros(3); st.q0 = np.zeros(4); st.off = 0.; st.u = 0.; st.a = 0.; st.sign = 1; st.lo = -1; st.hi = 1; st.last = 0; st.vmean = lambda: 0.0; st.detach = lambda: None
    S = recv.Stay(R, w, 'bowl', 'plate', 5, 0.05, C, W=3); S.start_cap = 1200; S.reset(0.8, st); return S, R, C, st, d
def run(plan, nsteps, full):
    S, R, C, st, d = make(); st.full = full; S.cmd = -1.0
    for k in range(1, nsteps + 1):
        on, hand, table, other, start = plan(k); R.timestep += 1; st.t = k * DT; st.S['hb'] = 0; st.S['tb'] = 0; st.S['nbp'] = 25 if on else 0
        C.fl = dict(bt=bool(table), bg=bool(hand), bp=bool(on), grasp2=False, bsup=False, pg=False, po=False)
        g = 4 if other is True else other; d.ncon = 1 if other else 0; c = D(); c.geom1, c.geom2 = 0, (g or 0); d.contact = [c] if other else []
        S.check()
    return dict(credited=bool(S.ok), start_step=(S.acc.get(3) or [None])[0], start_s=(None if not S.acc.get(3) else S.acc[3][0] * DT), breaks=S.breaks, acc=S.acc)
cases = []
def case(name, expect_credit, expect_start_s, **kw):
    r = run(**kw); r.update(name=name, expect_credited=expect_credit, expect_start_s=expect_start_s)
    r['pass'] = (r['credited'] == expect_credit) and (not expect_credit or abs(r['start_s'] - expect_start_s) < 1e-9); cases.append(r)
on_from = lambda k0, **o: (lambda k: (k >= k0, o.get('hand', lambda k: False)(k), o.get('table', lambda k: False)(k), o.get('other', lambda k: False)(k), None))
case('valid stay from 0.5 s, reversal inside', True, 0.5, plan=on_from(10), nsteps=90, full=[(1.0, 1.8)])
case('hand touches at step 40, new stay after it', True, 41 * DT, plan=on_from(10, hand=lambda k: k == 40), nsteps=140, full=[(3.0, 3.6)])
case('table touches at step 40, new stay after it', True, 41 * DT, plan=on_from(10, table=lambda k: k == 40), nsteps=140, full=[(3.0, 3.6)])
case('reversal only before the stay start (none inside)', False, None, plan=on_from(10), nsteps=90, full=[(0.1, 0.3)])
case('window 2.95 s only (59 steps)', False, None, plan=on_from(10), nsteps=10 + 58, full=[(0.6, 1.2)])
case('start at 59.50 s (step 1190), completes 62.5 s', True, 59.5, plan=on_from(1190), nsteps=1260, full=[(60.0, 60.6)])
case('start at 60.00 s (step 1200), completes 63.0 s', True, 60.0, plan=on_from(1200), nsteps=1270, full=[(60.5, 61.0)])
case('start at 60.05 s (step 1201)', False, None, plan=on_from(1201), nsteps=1280, full=[(60.5, 61.0)])
case('bowl hangs from a fixture, touches the plate, no hand / table, full window with reversal', False, None, plan=on_from(10, other=lambda k: True), nsteps=90, full=[(1.0, 1.8)])
case('(review) bowl hangs from a FIXTURE geom 6, touches the plate, full reversal', False, None, plan=on_from(10, other=lambda k: 6 if True else 0), nsteps=90, full=[(1.0, 1.8)])
case('(review) distinct movable object (geom 4) touches the bowl while the bowl is plate-supported', False, None, plan=on_from(10, other=lambda k: 4), nsteps=90, full=[(1.0, 1.8)])
case('(review) robot BASE (geom 7) touches the bowl, bowl supported by the plate: stay credited', True, 0.5, plan=on_from(10, other=lambda k: 7), nsteps=90, full=[(1.0, 1.8)])
case('(review) second plate component (geom 5) touches the bowl: still the plate, credited', True, 0.5, plan=on_from(10, other=lambda k: 5), nsteps=90, full=[(1.0, 1.8)])
case('(review) arm link (geom 9) touches the bowl: not credited', False, None, plan=on_from(10, other=lambda k: 9), nsteps=90, full=[(1.0, 1.8)])
case('(review) other object touches at step 40 only, new stay after it', True, 41 * DT, plan=on_from(10, other=lambda k: 4 if k == 40 else 0), nsteps=140, full=[(3.0, 3.6)])
case('(review) bowl supported by the base only (no plate contact)', False, None, plan=lambda k: (False, False, False, 7, None), nsteps=90, full=[(1.0, 1.8)])
rate = lambda ok, s: 60 * ok / s
kn = dict(ok=[1, 1, 0], charged=[10.0, 20.0, 60.0]); kn['rate'] = rate(sum(kn['ok']), sum(kn['charged'])); kn['expected'] = 60 * 2 / 90.0; kn['pass'] = abs(kn['rate'] - kn['expected']) < 1e-12
strict = dict(note='strict result: only stays completed by 60.00 s, charged their completion time; start 59.5 s completes at 62.5 s -> fails and is charged 60.00 s', start_s=59.5, completion_s=62.5, strict_credited=bool(62.5 <= 60.0))
out = dict(cases=cases, known_answer_rate=kn, strict=strict, all_pass=all(c['pass'] for c in cases) and kn['pass']); json.dump(out, open(sys.argv[1], 'w'), indent=1, default=str)
for c in cases: print(c['pass'], c['name'], '| credited', c['credited'], 'start_s', c['start_s'], '| breaks', c['breaks'])
print('known-answer rate', kn['rate'], 'all_pass', out['all_pass'])
