import numpy as np
def recon(row, seed, amp=10.0, v=10.0, tau=1.0, dt=0.05, axis=1, t_lift_lag=0):
    """Reconstruct receptacle belt offset per step (same RNG stream as rt_eval_e36.py:619-806). Returns roff[t] (offset applied by end of step t), rheld step."""
    tr=row['tr']; ep=row['ep']; tl=row['t_lift']
    ER=np.random.RandomState(seed*1000+ep+3303); ER.randint(5,41); rsign=int(ER.choice([-1,1]))
    lo,hi=-amp/100,amp/100; roff=0.0; held=False; out=[]; vel=[]; rel_t=None
    for r in tr:
        t=r[0]; g=r[7]; s_=0.0
        if not held:
            if tl is not None and t>tl and g<0: held=True; rel_t=t
            else:
                if ER.rand()<dt/tau: rsign=-rsign
                s=v/100*dt*rsign
                if not (lo<=roff+s<=hi): rsign=-rsign; s=-s
                if not (lo<=roff+s<=hi): s=0.0
                roff+=s; s_=s
        out.append(roff); vel.append(s_/dt)
    return np.array(out),np.array(vel),rel_t
