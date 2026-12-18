# Builds code/rt_eval_e38.py from E-0034's rt_eval_e34.py (string patches; every new behaviour behind --m1 / --m2; defaults unchanged).
# Run from the project root: python experiments/E-0038/code/make_runner.py
src=open('experiments/E-0034/code/rt_eval_e34.py').read()
def rep(o,n):
    global src; assert src.count(o)==1,(o[:80],src.count(o)); src=src.replace(o,n)
rep("# rt_eval_exp.py = rt_eval.py + experimental flags","""# E-0038 rt_eval_e38.py = E-0034 rt_eval_e34.py + continuous-motion families (code/make_runner.py; code/mfam.py):
#  --m1 1 --v V [--m1_ranges f.json]: the plate rides a random-reversal belt (V cm/s, --tau, range from the clearance json per task, else +-amp)
#         for the whole episode; custom success (mfam.Success, M1). --m2 1 --v V --amp A: the bowl rides the belt while on the table
#         (--m2_on table) and not two-finger grasped and < --m_lift above start; custom success (M2). v = 0 gives the static control S0.
#  --mtrace 1: per-step rows['mtr'] (target / plate pose, ee pose, grip, belt velocities, contacts). --m_test held|hold24: sanity hooks.
# rt_eval_exp.py = rt_eval.py + experimental flags""")
rep("a.add_argument('--rtraj',type=int,default=0); A=a.parse_args()","""a.add_argument('--rtraj',type=int,default=0)
a.add_argument('--m1',type=int,default=0); a.add_argument('--m2',type=int,default=0); a.add_argument('--m_hold',type=int,default=20); a.add_argument('--m_lift',type=float,default=0.03); a.add_argument('--m1_ranges',default=''); a.add_argument('--m2_on',default='table'); a.add_argument('--m2_ranges',default=''); a.add_argument('--mtrace',type=int,default=0); a.add_argument('--m_test',default=''); a.add_argument('--m_inits',default=''); a.add_argument('--m2_belt',default='step',choices=['sub','step'])
A=a.parse_args()""")
o="name=_c[0]; jn=R.get_object(name).joints[-1]; qa=R.sim.model.get_joint_qpos_addr(jn)[0]; va=R.sim.model.get_joint_qvel_addr(jn)[0]; bid=R.obj_body_id[name]"
rep(o,o+"""
MFAM='M1' if A.m1 else 'M2' if A.m2 else None  # E-0038
if MFAM:
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import mfam as MF
    RNM=R.obj_of_interest[1]; _rj=R.get_object(RNM).joints[-1]; RQA=R.sim.model.get_joint_qpos_addr(_rj)[0]; RVA=R.sim.model.get_joint_qvel_addr(_rj)[0]; RBID=R.obj_body_id[RNM]
    MC=MF.Contacts(R,name,RNM); MSUC=MF.Success(R,w,MFAM,name,RNM,qa,A.m_hold,A.m_lift,MC)
    MRNG=(-A.amp/100,A.amp/100)
    if A.m1 and A.m1_ranges:
        _rg=json.load(open(A.m1_ranges))['tasks'][str(A.task)]; MRNG=(_rg['lo'],_rg['hi'])
    M2R={p_['init']:(p_['lo'],p_['hi']) for p_ in json.load(open(A.m2_ranges))['tasks'][str(A.task)]['per_init']} if A.m2 and A.m2_ranges else None  # per-init belt range""")
o="for ep in range(A.eps):\n    # --noise_seed"
rep(o,o.replace("\n","\n    if A.m_inits and str(A.init0+ep) not in A.m_inits.split(','): continue\n    if MFAM and M2R:  # E-0038 M2: belt range of this (task, init); a unit with < 5 cm is dropped for every arm and condition\n        MRNG=M2R[A.init0+ep]\n        if MRNG[1]-MRNG[0]<0.05: print('DROPPED unit: task',A.task,'init',A.init0+ep,MRNG,flush=True); continue\n",1))
o="    if A.recbelt: vr=v; v=0.0"
rep(o,"""    if MFAM:  # E-0038: the E-0033 belts are off; mfam.Belt drives the plate (M1) or the bowl (M2)
        MC.build(); MSUC.reset(float(R.sim.data.body_xpos[bid][2])); MV=v; v=0.0; vr=0.0; A.recbelt=0
        if A.m1: MF.make_carriage(R,RBID,MC.G['plate'],MC.G['table'])  # M1 plate on a frictionless carriage (also at v = 0, the S0 control)
        MB=MF.Belt(R,RQA if A.m1 else qa,RVA if A.m1 else va,A.axis,MV,MRNG[0],MRNG[1],A.tau,dt,np.random.RandomState(A.seed*1000+ep+3838),carriage=bool(A.m1),bid=RBID if A.m1 else bid,C=MC,sub=A.m2_belt=='sub'); MST=dict(run=0,n=0,steps=0,t=None); MSW=[]
        MEV=dict(c_gt=None,c_bp=None,c_gp=None,cl=[],rel=[],rel_off=[],n_po=0,n_pt_pre=0,n_g2=0,n_drive=0,n_susp_g2=0,n_susp_up=0,n_susp_tab=0,n_fast=0,n_launch=0,t_launch=None,launch_pre=False,vmax_pre=0.0,vmax_free=0.0,_bp=None,oth_disp={}); MOTH={k_:R.sim.data.body_xpos[b_][:2].copy() for k_,b_ in R.obj_body_id.items() if k_ not in (name,RNM)}; MTR=[]; _pg=-1.0; MHT=dict(t0=None,off=[]); MGL=[False]
"""+o)
o="        vcur=0.0\n        if v>0 and not held:"
rep(o,"""        vcur=0.0
        if MFAM:  # E-0038 belt step (pre-step state) + events + per-step trace
            _f=MC.flags(); _vq=float(np.linalg.norm(R.sim.data.qvel[va:va+3])); _bz=float(R.sim.data.body_xpos[bid][2]); vrc=0.0
            if A.m1: vrc=MB.step(True)
            else:
                MGL[0]=True if _f['grasp2'] else (MGL[0] and (_f['lf'] or _f['rf']))  # grasp latch: set by a two-finger contact, held while either finger still touches the bowl
                _ok_on=(_f['bt'] or (A.m2_belt=='sub' and _f['bg'] and abs(_bz-MSUC.z0)<0.003)) if A.m2_on=='table' else True; _up=_bz-MSUC.z0>=A.m_lift; _drv=_ok_on and not MGL[0] and not _up
                MEV['n_susp_g2']+=int(MGL[0]); MEV['n_susp_up']+=int(_up); MEV['n_susp_tab']+=int(not _ok_on); vcur=MB.step(_drv,grasped=MGL[0],touch=_f['bg'],on_table=_ok_on); MEV['n_drive']+=int(_drv)
            if _f['bg'] and MEV['c_gt'] is None: MEV['c_gt']=t
            if _f['bp'] and MEV['c_bp'] is None: MEV['c_bp']=t
            if _f['pg'] and MEV['c_gp'] is None: MEV['c_gp']=t
            _bp=R.sim.data.body_xpos[bid].copy(); MEV['n_fast']+=int(MEV.get('_bp') is not None and float(np.linalg.norm(_bp-np.array(MEV['_bp'])))/dt>0.5); _vb=max(_vq,float(np.linalg.norm(_bp-np.array(MEV['_bp'])))/dt if MEV.get('_bp') is not None else 0.0); MEV['_bp']=_bp.tolist()  # n_fast: > 0.5 m/s
            if not (_f['grasp2'] or MGL[0]):  # launch = bowl speed (simulator velocity or displacement over the last step) > 1 m/s while not grasped; pre = no gripper-bowl contact seen so far
                MEV['vmax_free']=round(max(MEV['vmax_free'],_vb),3)
                if MEV['c_gt'] is None: MEV['vmax_pre']=round(max(MEV['vmax_pre'],_vb),3)
                if _vb>1.0:
                    MEV['n_launch']+=1
                    if MEV['t_launch'] is None: MEV['t_launch']=t; MEV['launch_v']=[round(float(x),2) for x in R.sim.data.qvel[va:va+3]]; MEV['launch_z']=round(_bz-MSUC.z0,3); MEV['launch_pre']=MEV['c_gt'] is None
            for k_,p_ in MOTH.items(): MEV['oth_disp'][k_]=max(MEV['oth_disp'].get(k_,0.0),round(float(np.linalg.norm(R.sim.data.body_xpos[R.obj_body_id[k_]][:2]-p_)),4))  # max xy displacement of every non-target object
            MEV['n_po']+=int(_f['po']); MEV['n_pt_pre']+=int(_f['bp'] and not MSUC.lifted); MEV['n_g2']+=int(_f['grasp2'])
            if act[6]>0 and _pg<=0: MEV['cl'].append(t)
            if act[6]<=0 and _pg>0 and MSUC.lifted: MEV['rel'].append(t); MEV['rel_off'].append(round(float(np.linalg.norm(R.sim.data.body_xpos[bid][:2]-R.sim.data.body_xpos[RBID][:2])),4))
            _pg=float(act[6])
            if A.m_test=='held' and MSUC.lifted: act=act.copy(); act[6]=1.0; grip=1.0  # sanity (c): never release after the lift
            if A.m_test=='hold24':  # sanity (d): at the first two-finger grasp below the lift height, hold still with the gripper closed for 24 steps
                if MHT['t0'] is None and _f['grasp2'] and act[6]>0 and not (_bz-MSUC.z0>=A.m_lift): MHT['t0']=t
                if MHT['t0'] is not None:
                    MHT['off'].append([round(float(x),4) for x in (R.sim.data.body_xpos[bid]-R.sim.data.site_xpos[R.robots[0].eef_site_id])]+[int(_f['grasp2']),round(vcur,4)])
                    act=np.array([0,0,0,0,0,0,1.0]); grip=1.0
                    if t>=MHT['t0']+24: acts=maxs  # ends the episode (the loop tests acts<maxs)
            if A.m_test=='settle24':  # gate g4: after a settled grasp (two fingers for 5 steps, finger opening within 1 mm, commanded closed) hold the arm still, gripper closed, 24 steps; then end the episode
                _op=float(abs(np.diff([R.sim.data.qpos[x] for x in R.robots[0]._ref_gripper_joint_pos_indexes])[0])); MSW.append((_f['grasp2'] and act[6]>0,_op)); MSW[:]=MSW[-5:]
                if MHT['t0'] is None and len(MSW)==5 and all(x_[0] for x_ in MSW) and max(x_[1] for x_ in MSW)-min(x_[1] for x_ in MSW)<0.001: MHT['t0']=t
                if MHT['t0'] is not None:
                    _Rm=R.sim.data.site_xmat[R.robots[0].eef_site_id].reshape(3,3); MHT['off'].append([round(float(x),5) for x in _Rm.T@(R.sim.data.body_xpos[bid]-R.sim.data.site_xpos[R.robots[0].eef_site_id])]+[int(_f['grasp2']),round(vcur,4)])
                    act=np.array([0,0,0,0,0,0,1.0]); grip=1.0
                    if t>=MHT['t0']+24: acts=maxs
            MST['run']=MST['run']+1 if (_f['lf']!=_f['rf']) and act[6]<=0 and not _f['bsup'] else 0  # stuck: one finger touches the bowl, gripper commanded open, no support contact, >= 20 steps in a row
            if MST['run']==20:
                MST['n']+=1; MST['steps']+=19
                if MST['t'] is None: MST['t']=t-19
            MST['steps']+=int(MST['run']>=20)
            if A.mtrace: MTR.append([t]+[round(float(x),4) for x in R.sim.data.body_xpos[bid]]+[round(float(x),4) for x in R.sim.data.body_xquat[bid]]+[round(float(x),4) for x in R.sim.data.body_xpos[RBID]]+[round(float(x),4) for x in R.sim.data.body_xquat[RBID]]+[round(float(x),4) for x in R.sim.data.site_xpos[R.robots[0].eef_site_id]]+[round(float(x),4) for x in R.sim.data.site_xmat[R.robots[0].eef_site_id]]+[round(float(act[6]),2),round(vcur,4),round(vrc,4)]+[int(_f[k_]) for k_ in ('bg','lf','rf','bp','bt','pg','po')]+[MSUC.run,int(MSUC.lifted),round(float(abs(np.diff([R.sim.data.qpos[x] for x in R.robots[0]._ref_gripper_joint_pos_indexes])[0])),5),MB.mode,round(_vb,3),int(_f['bsup'])])
        if v>0 and not held:""")
o="    if A.trace: rows[-1]['fin_all']="
rep(o,"""    if MFAM:
        MEV.pop('_bp',None); MEV['v_removed']=MB.vrm; MEV['n_undo']=MB.n_undo; MEV['n_sub']=MB.n_sub; MEV['n_sub_stop']=MB.n_sub_stop; MEV['belt']=A.m2_belt; MEV['rescans']=MB.rescans; MEV['stuck']=dict(n=MST['n'],steps=MST['steps'],t=MST['t']); rows[-1]['m']=dict(fam=MFAM,v=MV,rng=list(MRNG),ev=MEV,nrev=MB.nrev,arr=[[int(a_),int(b_)] for a_,b_ in E33['arr']],
            suc=dict(t_ok=MSUC.t_ok,lifted=MSUC.lifted,t_lifted=MSUC.t_lifted,t_goal=MSUC.t_goal,n_goal=MSUC.n_goal,n_goal_held=MSUC.n_goal_held,n_rest=MSUC.n_rest,run_end=MSUC.run),
            hold=(MHT if A.m_test in ('hold24','settle24') else None),
            mtr_cols='t,tx,ty,tz,tqw,tqx,tqy,tqz,rx,ry,rz,rqw,rqx,rqy,rqz,ex,ey,ez,exmat(9),grip,v_tgt_cmd,v_rec_cmd,c_bowl_grip,c_bowl_lfinger,c_bowl_rfinger,c_bowl_plate,c_bowl_table,c_plate_grip,c_plate_other,rest_run,lifted,finger_opening,belt_mode(0 none;1 position+velocity;2 velocity),bowl_speed,c_bowl_any_support')
        if A.mtrace: rows[-1]['mtr']=MTR
"""+o)
o="rate=float(np.mean([r['ok'] for r in rows]))),open(A.out,'w')); print("
rep(o,o.replace("open(A.out,'w')","_fo").replace("print(","_fo.close(); os.replace(A.out+'.tmp',A.out); print("))  # atomic output
rep("json.dump(dict(prof=PROF,","import subprocess as _sp; _gc=_sp.run(['bash',os.path.join(os.path.dirname(os.path.abspath(__file__)),'gpu_ok.sh'),os.environ.get('E38_GL','0')]).returncode  # E-0038: no output if the GPU is gone (episodes after the loss are not failures)\nif _gc: print('GPU_LOST: output not written',flush=True); os._exit(75)\n_fo=open(A.out+'.tmp','w'); json.dump(dict(prof=PROF,")
open('experiments/E-0038/code/rt_eval_e38.py','w').write(src); print('ok')
