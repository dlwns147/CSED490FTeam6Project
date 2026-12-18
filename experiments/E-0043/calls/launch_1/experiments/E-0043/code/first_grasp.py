# E-0039 first-grasp label (prereg revision after review_1, point 2; review_1.md issue 2), from rows[].mtr only, the same code for every arm.
# Attempt: starts at the first step that completes 3 commanded-closed steps in a row, whatever is between the fingers.
# Success: at a step from the start on, the target bowl is >= 3 cm above its start height and both fingers touched it within the last 5 steps
#   (that step included), before the command has been open for 3 steps in a row. No time window. Anything else, also no attempt, is a failure.
# Positions for the hand error are taken at tc = the first of those 3 closed steps: bowl now, bowl at the observation behind the running plan
#   (m.obslog, m.arr), bowl at the first observation.
import numpy as np
def run3(x):  # first index that completes 3 True in a row, else None
    return next((i for i in range(2, len(x)) if x[i] and x[i-1] and x[i-2]), None)
def first_grasp(r):
    m = np.array(r['mtr'], float); n = len(m); z = m[:, 3] - r['z0']; g = (m[:, 31] > 0) & (m[:, 32] > 0); cl = m[:, 27] > 0; t0 = run3(cl)
    o = dict(ok=False, kind='no attempt', t0=t0, t_lift=None, t_end=None, t_close=None)
    if t0 is None: return o
    e = run3(~cl[t0:]); e = n if e is None else t0 + e; up = [i for i in range(t0, e) if z[i] >= 0.03]; t = next((i for i in up if g[max(0, i-4):i+1].any()), None)
    tc = t0 - 2; o.update(ok=t is not None, kind='grasp' if t is not None else 'lifted without two fingers' if up else 'miss', t_lift=t, t_end=e if e < n else None, t_close=tc)
    L = r['m'].get('obslog') or []; A = [x for x in r['m']['arr'] if x[1] <= tc]; q = [x for x in L if A and x[0] == A[-1][0]]; st = L[0][1:3] if L else m[0, 1:3].tolist()
    o.update(hand=m[tc, 15:17].tolist(), now=m[tc, 1:3].tolist(), start=list(st), obs=q[0][1:3] if q else None, obs_age=tc - A[-1][0] if A else None); return o
