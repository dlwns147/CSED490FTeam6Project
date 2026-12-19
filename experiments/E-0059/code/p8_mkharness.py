# E-0059 p8: rt_eval_p8v2.py (tag p8-v2; v1 = p8_mkharness_v1.py -> rt_eval_p8.py, hold flag bug) = rt_eval_p7v3.py + the 14-second clock record: the tick of the first success flag, actions and holds at that tick, whether that tick was a hold,
# the pre-reset success flag, the 10 settling waits (outside the clock: they are inside env.reset, t starts at 0 after it), score14 / score280. The decision path is untouched.
s=open('experiments/E-0059/code/rt_eval_p7v3.py').read()
a="        _ts_=time.time(); prev=obs; obs,r,term,trunc,info=env.step(act[None]); t+=1;"
assert s.count(a)==1
w="    while acts<maxs and t<A.wallcap and not done:\n"; assert s.count(w)==1; s=s.replace(w,w+"        _p8h0=holds   # v2: taken before the tick's action is chosen (v1 took it after, so hold_terminal was always False)\n")
b="        if ok and t_ok is None: t_ok=t\n"
assert s.count(b)==1; s=s.replace(b,b+"        if ok and P8['t'] is None: P8.update(t=t,acts=acts,holds=holds,hold=bool(holds>_p8h0),env_step=P7['steps'],pre_reset_flag=(P7['term'] or {}).get('success_flag'),term=bool(term[0]),trunc=bool(trunc[0]))\n")
c="    prev=obs; plan=None; t_plan=0; pend=None; nxt=0; t=0; acts=0; ok=False; t_ok=None;"
assert s.count(c)==1; s=s.replace(c,"    P8=dict(t=None,steps_before=P7['steps']); P7['steps']=0\n"+c)
d="    rows[-1]['p7']=dict(tag='p7-v3'"
assert s.count(d)==1
add="""    rows[-1]['p8']=dict(tag='p8-v2',tick_cap=280,clock='tick 1 = the first env.step after env.reset returns the first observation; the 10 settling waits are inside env.reset and are not ticks',waits_outside_clock=10,
        t_first_success=P8['t'],acts_at_success=P8.get('acts'),holds_at_success=P8.get('holds'),hold_terminal=P8.get('hold'),env_step_at_success=P8.get('env_step'),pre_reset_flag=P8.get('pre_reset_flag'),
        success_terminated=P8.get('term'),score14=int(bool(ok) and t_ok is not None and 1<=t_ok<=280),score280=int(bool(ok) and 1<=acts<=280),ticks=t,acts=acts,holds=holds,hit_action_cap=bool(acts>=maxs and not ok),env_steps_before_loop=P8['steps_before'],aborted=False,env_steps_total=P7['steps'])
"""
s=s.replace(d,add+d); assert s.count("tag='p7-v3'")==1; 
# fixtures: forced success at a given tick (P8_FORCE_TICK=N: the flag is true on the step that becomes tick N); a late answer (STUB_LATE=K:MS: decision K takes MS ms); aborted flag from the wall cap
e="P4_FORCE_N=int(os.environ.get('P4_FORCE_ACT','0')); P4_FORCE=dict(on=False)"; assert s.count(e)==1; s=s.replace(e,e+"; P8_FT=int(os.environ.get('P8_FORCE_TICK','0'))")
e="    if P4_FORCE_N: R._check_success=lambda *a_,**k_: bool(P4_FORCE['on'])"; assert s.count(e)==1; s=s.replace(e,"    if P4_FORCE_N or P8_FT: R._check_success=lambda *a_,**k_: bool(P4_FORCE['on'])")
e="        if P4_FORCE_N and acts>=P4_FORCE_N: P4_FORCE['on']=True\n"; assert s.count(e)==1; s=s.replace(e,e+"        if P8_FT and t+1>=P8_FT: P4_FORCE['on']=True\n")
e="a=np.zeros((16,7),np.float32); a[:,6]=-1.0; s.ms.append(s.last_ms); return a"; assert s.count(e)==1
s=s.replace(e,"a=np.zeros((16,7),np.float32); a[:,6]=-1.0; k_=len(s.ms); s.last_ms=float(os.environ.get('STUB_MS','60')); lt_=os.environ.get('STUB_LATE')\n        if lt_ and k_==int(lt_.split(':')[0]): s.last_ms=float(lt_.split(':')[1])\n        s.ms.append(s.last_ms); return a")
s=s.replace("aborted=False,","aborted=bool((not ok) and acts<maxs and t>=A.wallcap),")
open('experiments/E-0059/code/rt_eval_p8v2.py','w').write(s); print('ok')
