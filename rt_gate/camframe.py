# Camera-frame actions and state (merged camera card, Codex round 2, 2026-12-01).
# A third-person camera perturbation is described by R = M_now @ M0^T, the camera's rotation relative to its default pose (for the
# harness's --campose orbit, R = Rz(theta) about the vertical axis through the look-at point L of the default camera on the table).
# The policy works in the camera-relative frame: positions p_c = R^T (p - L) + L, orientations Rot_c = R^T Rot, and action deltas
# (translation dims 0-2, rotation-vector dims 3-5) a_c = R^T a. At execution the head's output is mapped back exactly: a = R a_c.
# With R = I (default camera) nothing changes. L per LIBERO-10 task (world xy; z unused for yaw), from the harness's own camera
# geometry (DUMPCAM runs of 2026-12-01): constant per task.
import numpy as np
from scipy.spatial.transform import Rotation as Rot
L10_LOOKAT={0:(-0.1717,0.0),1:(-0.2190,0.0),2:(-0.1392,0.0),3:(-0.2230,0.0),4:(-0.2293,0.0),5:(-0.4421,0.0),6:(-0.2293,0.0),7:(-0.1717,0.0),8:(-0.1392,0.0),9:(-0.2209,0.0)}
def rz(th_deg):
    t=np.deg2rad(th_deg); c,s=np.cos(t),np.sin(t); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def state_to_cam(st,R,L):
    """st (..., 8): eef pos(3), rotvec(3), gripper(2), world frame -> camera-relative frame"""
    st=np.array(st,dtype=np.float64,copy=True); C=np.array([L[0],L[1],0.0])
    sh=st.shape; s2=st.reshape(-1,sh[-1])
    s2[:,0:3]=(s2[:,0:3]-C)@R+C            # row-vector form of R^T (p - C) + C
    s2[:,3:6]=(Rot.from_matrix(R.T)*Rot.from_rotvec(s2[:,3:6])).as_rotvec()
    return s2.reshape(sh)
def act_to_cam(a,R):
    a=np.array(a,dtype=np.float64,copy=True); a[...,0:3]=a[...,0:3]@R; a[...,3:6]=a[...,3:6]@R; return a   # R^T a
def act_from_cam(a,R):
    a=np.array(a,dtype=np.float64,copy=True); a[...,0:3]=a[...,0:3]@R.T; a[...,3:6]=a[...,3:6]@R.T; return a  # R a
if __name__=='__main__':  # self-test: round trip and identity at R = I
    rng=np.random.default_rng(0); a=rng.normal(size=(16,7)); R=rz(23.0)
    assert np.allclose(act_from_cam(act_to_cam(a,R),R),a); assert np.allclose(act_to_cam(a,np.eye(3)),a)
    st=np.concatenate([rng.normal(size=(5,3)),Rot.random(5,random_state=1).as_rotvec(),rng.normal(size=(5,2))],1)
    assert np.allclose(state_to_cam(st,np.eye(3),(0.1,0.0)),st)
    # rotating the world by R and then mapping to the camera frame gives back the original state (gauge invariance)
    C=np.array([-0.2,0.0,0.0]); stw=st.copy(); stw[:,0:3]=(st[:,0:3]-C)@R.T+C; stw[:,3:6]=(Rot.from_matrix(R)*Rot.from_rotvec(st[:,3:6])).as_rotvec()
    back=state_to_cam(stw,R,(-0.2,0.0)); assert np.allclose(back[:,0:3],st[:,0:3]); assert np.allclose((Rot.from_rotvec(back[:,3:6]).inv()*Rot.from_rotvec(st[:,3:6])).magnitude(),0,atol=1e-9)
    print('camframe self-test ok')
