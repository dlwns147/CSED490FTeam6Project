"""E-0043 probe p7 step 4a: known-answer check on made-up episodes (same p7_lib functions). Run from experiments/E-0043."""
import sys, numpy as np
sys.path.insert(0, 'probes_code/p6'); sys.path.insert(0, 'probes_code/p7')
from p6_lib import CI
from p7_lib import *

def make(N, r, jc, slip, tilt_deg=0.0, release=True, solved=False):
    """plate cruising +y at 0.1 m/s; bowl rides at +1 cm (steady) or slides at 0.05 m/s relative speed (slip) in the last 0.5 s before the contact jc."""
    st = np.zeros((N, 34)); t = np.arange(N)
    st[:, CI['cmd_v']] = 0.1; st[:, CI['py']] = 0.005 * t; st[:, CI['by']] = st[:, CI['py']] + 0.01; st[:, CI['upz']] = 1.0
    st[:, CI['grip']] = 1.0; st[:, CI['opening']] = 0.01; st[:, CI['c_bg']] = 1
    if release:
        st[r:, CI['grip']] = -1.0; st[r + 4:, CI['opening']] = 0.04; st[r + 4:, CI['c_bg']] = 0; st[r + 4:, CI['n_bp']] = 1   # opened first at j = r+4 -> wsB = r+5
    if jc is not None: st[jc:, CI['c_bg']] = 1
    if slip:
        for j in range(jc - 10, jc): st[j, CI['vrel_step']] = 0.05; st[j, CI['upz']] = np.cos(np.radians(tilt_deg))
    br = [[r + 5, jc + 1, 'hand']] if jc is not None else []
    return dict(ok=bool(solved), st=st.tolist(), m=dict(ev=dict(rel=[r] if release else [])), stay=dict(acc={}, breaks=br))

ok = True
def check(name, got, want, tol=1e-6):
    global ok; g = np.isclose(got, want, atol=tol) if not isinstance(want, bool) else got == want; ok &= bool(g); print(('PASS' if g else 'FAIL'), name, 'got', got, 'want', want)
S = episode(make(300, 40, 100, False), 0, 0); Lp = episode(make(300, 40, 100, True, 10.0), 0, 1); Nn = episode(make(300, 0, None, False, release=False), 0, 2)
Lm = dict(vmax=0.013, tilt=23.1, off=6.27)
cS, cL = contact_windows(S), contact_windows(Lp)
check('wsB steady episode (release 40, opening seen at j=44 -> k=45)', S['wsB'], 45); check('wsB no release', Nn['wsB'] is None, True)
check('contact step', cS[0]['jc'], 100); check('window length', cS[0]['win']['n'], 10); check('steady window: max rel speed', cS[0]['win']['vmax'], 0.0); check('steady window: offset cm', cS[0]['win']['off'], 1.0); check('steady window: tilt', cS[0]['win']['tilt'], 0.0)
check('slipping window: max rel speed', cL[0]['win']['vmax'], 0.05); check('slipping window: tilt', cL[0]['win']['tilt'], 10.0, 1e-4)
check('steady classified steady', is_steady(cS[0]['win'], Lm), True); check('slipping classified not steady', is_steady(cL[0]['win'], Lm), False)
cr = [credited(e, contact_windows(e), Lm, False) for e in (S, Lp, Nn)]
check('credit steady / slipping / no release', [c[0] for c in cr] == [True, False, False], True); check('credit time (s) of the steady one = wsB*0.05 = 2.25', cr[0][1] * DT, 2.25)
tight = credited(S, cS, Lm, True); check('tight credit time = stay start 45 -> 2.25 s', tight[1] * DT, 2.25)
# known ceiling: steady -> 2.25 s success; slipping and no-release keep 60 s failures => rate 60*1/(2.25+60+60)
rate_ = 60 * 1 / (cr[0][1] * DT + 60 + 60); check('restricted ceiling rate per minute', rate_, 60 / 122.25)
# unrestricted ceiling (step 2 rule) credits every episode with a release: steady and slipping at 2.25 s, no-release 60 s
check('unrestricted ceiling rate', 60 * 2 / (2.25 + 2.25 + 60), 120 / 64.5)
# matching: control pool with one same-phase same-age control and one with the wrong age
def pool_item(age, cruise=True): return dict(key=('x', 9), phase=(cruise,) + cS[0]['phase'][1:], age=age, lg=cS[0]['lg'], win=cS[0]['win'])
cw = dict(cS[0], key=('t', 0)); m = match(cw, [pool_item(cS[0]['age'] + 3), pool_item(cS[0]['age'] + 50), pool_item(cS[0]['age'], False)])
check('match keeps the same-phase same-age control only', len(m), 1)
# the stay-end rule: a table-ended stay's last 0.5 s is not a control window
Tb = episode(make(300, 40, 100, False), 0, 3); Tb['stays'] = [dict(ws=45, k_end=101, cause='table')]; cw_ = control_windows(Tb)
check('control windows end >= 0.5 s before a table end', max(c['je'] for c in cw_), 100 - 1 - WIN + 0)
print('ALL PASS' if ok else 'SOME FAILED')
