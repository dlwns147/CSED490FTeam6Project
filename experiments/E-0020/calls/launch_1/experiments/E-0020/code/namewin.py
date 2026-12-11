# E-0020 shared window / command rules (imported by rt_eval_probe2.py at capture and by score_nameprobe.py / finalize.py / tests at scoring,
# so the production window selection and the controller transform exist once).
import numpy as np
HEXEC=8            # executable horizon (actions)
SCALE=0.05         # controller: 1 unit of a clipped planar action = 5 cm (robosuite OSC delta, output_max 0.05)
def select_window(chunk,i,H=HEXEC,Hmax=None):
    """env-unit actions of the executable window: chunk[i : i+H], i = t_arrival - t_request (the actions before i are the common queued prefix)."""
    n=len(chunk) if Hmax is None else min(len(chunk),Hmax)
    return [[round(float(chunk[j][k]),6) for k in range(7)] for j in range(int(i),min(int(i)+H,n))]
def cut_at_closure(win):
    """truncate at the first gripper-close command (env gripper channel > 0): only actions strictly before closure count."""
    for j,a in enumerate(win):
        if float(a[6])>0: return list(win[:j])
    return list(win)
def commanded_xy(win):
    """planar displacement (m) commanded per action after the runner's controller clipping ([-1,1]) and scale: executable ENV actions, no checkpoint normalisation."""
    w=np.asarray(win,float).reshape(-1,np.asarray(win,float).shape[-1]) if len(win) else np.zeros((0,7))
    return np.clip(w[:,:2],-1,1)*SCALE
