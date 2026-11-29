# Counterfactual teacher queries (P-CFQ, 2026-11-29). pi0.5's labels on swapped scenes are location-anchored: they send the hand to
# where the target was during training (rt_gate/analysis/teacher_identity.py). The counterfactual removes the conflict: undo the swap
# (the layout pi0.5 was trained on) and move the hand by the same offset, so the hand-to-target vector equals the real one. A teacher
# whose approach is translation-equivariant then labels the motion toward the real target. The state is restored exactly afterwards.
import numpy as np
def _site(R):
    rob=R.robots[0]; sid=rob.eef_site_id['right'] if isinstance(rob.eef_site_id,dict) else rob.eef_site_id
    return rob,sid,R.sim.model.site_id2name(sid)
def ik_shift(R,dpos,iters=300,lam=1e-3,tol=2e-4):
    """Move the end-effector site by dpos (world), keeping its orientation (damped least squares on the arm joints). Returns the residual (m)."""
    rob,sid,nm=_site(R); qi,vi=rob._ref_joint_pos_indexes,rob._ref_joint_vel_indexes
    tgt=R.sim.data.site_xpos[sid].copy()+dpos; R0=R.sim.data.site_xmat[sid].reshape(3,3).copy()
    for _ in range(iters):
        e=tgt-R.sim.data.site_xpos[sid]; Re=R0@R.sim.data.site_xmat[sid].reshape(3,3).T; er=0.5*np.array([Re[2,1]-Re[1,2],Re[0,2]-Re[2,0],Re[1,0]-Re[0,1]])
        if np.linalg.norm(e)<tol and np.linalg.norm(er)<1e-3: break
        J=np.vstack([R.sim.get_site_jacp(nm)[:,vi] if hasattr(R.sim,'get_site_jacp') else R.sim.data.get_site_jacp(nm)[:,vi],
                     R.sim.get_site_jacr(nm)[:,vi] if hasattr(R.sim,'get_site_jacr') else R.sim.data.get_site_jacr(nm)[:,vi]])
        R.sim.data.qpos[qi]+=J.T@np.linalg.solve(J@J.T+lam*np.eye(6),np.r_[e,er]); R.sim.forward()
    return float(np.linalg.norm(tgt-R.sim.data.site_xpos[sid]))
def cf_obs(R,w,qa,ja,p_orig,p_other_orig):
    """Counterfactual observation for the current state: target back at p_orig, the swapped-in object back at p_other_orig, the hand
    moved by (p_orig - target's current xy). Returns (obs dict in the env's batched format, IK residual m, saved state to restore)."""
    s0=R.sim.get_state().flatten().copy(); d=np.r_[np.asarray(p_orig)-R.sim.data.qpos[qa:qa+2],0.0]
    R.sim.data.qpos[qa:qa+2]=p_orig; R.sim.data.qpos[ja:ja+2]=p_other_orig; R.sim.forward(); res=ik_shift(R,d)
    o=w._format_raw_obs(R._get_observations(force_update=True))
    ob={'pixels':{k:v[None] for k,v in o['pixels'].items()},'robot_state':{g:{k:np.asarray(v)[None] for k,v in dd.items()} for g,dd in o['robot_state'].items()}}
    return ob,res,s0
def restore(R,s0):
    R.sim.set_state_from_flattened(s0); R.sim.forward()
