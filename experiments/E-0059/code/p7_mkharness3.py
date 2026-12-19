# E-0059 p7: rt_eval_p7v3.py (tag p7-v3) = rt_eval_p7v2.py with the pre-reset snapshot taken where the reset really happens: lerobot's LiberoEnv.step calls self.reset() itself when an episode terminates (before returning), so a snapshot after env.step returns is already the new scene.
# v3 wraps the single env's reset as well: a reset called inside step() first records the terminal physics state, success flag, and (from the step's own info) the flag the loop scores.
s=open('rt_eval_p7v2.py').read()
a=s.index("P7=dict(last=None,steps=0); P7T=[]"); b=s.index("w.step=_wstep\n")+len("w.step=_wstep\n")
new="""P7=dict(last=None,steps=0,in_step=False,term=None); P7T=[]; P7D=[]; PH={}
_wstep0=w.step; _wreset0=w.reset
def _snap():
    try: succ=bool(R._check_success())
    except Exception as e_: succ=None
    return dict(step=P7['steps'],success_flag=succ,**p7_state())
def _wreset(*a_,**k_):
    if P7['in_step']: P7['term']=_snap()   # LiberoEnv.step calls self.reset() when terminated: this is the terminal physics state, before the reset
    return _wreset0(*a_,**k_)
def _wstep(*a_,**k_):
    P7['in_step']=True; P7['term']=None
    try: r_=_wstep0(*a_,**k_)
    finally: P7['in_step']=False
    P7['steps']+=1; P7['last']=dict(step=P7['steps'],pix_sha=p7_pix(r_[0]),terminated=bool(r_[2]),truncated=bool(r_[3]),info_is_success=bool(r_[4].get('is_success',False)),reset_inside_step=P7['term'] is not None,term_snapshot=P7['term'],after_step=_snap()); return r_
w.step=_wstep; w.reset=_wreset
"""
s=s[:a]+new+s[b:]
assert s.count("tag='p7-v2'")==1; s=s.replace("tag='p7-v2'","tag='p7-v3'")
open('rt_eval_p7v3.py','w').write(s); print('ok')
