# E-0059 p5: build rt_eval_p5.py (tag p5-v1) = rt_eval_p4.py (p4-v1) + wall-clock stamps only (process start, set-up, reset, loop, every decision's wall seconds and the server's own ms). No change to what the loop decides or reads.
s=open('rt_eval_p4.py').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep("import sys,os,json,argparse,numpy as np,torch,time\n","import sys,os,json,argparse,numpy as np,torch,time\nP5_PY_UP=time.time(); P5_PROC0=float(os.environ.get('P5_T0','0') or 0)\n")
rep("P={'remote':RemoteP,'replay':ReplayP,'global':GlobalP,'sp':SpP,'smolvla':SmolP,'pi':PiP}[A.policy]()\n",
"P={'remote':RemoteP,'replay':ReplayP,'global':GlobalP,'sp':SpP,'smolvla':SmolP,'pi':PiP}[A.policy]()\nP5_POL_UP=time.time(); P5_PL=[]; _plan0=P.plan\ndef _plan5(*a_,**k_):\n    _s_=time.time(); r_=_plan0(*a_,**k_); P5_PL.append((globals().get('t'),round(time.time()-_s_,4),round(float(getattr(P,'last_ms',0.0)),2))); return r_\nP.plan=_plan5\n")
rep("    obs,_=env.reset(seed=[(A.seed if A.reset_seed is None else A.reset_seed)+ep]); z0=","    P5_R0=time.time(); obs,_=env.reset(seed=[(A.seed if A.reset_seed is None else A.reset_seed)+ep]); P5_R1=time.time(); z0=")
rep("    rows[-1]['p4']=dict(","    rows[-1]['p5']=dict(proc0=P5_PROC0,py_up=P5_PY_UP,pol_up=P5_POL_UP,reset0=P5_R0,reset1=P5_R1,loop_end=time.time(),plan=P5_PL,pi_ms=(list(P.ms) if hasattr(P,'ms') else None),load=os.getloadavg(),host=os.uname()[1])\n    rows[-1]['p4']=dict(")
open('rt_eval_p5.py','w').write(s)
