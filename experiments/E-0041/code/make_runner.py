# Builds code/rt_eval_e41.py from E-0040's rt_eval_e40.py (string patches). Run from this folder: python3 make_runner.py
# New flag --stage 1 (with --m1 1): the plate rides recv.Stage (servo force every physics substep, never a pose write, never stops) and success is recv.Rest.
# Everything else (policies, delays, control loop) is E-0040's. Per-step stage log in rows[].st (columns rows[].st_cols). --e41_frames DIR: last 13 frames (every 5 steps, two cameras) per episode.
src = open('../../E-0040/code/rt_eval_e40.py').read()
def rep(o, n):
    global src; assert src.count(o) == 1, (o[:80], src.count(o)); src = src.replace(o, n)
rep("a.add_argument('--pace',type=int,default=0);", "a.add_argument('--pace',type=int,default=0); a.add_argument('--stage',type=int,default=0); a.add_argument('--e41_frames',default=''); a.add_argument('--stay',type=int,default=0); a.add_argument('--snaps',default='');")
rep("MSUC=MF.Success(R,w,MFAM,name,RNM,qa,A.m_hold,A.m_lift,MC)\n", """MSUC=None if A.stage else MF.Success(R,w,MFAM,name,RNM,qa,A.m_hold,A.m_lift,MC)
    if A.stage: assert A.m1; import recv as RV; MSUC=RV.Stay(R,w,name,RNM,A.m_hold,A.m_lift,MC,W=A.stay) if A.stay else RV.Rest(R,w,name,RNM,A.m_hold,A.m_lift,MC); MSUC.start_cap=1200; MSUC.cams=('agentview','sideview') if A.e41_frames else ()
""")
rep("        _rg=json.load(open(A.m1_ranges))['tasks'][str(A.task)]; MRNG=(_rg['lo'],_rg['hi'])\n", """        _rg=json.load(open(A.m1_ranges))['tasks'][str(A.task)]
        if A.stage: M1R={p_['init']:(p_['lo'],p_['hi']) for p_ in _rg['per_init']}
        else: MRNG=(_rg['lo'],_rg['hi'])
""")
rep("    if MFAM and M2R:  #", "    R._e41=None  # E-0041: no servo during the reset\n    if A.stage: MRNG=M1R[A.init0+ep]; assert MRNG[1]-MRNG[0]>=0.05; MSUC.reset(None)\n    if MFAM and M2R:  #")
rep("        if A.m1: MF.make_carriage(", "        if A.m1 and not A.stage: MF.make_carriage(")
rep("        MB=MF.Belt(R,RQA", "        if A.stage: MB=RV.Stage(R,MC,name,RNM,MV,MRNG[0],MRNG[1],np.random.RandomState(A.seed*1000+ep+4141),tau=A.tau); MSUC.reset(float(R.sim.data.body_xpos[bid][2]),MB); MST=dict(run=0,n=0,steps=0,t=None); MSW=[]\n        else: MB=MF.Belt(R,RQA")
rep("            if A.m1: vrc=MB.step(True)\n", "            if A.stage: MB.draw(); vrc=MB.u; MSUC.cmd=float(act[6])\n            elif A.m1: vrc=MB.step(True)\n")
rep("        if A.mtrace: rows[-1]['mtr']=MTR\n", "        if A.mtrace: rows[-1]['mtr']=MTR\n        if A.stage: rows[-1]['st']=MSUC.log; rows[-1]['st_cols']=RV.COLS; rows[-1]['st_why']=MSUC.why\n        if A.stay: rows[-1]['stay']=dict(acc={str(k_):v_ for k_,v_ in MSUC.acc.items()},breaks=MSUC.breaks,rel=[[x_['k'],round(x_['off'],4),round(x_['tilt'],2)] for x_ in MSUC.snaps if x_['kind']=='rel'])\n        if A.snaps: import pickle; os.makedirs(A.snaps,exist_ok=True); pickle.dump(dict(task=A.task,init=A.init0+ep,seed=A.seed+ep,src=os.path.basename(A.out)[:-5],trial=0,snaps=MSUC.snaps),open(os.path.join(A.snaps,os.path.basename(A.out)[:-5]+f'_e{ep}.pkl'),'wb'))\n        if A.e41_frames: os.makedirs(A.e41_frames,exist_ok=True); np.savez_compressed(os.path.join(A.e41_frames,os.path.basename(A.out)[:-5]+f'_e{ep}.npz'),fr=np.stack([x_[1] for x_ in MSUC.fr]),t=np.array([x_[0] for x_ in MSUC.fr]),run=MSUC.run,ok=MSUC.ok)\n")
open('rt_eval_e41.py', 'w').write(src); print('ok')
