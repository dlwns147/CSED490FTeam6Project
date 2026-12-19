# E-0058 p8: builds rt_eval_p8.py from rt_eval_p7.py (string patches): --pas PATHS.json -> the plate of the moving condition is a PassStage (one pass) and the scorer StayP (miss rule); the loop ends on a miss; per-episode path / miss record in rows[i]['p8'].
src = open('rt_eval_p7.py').read()
def rep(o, n):
    global src; assert src.count(o) == 1, (o[:70], src.count(o)); src = src.replace(o, n)
rep("a.add_argument('--e58_frames',default='');", "a.add_argument('--pas',default='',help='E-0058 p8: paths json (p8_plan.py): the moving plate makes ONE pass'); a.add_argument('--e58_frames',default='');")
rep("import recv58_p6 as RV; MSUC=RV.StayX(", "import recv58_p8 as RV; MSUC=RV.StayP(")
rep("        if A.stage: MB=RV.Stage(R,MC,name,RNM,MV,MRNG[0],MRNG[1],np.random.RandomState(A.seed*1000+ep+4141),tau=A.tau);",
"""        if A.stage and A.pas and MV>0:
            _PP=[q for q in json.load(open(A.pas)) if q['task']==A.task and q['init']==A.init0+ep][0]; _ang=_PP['angles'][int(np.random.RandomState(A.seed*1000+ep+5151).randint(len(_PP['angles'])))]
            MB=RV.PassStage(R,MC,name,RNM,MV,MRNG[0],MRNG[1],np.random.RandomState(A.seed*1000+ep+4141),tau=A.tau,ctl=MSUC,wait=_PP['wait'],exit_off=_PP['E'],far_off=_PP['F'],angle=_ang); MSUC.reset(float(R.sim.data.body_xpos[bid][2]),MB); MST=dict(run=0,n=0,steps=0,t=None); MSW=[]
        elif A.stage: MB=RV.Stage(R,MC,name,RNM,MV,MRNG[0],MRNG[1],np.random.RandomState(A.seed*1000+ep+4141),tau=A.tau);""")
rep("    while acts<maxs and t<A.wallcap and not done and not (A.stay and t>=1200 and MSUC.ws is None):", "    while acts<maxs and t<A.wallcap and not done and not (A.stay and t>=1200 and MSUC.ws is None) and not getattr(MSUC,'miss',False):")
rep("        if A.stay: rows[-1]['stay']=", "        if A.stage and A.pas: rows[-1]['p8']=dict(angle=getattr(MB,'angle',None),E=getattr(MB,'E',None),F=getattr(MB,'F',None),wait=getattr(MB,'wait',None),t_go=getattr(MB,'t_go',None),t_exit=getattr(MB,'t_exit',None),t_far=getattr(MB,'t_far',None),t_lift_sub=getattr(MB,'t_lift_sub',None),n_full=len(MB.full) if hasattr(MB,'full') else None,off_end=float(MB.off),phase=getattr(MB,'phase',None),miss=bool(getattr(MSUC,'miss',False)),t_miss=getattr(MSUC,'t_miss',None),k_end=MSUC.k,lifted=MSUC.lifted,t_lifted=MSUC.t_lifted)\n        if A.stay: rows[-1]['stay']=")
rep("a.add_argument('--pas',default=''", "a.add_argument('--noop',type=int,default=0,help='E-0058 p8 smoke: the policy output is replaced by a zero action with the gripper open'); a.add_argument('--pas',default=''")
rep("        if A.oclose and not OCL and t_lift is None:", "        if A.noop: act=np.array([0,0,0,0,0,0,-1.0],dtype=np.float64); grip=-1.0\n        if A.oclose and not OCL and t_lift is None:")
rep("    PROF['t_loop0']=time.time()\n", "    PROF['t_loop0']=time.time(); SH=[]\n")
rep("            if A.mtrace: MTR.append([t]", "            if A.sheet and t%10==0:\n                from robosuite.utils.camera_utils import get_camera_transform_matrix as _gct\n                _im=R.sim.render(camera_name='agentview',width=256,height=256)[::-1]; _Mx=_gct(R.sim,'agentview',256,256); _px=_Mx@np.append(R.sim.data.body_xpos[RBID],1.0); _px=_px[:2]/_px[2]; SH.append((t,np.ascontiguousarray(_im),(float(_px[0]),float(_px[1])),int(MSUC.k)))\n            if A.mtrace: MTR.append([t]")
rep("        if A.stage and A.pas: rows[-1]['p8']", "        if A.sheet and SH: np.savez_compressed(A.sheet+f'_e{ep}.npz',fr=np.stack([x[1] for x in SH]),t=np.array([x[0] for x in SH]),px=np.array([x[2] for x in SH]),k=np.array([x[3] for x in SH]))\n        if A.stage and A.pas: rows[-1]['p8']")
rep("a.add_argument('--noop',type=int,default=0,", "a.add_argument('--sheet',default='',help='E-0058 p8: save agentview frames every 10 steps with the plate position (pixels) to this npz'); a.add_argument('--noop',type=int,default=0,")
open('rt_eval_p8.py', 'w').write(src); print('ok')
